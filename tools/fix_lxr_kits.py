#!/usr/bin/env python3
"""Fix the LXR preset kits' levels and filters (2026-12-13).

tools/lxr_to_deluge.py got three Deluge curves wrong, and every LXR kit (and every PERC row copied from a kit's HTOM)
carries them:
- Volume: it set the Deluge volume (user 0-50) in proportion to the LXR-02 volume, but the Deluge squares that value,
  doubling every level gap in dB. Right: u = 40 * sqrt(lxr / 127), so u_new = sqrt(40 * u_old).
- HPF: it assumed 0.224 octaves a step with 50 = 20 kHz. Measured on the firmware's HpLadderFilter (a host
  build of the filter): 805 Hz at 25, 0.32 octaves a step, fully closed from 40. Hats meant at 5-9 kHz landed at 42-45: shut.
- LPF: same curve as the HPF in the code, 603 Hz at 25, 0.448 octaves a step, open from about 36.
The HPF cutoff each row was meant to have is recovered from its stored value through the old curve, then set again
through the right one. Nothing else in the files changes.

Then --raise kit:ROW=user,... sets row volumes directly (the level pass: every row between 15 dB under its kit's kick
and the kick, measured as the loudest 10 ms RMS of each row's hit through the real HPF and volume). The values used are in
lxr_level_pass.txt: --raise "$(paste -sd, tools/lxr_level_pass.txt)".

Run it once, on kits as the old converter made them: the kits in presets/KITS/LXR have had it (2026-12-13).

usage: fix_lxr_kits.py <in dir> <out dir> [--raise "06 KRONKY:CH=30,..."] [--lpf]
"""
import math, re, sys
from pathlib import Path

STEP = 85899345  # one user step, in param units
# The LPF was only ever more open than meant (never a cause of quiet rows), and fixing it darkens kicks a lot through the
# Deluge's 24 dB ladder: left as it is unless --lpf
FIX_LPF = '--lpf' in sys.argv


def to_user(v): return round((v + 2**31) / STEP)
def from_user(u): return max(-2**31, min(2**31 - 1, int(u) * STEP - 2**31))
def s32(h): v = int(h, 16); return v - (1 << 32) if v >= 1 << 31 else v
def q31(v): return f'0x{v & 0xFFFFFFFF:08X}'


def old_hz(u): return 20000 * 2 ** ((u - 50) * 0.224)
def hpf_user(hz): return max(1, min(50, round(25 + math.log2(hz / 805.4) / 0.32)))
def lpf_user(hz): return max(0, min(50, round(25 + math.log2(hz / 602.6) / 0.448)))


def fix_sound(body, raised):
    dp_m = re.search(r'<defaultParams(.*?)>', body, re.S)
    dp = dp_m.group(1)
    changes = {}

    def get(k): return s32(re.search(r'\b' + k + r'="(0x\w+)"', dp).group(1))

    def put(k, v):
        nonlocal dp
        dp = re.sub(r'(\b' + k + r'=")0x\w+(")', lambda m: m.group(1) + q31(v) + m.group(2), dp, count=1)

    vol = get('volume')
    u = to_user(vol)
    nu = raised if raised is not None else round(math.sqrt(40 * u))
    if nu != u: put('volume', from_user(nu)); changes['vol'] = (u, nu)
    hpf = get('hpfFrequency')
    if hpf != -2**31:
        u = to_user(hpf); nu = hpf_user(old_hz(u))
        if nu != u: put('hpfFrequency', from_user(nu)); changes['hpf'] = (u, nu)
    lpf = get('lpfFrequency')
    if FIX_LPF and lpf != 2**31 - 1:
        u = to_user(lpf); nu = lpf_user(old_hz(u))
        if nu >= 50: put('lpfFrequency', 2**31 - 1); put('lpfResonance', -2**31); changes['lpf'] = (u, 'open')
        elif nu != u: put('lpfFrequency', from_user(nu)); changes['lpf'] = (u, nu)
    return body[:dp_m.start(1)] + dp + body[dp_m.end(1):], changes


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    raises = {}
    if '--raise' in sys.argv:
        for item in sys.argv[sys.argv.index('--raise') + 1].split(','):
            if item.strip():
                k, v = item.split('=')
                raises[k.strip()] = int(v)
    dst.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob('*.XML')):
        t = f.read_text()
        out, pos = [], 0
        for m in re.finditer(r'(<sound\s+name="([^"]+)".*?</sound>)', t, re.S):
            key = f'{f.stem}:{m.group(2)}'
            body, ch = fix_sound(m.group(1), raises.get(key))
            out.append(t[pos:m.start(1)]); out.append(body); pos = m.end(1)
            if ch: print(f'{key:22} ' + '  '.join(f'{k} {a}->{b}' for k, (a, b) in ch.items()))
        out.append(t[pos:])
        (dst / f.name).write_text(''.join(out))


if __name__ == '__main__':
    main()
