<a id="readme-top"></a>

# BRIBELUGE: Deluge Bribes FW beta 1.81.7

> **Contributing and beta testing:** anyone is welcome to contribute and beta test. Please send bug reports and feature requests through the [Issues](https://github.com/thisisbribery/deluge-bribes-v1/issues) tab, and code changes through [Pull requests](https://github.com/thisisbribery/deluge-bribes-v1/pulls). Fair warning: I'm not overly responsive, and this won't turn into a wild free-for-all feature set. It's designed to be a contained set of instruments. Open to input though! This repo is for Bribeluge only: to contribute to the Deluge firmware itself, go to the [community firmware](https://github.com/SynthstromAudible/DelugeFirmware) ([delugecommunity.com](https://delugecommunity.com/)).

Bribeluge is an unofficial modified firmware for the Synthstrom Deluge, rebased on the latest official community firmware release (CFW v1.3.1, Derbyshire) from [delugecommunity.com](https://delugecommunity.com/), with thanks to [everyone who has contributed to it](https://github.com/SynthstromAudible/DelugeFirmware/graphs/contributors).

I build Bribeluge for those who want more wonk, more destruction options, more speed, and a "studio in a box" mentality. I could not have done any of this without the incredible work of the original Deluge creators, Rohan Hill and [Synthstrom Audible](https://synthstrom.com/), and the tireless work of the community firmware team ever since the Deluge was open sourced.

**Built on the community firmware:** Bribeluge is a set of additions. The firmware underneath is the work of Rohan Hill and Synthstrom Audible, who made the Deluge and open sourced its firmware, and of the volunteers who have built the [Deluge Community Firmware](https://delugecommunity.com/) since. Anything Bribeluge does that isn't in the numbered list below is theirs, not mine: see the community firmware's own [feature list](https://github.com/SynthstromAudible/DelugeFirmware/blob/v1.3.1/docs/community_features.md). More in [Design and credit](#design-and-credit).

**Source code (GPL-3.0):** the complete source, with the community firmware's full history and contributors, is at [thisisbribery/DelugeFirmware](https://github.com/thisisbribery/DelugeFirmware), a fork of the community firmware. This release is tag [`bribes-beta-1.81.7`](https://github.com/thisisbribery/DelugeFirmware/tree/bribes-beta-1.81.7), the exact commit the bin was built from, and a full source download on the [beta 1.81.7 release](https://github.com/thisisbribery/deluge-bribes-v1/releases/tag/beta-1.81.7). See [Source code](#source-code).

What Bribeluge adds:

1. **[Stumble swing](#1-stumble-swing):** Four extra swing styles (HOPP, DEEP, SQEZ, FOLD), seven levels each, on SHIFT + TEMPO. New songs start on Stumble SQEZ.
2. **[Kit pattern mode](#2-kit-pattern-mode):** 24 saved patterns for each of a kit's bottom six rows. Step a row through them or load a whole bank.
3. **[Autofill](#3-autofill):** TAP plays a fill to the end of the bar: Ghost, Drive, Build, Climb or Stutter.
4. **[Mono sequencer](#4-mono-sequencer):** A bassline step sequencer for synth, MIDI and CV tracks: octave per note, slide and accent steps, lines that follow you from synth to synth, gate control and a voltage per row on CV.
5. **[Endless Record](#5-endless-record):** RECORD while playing keeps recording past the end of the loop. RECORD again stops at the next bar.
6. **[Drum synth](#6-drum-synth):** Synthesised drums on any kit row: LXR voices, DXIA, DIIA, eight Cyc engines, GIN, the ULTRAKIK kick and TRIBE. One pad layout, Cycles-style gold knobs, eight-row preset kits on SHIFT + KIT that swap for each other in place and keep any rows you add above or below, and ULTRAKIK or XIA onto a single row from the same menu.
7. **[Saturation](#7-saturation):** A one-knob drive that gets louder and denser all the way to a hard clip, with five curves. Learnable to a gold knob.
8. **[Sample start offset](#8-sample-start-offset):** Move where a sample starts, per step: draw it, lock it, modulate it.
9. **[303 synth](#9-303-synth):** A TB-303 voice from Open303 with accent and slide from the mono sequencer, three filters (303, LP18, DIRT), an overdrive after them, and Shikaka Piranha: nine more controls after the classic 303 mods, from accent decay and filter FM to a self-oscillating filter. Oversampling 2x or 1x for less CPU. Beside it, [303 V2](#303-v2): the same controls with accents that build up, thinner bass and more squeal.
10. **[Delay feedback and tone](#10-delay-feedback-and-tone):** Delay amount and feedback on separate controls, plus a DJ filter in the loop, one SHIFT layer down.
11. **[Affect all](#11-affect-all):** SHIFT + AFFECT ENTIRE takes a snapshot you can wreck and then drop back in time. In any clip (kit, synth, MIDI, CV, audio) it covers that track, and a kit's knobs move all its sound rows at once. In song view it covers the whole song, and every knob moves that control on every track together.
12. **[Pad Guides](#12-pad-guides):** SHIFT makes a drum synth's setting pads pulse pink (one purple on BRINGS, BROPHET, BRUNO106, BROOG, BRIBERSAW, CHIP, BRASH101 and the 303), with the Shortcut Overlay on or off, gold knob buttons flash theirs, shortcut pads blink their gold knob's button, and a held shortcut pad scrolls its name on the 7-segment display.
13. **[Synth browser](#13-synth-browser):** SHIFT + SYNTH: pick a type (SUBT, FM, WAVE, RING, BRINGS, DX7, BROPHET, BRUNO106, 303 V2, 303, BROOG, BRIBERSAW, CHIP, BRASH101, INIT), then a category, then play through the presets. The audition pads play each type's init synth (or your own patch) the whole way, and **INIT**, first in every category list, keeps it. 99 wavetable, 288 DX7, 37 BRINGS, 536 BROPHET, 212 BRUNO106, 22 BROOG, 32 BRIBERSAW, 32 CHIP and 24 BRASH101 presets included.
14. **[Instrument Picker](#14-instrument-picker):** The kit and synth type every new track starts as, on its top preset.
15. **[Gate out](#15-gate-out):** A kit's bottom four rows fire the four gate outputs. GATE and MIDI out sit at the top of each row's menu.
16. **[MIDI kits](#16-midi-kits):** SHIFT + MIDI makes an MKIT: sixteen MIDI rows that kit patterns and Autofill can play.
17. **[CV2 lock](#17-cv2-lock):** CV 2 follows the gold knobs in semitones, lockable per step.
18. **[Elektron P-locks](#18-elektron-p-locks):** Optional: a parameter lock stays on its own step and goes with its note.
19. **[Track types in song view](#19-track-types-in-song-view):** Section pads move by track type: kits flash, synths breathe, MIDI pings, CV stays solid.
20. **[MIDI loop tracks](#20-midi-loop-tracks):** LOOP tracks and ECHO turn the Deluge into a MIDI looper for synths with their local control on.
21. **[BRIBERING MODE](#21-bribering-mode):** A resonator synth engine after Mutable Instruments Rings: five models, and Bow to keep it sounding. On synths and kit rows.
22. **[Feedback](#22-feedback):** Feeds each synth voice's filter output back into its input: thicker, driven low end, and self-oscillation from patch cables.
23. **[Crush types](#23-crush-types):** Bitcrush and Decimation that sound like real low bit depths and sample rates: Hard, Vintage, u-Law and Jitter, and Decay (a dying BBD chip), plus the original.
24. **[BROPHET](#24-brophet):** A two-oscillator poly synth engine from Pro-54, the open source port of NI's Pro-53: sync, poly mod, analog drift, its filter in every LPF list, and all 512 Pro-53 programs.
25. **[Pan spread](#25-pan-spread):** Each note of a poly synth gets its own place in the stereo field, like a poly synth's voice pan spread, no unison needed.
26. **[BRUNO106](#26-bruno106):** A Juno-style poly synth engine from Ultramaster KR-106: one DCO with saw, pulse, sub and noise, its IR3109 filter in every LPF list, the four position HPF with bass boost, and BRUNO CHORUS as a Mod FX type on any track.
27. **[BRIBELUGE GLASS](#27-bribeluge-glass):** A phone or tablet screen for the Deluge over USB: the display spelled out in full, engine drawings, every knob it shows turnable from the screen and following the Deluge (main settings, engine controls, switches and gold knobs), waveforms with draggable markers, picture pickers, a song view you can tap, the Deluge's menus whole page by touch, every setting of the sound laid out below the panels, picture pickers for the engine, oscillator, crush, saturation and master clip types, and a hardware-style panel for every engine: BRUNO106 (Juno-style sliders), BROPHET (Prophet-style knobs), wavetable synths (a 3D view of the table with every note moving through it), every other synth and drum engine, and the Deluge's own SUBTRACTIVE, FM and RINGMOD, all working both ways, and every track's USB bus. A mixer for the whole song, a lock that keeps Glass on one track, the Deluge's own buttons, and the gold knobs of MIDI tracks.
28. **[Master clip](#28-master-clip):** A clipper or limiter at the very end of the song: five curves and a lookahead limiter, with drive and a ceiling, so the output never hits the Deluge's harsh digital clip.
29. **[SHIFT](#29-shift):** A three-band frequency shifter as a Mod FX type on any track: each band moves by its own number of hertz, so harmonics stop lining up. Feedback shifts it again on every pass.
30. **[TRIBE](#30-tribe):** An 808 / 909 drum machine: eight voices, each with an 808 > 909 knob that blends smoothly from one machine to the other, every knob centred on the real machine, extras after Hexinverter's Mutant drums, and eleven kits. Never more CPU than the Cyc engines.
31. **[Scrolling 7SEG text](#31-scrolling-7seg-text):** An option for 7-segment Deluges: every menu name and option flashes its four letter name, then scrolls its full name when there's more to say.
32. **[Kit mixer](#32-kit-mixer):** A level fader for every kit row: hold **LEVEL/PAN** and press **KEYBOARD**, and each row's pads show and set its level. The same again brings the steps back, untouched.
33. **[Engine panels](#33-engine-panels):** Glass gets a hardware-style panel for every Bribeluge engine and the Deluge's own synth modes. Drum machines: TRIBE as an 808 on the left and a 909 on the right with MORPH on the seam, CYC in bone and grey, LXR in black with pink LED rings, GIN in machined gunmetal with a scope of its sound. Drum voices: ULTRAKIK as a kick drum shell, XIA as silver modules. Synths: BRIBERING with its resonator, the 303, DX7 with its screen and six operators, BROOG with rocker switches, BRIBERSAW as a rave flyer, CHIP as a circuit board, and SUBTRACTIVE, FM and RINGMOD, next to BRUNO106, BROPHET and WAVE. Both ways, with a key per kit row to pick the voice and hear it. Touch any panel control and the Deluge lights the gold knobs that turn it, or opens its setting with **SHORTCUT**.
34. **[BROOG](#34-broog):** A three oscillator monosynth after the Minimoog Model D, from Idle Foundry's circuit-derived CA-72: the Model D's waveforms, ranges and mixer, oscillator 3 and noise through the mod wheel to the pitch and (at audio rate) the filter, its transistor ladder in every LPF list, Bribe mods (sync, FM 3>1, slop, drive, feedback), mono by default, and Glass panel in two looks.
35. **[VOID reverb](#35-void-reverb):** A huge delay-reverb as a fourth reverb model: sixteen lines up to a second long in one feedback loop. Its room size is its time, with feedback, warp, density and a slow LFO of its own.
36. **[Stutter modes](#36-stutter-modes):** Hold the stutter knob for OCTAVES, SHUFFLE or DRONE: micro-loops from Seal Eggs that build out of what you play while you hold it, four variations each, and a mix that goes all the way to wet.
37. **[USB multitrack audio](#37-usb-multitrack-audio):** The Deluge as a USB audio interface, the community firmware's version as merged: the main mix in stereo, or the main mix plus three stereo USB buses with four channels coming back. Each track picks its bus, and Glass shows the whole routing at once.
38. **[Boot smiley](#38-boot-smiley):** A pink acid smiley forms on the pads and blows apart when the Deluge starts, and comes back as a slow, dim screensaver while it sits stopped, on 7-segment Deluges too.
39. **[LINK](#39-link):** A track's clips share one sound. Turn a knob or change a setting in one clip and every other clip of the track moves with it, automation included. AFFECT ENTIRE + CLIP links a track or a whole kit, and kit rows can be linked or left out one by one.
40. **[BR-OTT](#40-br-ott):** A compressor mode that smashes on purpose: three bands crushed flat on the hits and dragged back up between them, so everything pumps hard and tails, room and noise come right up. On every compressor, from a single kit row to the whole song.
41. **[BRIBERSAW](#41-bribersaw):** A hypersaw oscillator: up to nine detuned saws in one oscillator, from a gentle chorus to an octave wide wall, squared up by SHAPE and synced by SHIFT, with stereo WIDTH and a sub. With all nine saws a voice costs about 7% more CPU than a stock saw. A BRIBERSAW synth type with 32 trance and rave presets and a Glass panel.
42. **[Scenes](#42-scenes):** Eight scenes per song, after the Octatrack's. A scene locks whatever you change, on any track, and two scenes sit on a fader: slide it and every locked setting moves between them. AFFECT ENTIRE + SONG turns scene mode on. Hold AFFECT ENTIRE and whatever you change goes into the scene while the track stays as it was. Let go and you are playing the song as normal.
43. **[CHIP](#43-chip):** A chiptune synth: one oscillator with five families of old sound chips (SID-style combined waves and ring mod, NES-style stepped triangle and noises, 4-bit wavetables, POKEY-style polynomial squares, AY-style buzz), tracker arps and drum macros at a frame rate you set, stepped volume, a CHIP filter mode after the SID's that sweeps low, band, high pass and notch, 32 presets and a Glass panel. Cheaper than a BRIBERSAW voice.
44. **[BRASH101](#44-brash101):** A one oscillator monosynth after the SH-101: pulse, saw, a sub locked to it (one or two octaves down, or a thin pulse) and noise on a source mixer, into the SH-101's filter voicing, which sings over the note as the resonance comes up. Everything else is the Deluge's own LFO, envelopes and glide, and its Glass panel is laid out as the instrument, levers and all. A voice costs less CPU than a stock synth's.
45. **[CHOP](#45-chop):** An old-sampler time stretch for samples and audio clips: instead of hiding the stretch, it repeats or skips a fixed slice, so slowed loops chatter and sped-up ones stutter. A third PITCH/SPEED setting, with the slice length on the same pad.
46. **[AUTOSLICE](#46-autoslice):** Slice a sample into even pieces inside one kit row, while it plays, and pick the slice per step with a gold knob. The other two custom knobs move each slice's start and set the pitch in semitones. Nothing is cut or saved to the card.
47. **[Bribesynth pads](#47-bribesynth-pads):** Every Bribe synth on one pad layout: its own controls on pad columns 3 to 6, tuning on row 2, every other pad the stock shortcut. Engine switches automate, lock and patch like knobs, and BRUNO106 and BRASH101 get a PWM source switch.
48. **[FM-1 satellite](#48-fm-1-satellite):** An M-VAVE FM-1 on the USB port plays synth and kit tracks for the Deluge, takes their CPU load, and can put them out of its own output as outputs 3 and 4. It needs my BribeFM1 firmware.
49. **[PALM](#49-palm):** A palm mute for synths, 303s included: one control that makes notes short and dark, like the side of a hand on guitar strings. Lock it per step to chug, or ride it on a gold knob. Off until you turn it on.

**On the web:** [feature overview](https://www.thisisbribery.com/bribeluge/) and this [manual](https://www.thisisbribery.com/bribeluge/manual/) at thisisbribery.com.

**Support:** find it useful? [Buy me a coffee on Ko-fi](https://ko-fi.com/thisisbribery).

**Start here:** [Download](#download) · [Install](#install) · **Reference:** [Quick reference](#quick-reference) · [About](#about) · [Changelog](#changelog) · [Design and credit](#design-and-credit) · [Source code](#source-code)

Names in **bold capitals** in brackets are what the 7-segment display shows.

## Download

**Everything in one zip:** the firmware, every preset below and the steps for putting them on the SD card download together from [thisisbribery.com/bribeluge](https://www.thisisbribery.com/bribeluge/#download). The files here are the same ones, piece by piece.

[`firmware/deluge-bribes-beta-1.81.7.bin`](firmware/deluge-bribes-beta-1.81.7.bin)

SHA-256: `b01d9a291928654e539da6e5044736abeb958c13a87830c03fc75135107fd1ee`

**For the [FM-1 satellite](#48-fm-1-satellite):** BribeFM1 beta 1.81.7, the firmware for the FM-1, is at [thisisbribery.com/bribeluge/fm1](https://www.thisisbribery.com/bribeluge/fm1/) with its installer, and [on GitHub](https://github.com/thisisbribery/bribefm1/releases/tag/beta-1.81.7).

Presets (optional), copied to the same place on the SD card:

- [`presets/KITS/CYCLES`](presets/KITS/CYCLES) and [`presets/KITS/LXR`](presets/KITS/LXR) to `KITS/CYCLES` and `KITS/LXR` (42 LXR kits). The GIN and TRIBE kits are built into the firmware.
- [`presets/SYNTHS/WAVE`](presets/SYNTHS/WAVE) to `SYNTHS/WAVE`. These play the free **BVKER Custom Wavetables** pack, which isn't included here: download it from [bvker.com/free-serum-wavetables](https://bvker.com/free-serum-wavetables/) and unzip it into `SAMPLES/WAVETABLES`, so the card has `SAMPLES/WAVETABLES/BVKER - Custom Wavetables/Analog` and the other folders.
- [`presets/SYNTHS/DX7`](presets/SYNTHS/DX7) to `SYNTHS/DX7`: 288 DX7 voices in `LEAD`, `BASS`, `PAD`, `KEYS`, `BELL` and `MISC`.
- [`presets/SYNTHS/BRINGS`](presets/SYNTHS/BRINGS) to `SYNTHS/BRINGS`: 37 BRIBERING MODE presets.
- [`presets/SYNTHS/BROPHET`](presets/SYNTHS/BROPHET) to `SYNTHS/BROPHET`: Pro-53's 512 programs in `BNK1` to `BNK8`, and 24 Bribes presets in `BRIB`.
- [`presets/SYNTHS/BRUNO106`](presets/SYNTHS/BRUNO106) to `SYNTHS/BRUNO106`: 212 presets in `LEAD`, `BASS`, `PAD` and `MISC`.
- [`presets/SYNTHS/BROOG`](presets/SYNTHS/BROOG) to `SYNTHS/BROOG`: 22 presets in `LEAD`, `BASS`, `PAD` and `MISC`.
- [`presets/SYNTHS/BRIBERSAW`](presets/SYNTHS/BRIBERSAW) to `SYNTHS/BRIBERSAW`: 32 presets in `LEAD`, `PAD`, `STAB`, `PLUK`, `BASS` and `MISC`.
- [`presets/SYNTHS/303 V2`](presets/SYNTHS/303%20V2) to `SYNTHS/303 V2`: 11 presets in `LEAD`, `BASS` and `MISC`.
- [`presets/SYNTHS/CHIP`](presets/SYNTHS/CHIP) to `SYNTHS/CHIP`: 32 presets in `LEAD`, `BASS`, `ARP`, `DRUM` and `MISC`.
- [`presets/SYNTHS/BRASH101`](presets/SYNTHS/BRASH101) to `SYNTHS/BRASH101`: 24 presets in `BASS`, `LEAD`, `PAD` and `MISC`.
- Your own synth presets: [`tools/sort_synth_presets.py`](tools/sort_synth_presets.py) copies them into the synth browser's folders (see [Synth browser](#13-synth-browser)).

**Updating a card from an older Bribeluge:** copy each preset folder over the one on the card. Delete the old presets in `SYNTHS/WAVE` first, as the set has new names, and rename a `SYNTHS/BRIB` folder to `BRINGS`.

<details>
<summary>Changelog</summary>

- **v1.81:** 303 V2 presets.
- **v1.67:** BRASH101 presets.
- **2026-12-13:** LXR kit levels fixed (no new firmware): copy `presets/KITS/LXR` over `KITS/LXR` again.
- **v1.59:** BRIBERSAW presets.
- **v1.40:** every Cycles and LXR kit preset has eight rows.
- **v1.36:** WAVE presets' **CUSTOM 3** sets LFO 1's sweep of the wavetable position (it was Feedback). 9 DX7 voices and 128 BROPHET programs that played off C are retuned.
- **v1.35 / v1.34:** BROPHET (85) and BRUNO106 (34) presets with vibrato have it at the original's depth.
- **v1.33:** the WAVE presets are a new set with new names. DX7 presets added.
- **v1.27:** the `SYNTHS/BRIB` folder is now `SYNTHS/BRINGS`.

</details>

[Back to top](#readme-top)

## Install

1. Copy `deluge-bribes-beta-1.81.7.bin` to the top level of the Deluge's SD card. Remove any other `.bin` files from the top level.
2. Turn the Deluge off.
3. Hold **SHIFT** and switch the Deluge on. Let go once it starts loading the new firmware.

To go back, install an official firmware file the same way.

**Status: experimental.** Made on a 7-segment Deluge; the OLED screens haven't been checked on hardware. Back up your SD card before installing.

With the new settings left at their defaults, the Deluge behaves like the community firmware, except that new songs start on Stumble swing (straight until you turn the swing up), the delay's feedback has its own setting (the tone starts flat), and song view's section pads move by track type. Songs saved before keep their own swing and sound the same through the delay.

[Back to top](#readme-top)

## 1. Stumble swing

The Deluge's own swing pushes every second 16th later by one amount. Stumble swing replaces it with four styles that move the notes in different shapes, each with seven levels.

### Turning it on

New songs start with Stumble on, style SQEZ, level 0 (straight): turn the swing up with **SHIFT + turn TEMPO** to hear it. Older songs keep the swing they were saved with. To change it:

1. Press **SONG**, then press the **SELECT** knob to open the Song menu.
2. Turn to **Stumble** (**STUM**) and press **SELECT** to switch it on or off.
3. Turn to **Stumble Style** (**STYL**), press **SELECT** and choose a style. It changes in real time, so you can hear the difference while playing.
4. Set the level with **SHIFT + turn TEMPO**, from 0 (straight) to 6 (strongest).

Switch **Stumble** off to go back to the Deluge's own swing. Each mode keeps its own setting, so switching back and forth doesn't change your Classic amount or your Stumble style and level. Both are saved with the song.

### The four styles

Every style repeats each beat (HOPP every pair of 16ths), and none of them moves the downbeat.

| Style | What it does |
|---|---|
| **HOPP** | MPC and Linn style 16th swing in whole ticks. The second 16th of each pair lands at 54.2, 56.3, 58.3, 62.5, 66.7 or 70.8%. |
| **DEEP** | Swing at two levels: each beat's 8ths swing (52 to 66.7%), then each 8th's two 16ths swing again inside it (52 to 60%). |
| **SQEZ** | The "e" leans late, then the "&" and "a" squeeze up against the next downbeat. |
| **FOLD** | The "e" moves late and the "a" moves early, folding in toward the "&". The 8th pulse holds while the 16ths pinch together. |

### Shortcuts on the TEMPO knob

- **SHIFT + turn TEMPO** sets the swing amount (Classic) or level (Stumble).
- **SHIFT + push and turn TEMPO** steps through HOPP, DEEP, SQEZ and FOLD while Stumble is on. The first click shows the current style. With Stumble off, it shows **CLAS** and changes nothing; Stumble is switched on and off in the Song menu.
- **The display stays up while you hold SHIFT,** so you can turn, listen and turn again. It goes when you let go of SHIFT.
- **SHIFT + click TEMPO** (without turning) clears tempo automation. It happens when you let go of the knob, so changing styles never clears it by accident.
- **Swing Interval** (hold **TAP** and turn **TEMPO**, or the Song menu) works as on the stock Deluge. At 16ths the styles play as described. At 8ths every pattern stretches to twice the length.

<details>
<summary>Changelog</summary>

- **v1.8:** new songs start with Stumble on, style SQEZ, level 0.
- **v1.1:** the TEMPO knob shortcuts: SHIFT + push and turn for the style, the display held while SHIFT is down, and clearing tempo automation on release.
- **v1:** Stumble swing and its four styles.

</details>

[Back to top](#readme-top)

## 2. Kit pattern mode

A pattern store for kits, after the Stolperbeats module's pattern banks. Each of a kit's bottom six rows can step through 24 saved patterns, and you can load whole banks of them at once.

### Setting it up

1. **SHIFT + press SELECT** to open Settings, then go to **Community Features** (**FEAT**).
2. Set **Sync Scaling Action** (**SCAL**) to **Kit pattern mode** (**PATT**). This takes over the SYNC SCALING button.
3. Put your banks on the SD card:

```
PATTERNS/RHYTHMIC/STUMBLE/<BANK>/<ROW>/PATTERN001.XML ... PATTERN024.XML
```

A bank is any folder you name, such as `TECHNO` or `HOUSE`. `<ROW>` is `KICK`, `SNARE`, `HIHAT1`, `HIHAT2`, `PERC1` or `PERC2`. These are standard Deluge pattern files, so they can be copied, renamed and shared.

### Using it

In a kit clip:

1. Press **SYNC SCALING**. Its LED flashes while kit pattern mode is on.
2. Turn **SELECT** to pick a bank, then press **SELECT** to load it into all six rows. Each row keeps its pattern number when you change bank.
3. Hold a row's audition pad and turn **SELECT** to step that row through patterns 1 to 24. The display shows e.g. **BD05** (Kick, pattern 5). An empty slot gives an empty row.
4. Edit notes freely, as normal.
5. Hold a row's audition pad and press **SAVE**. The normal save screen opens on that row's slot. Press **SAVE** to confirm and overwrite.
6. Press **SYNC SCALING** again to return to normal.

- **Rows:** the six rows are the bottom six, from the bottom up: Kick, Snare, Hihat 1, Hihat 2, Perc 1, Perc 2.
- **Lengths:** loading a pattern longer than the clip lengthens the clip the way clip multiply does, repeating every row's notes to fill it. Every row ends up the same length as the clip.
- **Undo:** each pattern change can be undone, and a bank load undoes in one step.
- **Clipboard:** loading a pattern replaces the copy/paste clipboard, as the Deluge's own Load Pattern does.

### Converting Stolperbeats pattern banks

[`tools/stolperbeats_to_deluge.py`](tools/stolperbeats_to_deluge.py) turns your own Stolperbeats `PatternBankNNN.txt` files into kit pattern mode banks:

```bash
python3 stolperbeats_to_deluge.py PatternBank000.txt --name TECHNO
```

- Each bank file becomes one bank folder. Copy the `STUMBLE` folder into `PATTERNS/RHYTHMIC/` on the Deluge's card.
- Every note gets velocity 127 (`--velocity` changes it), and every pattern is repeated out to 4 bars (`--bars` changes it), so 1-bar hats and percs line up with 4-bar kicks and snares.
- A `PatternExtNNN.txt` next to a bank adds its ratchets as quick repeated notes. Its pitch values are skipped.

No patterns are included in this repo.

[Back to top](#readme-top)

## 3. Autofill

TAP plays a drum fill over your beat, from the next 16th to the end of the bar. There are five fill types.

### Setting it up

1. **SHIFT + press SELECT** to open Settings, then go to **Community Features** (**FEAT**).
2. Set **Tap Tempo Action** (**TAPA**) to **Autofill** (**FILL**). This takes over the TAP button. Set it back to **Tap tempo** (**TAP**) for normal tap tempo.

### Playing fills

- **Press TAP** while playing. The fill starts on the next 16th and runs to the end of the bar. The TAP LED is lit while it plays.
- **Hold TAP** to carry the fill on into the following bars. It finishes the bar it's in when you let go.
- **Hold TAP and turn TEMPO** to pick the fill. The display shows its name. Turning cancels the fill your press started, so picking a fill never plays one.
- **SHIFT + TAP** turns the metronome on and off.
- With TAP set to Autofill, the swing interval is only in the Song menu, because TAP + TEMPO picks fills instead.

### The five fills

Fills play on the bottom three rows of every playing kit: Kick, Snare and Hihat 1. They follow your swing, including the Stumble styles, and muted rows stay silent. Your patterns are never changed; the fill only changes what plays.

| # | Fill | What it does |
|---|---|---|
| 1 | **Ghost** (GHST) | Quiet snare and hat notes on the off-16ths |
| 2 | **Drive** (DRIV) | Straight 16th hats, snare pickups and a kick at the end of the bar |
| 3 | **Build** (BILD) | Random hits that get more likely through the bar, with some snare and hat ratchets |
| 4 | **Climb** (CLMB) | Like Build but steeper, with velocity rising, more ratchets late in the bar, and the snare stepping up 3, 5 and then 7 semitones each beat |
| 5 | **Stutter** (STUT) | Repeats your live pattern in shrinking loops of 4, 2 and then 1 step, with random drops, ratchets and octave jumps |

- **Ghost to Climb** only add hits where your pattern is silent.
- **Stutter** takes over each step completely.
- **Ratchets** split the step evenly at three quarters of the velocity, so they follow the swing too.
- **Pitch** (Climb and Stutter) shifts just that one note. Your pitch knob, any pitch automation and other sounding notes are untouched. It works on normal sound drums; MIDI and gate drum rows play fills unpitched.
- **Persistence:** the chosen fill is not remembered after power-off and starts on Build.

[Back to top](#readme-top)

## 4. Mono sequencer

Turns a synth, MIDI or CV track's grid into a mono step sequencer, built for basslines. The notes are ordinary Deluge notes, so clip length, nudging, ratchets (note repeat), copy and paste, undo and saving all work as normal.

### Turning it on

1. Open the clip's menu (press **SELECT** in the clip).
2. Turn **Mono Seq** (**MSEQ**) on. On synths it sits near the end of the menu, after Sequence Direction.

Mono is a setting on the clip, so it carries over if you switch the track between Synth, MIDI and CV.

### How it works

- **8 fixed rows:** the scale's first 8 steps from the song's root, root at the bottom. With a 7-note scale that's one octave plus the root an octave up. The grid doesn't scroll up or down; it follows your notes instead (see below).
- **One note per column:** placing a note clears that column on the other rows.
- **Octaves:** hold a note and turn the up/down knob (without pressing it) to shift it up to 4 octaves either way. The display shows the note it now plays, e.g. **D#5**, and you hear it.
- **Transposing the whole clip:** press and turn the up/down knob (with no note held) to move every note up or down an octave, as on any synth clip. The 8 rows follow the notes to their new octave, so they stay on the grid. On a clip with no notes yet it moves the 8 rows themselves, so the audition pads and your first notes play in that octave.
- **The grid stays put while you edit:** adding and removing notes never moves the 8 rows, so a note placed on the bottom row stays on the bottom row and plays in that octave.
- **Ratchets:** hold a note, then press and turn the up/down knob. This is the Deluge's normal note repeat.
- **Holding a note** shows and sounds the note it actually plays, octave included.
- **Always in scale:** a mono clip's 8 rows are scale steps, so the clip always plays in scale mode. Turning Mono Seq on, or making the synth a 303, switches SCALE on (the song's scale is kept, or fitted to your notes), and songs saved with scale off come back in scale. Pressing SCALE on a mono clip shows **MSEQ** and leaves it on. Scales without seven notes and MIDI transpose clips are left as they are. Mono Seq belongs to the clip: see [Swapping synths](#swapping-synths) for what happens when you change the synth under a line.
- **Gate %** (**GATE**), in the same menu, shortens every note's gate, from 1 to 100% of its drawn length. Notes still keep their own lengths.

### Slide

- **Hold a note and click the up/down knob** (press and let go without turning) to switch slide on or off for that step. The display shows **SLID** or **OFF**. Holding several notes sets them all.
- A slide step plays its whole length, whatever Gate % is set to, and keeps sounding until the next step's note has started, so the two overlap.
- **On the 303** the pitch glides into the next note without retriggering, as on a real TB-303.
- **Over MIDI** the overlapping notes make 303 clones and other mono synths slide.
- **On CV** the gate stays open while the pitch moves.
- **On other Deluge synths** set Polyphony to Legato and turn up Portamento to hear a glide.
- Sliding into the same note ties it: the note carries on without retriggering. Sliding into a rest plays a normal note, as on a 303.
- Octaves and slides are kept together, so you can shift a slide step's octave and it stays a slide.

### Accent

- **Hold a note and click the left/right knob** (press and let go without turning) to accent that step. The display shows **ACC**; click again for **OFF**. Holding several notes sets them all, and a ratchet's notes change together.
- An accent is just velocity: accented notes go to 127, and **OFF** puts them back to the track's default velocity (never above 99, so they always go plain). Holding a note and turning the left/right knob still sets any velocity, and the step turns yellow and accents from 100 up.
- **New steps are always plain.** A new step comes in at the track's default velocity, but never above 99, and an accented step you touch never becomes the default (the Deluge normally takes the velocity of the last note you touched as the default for new ones). Velocities under 100 still carry over as usual.
- **On the 303** any note at velocity 100 or more is accented, as on a real TB-303: louder, the filter opening further and decaying faster (see [303 synth](#9-303-synth)).
- **On other Deluge synths** an accent plays louder, wherever velocity is patched (to level, by default).
- **Over MIDI** accented notes go out at velocity 127.
- **On CV** set CV2 to velocity to send accents as a voltage.
- Press and turn the left/right knob still nudges the note, as before.

### Swapping synths

Write a line, then try it on other synths: the line keeps its octaves, slides and accents.

- **Another mono synth keeps the mono sequencer on:** a 303, any synth set to **MONO** or **LEGATO** polyphony (every BRASH101 preset, most BROOG ones), or a MIDI or CV track. This works for any preset change: turning SELECT through presets in the clip, the synth browser, or the Load menu.
- **A poly preset parks the line** (polyphony **POLY**, **AUTO** or **CHOKE**): the clip leaves the mono sequencer and plays as a normal clip, without the line's octave shifts and slides. The next mono synth brings it back exactly as it was, so you can scroll through a folder of mixed presets.
- **Changing SYNTH MODE away from the 303** keeps the line on the mono sequencer, whatever the new engine.
- Turning **Mono Seq** on or off in the clip menu ends a park: from then on it stays as you set it.
- Only clips with notes are carried over. An empty clip behaves as before.

### Copying a line

- Copy and paste as on any clip: hold **LEARN** and press the left/right knob to copy what's on screen, **SHIFT + LEARN** and press it to paste. Every step keeps its octave, slide and accent, on this clip or another mono one.
- The Deluge's own pattern files keep them too: hold **SAVE** and press the left/right knob to save the line, **LOAD** and press it to load one. Loading stops playback.

### Colours

| Pad | Means |
|---|---|
| White | A note in its own octave |
| Red, deeper per octave | Shifted up 1 to 4 octaves |
| Blue, deeper per octave | Shifted down 1 to 4 octaves |
| Orange tint | Edited: nudged, ratcheted, or given a probability, iterance or fill |
| Green tint | A slide step |
| Yellow tint | An accented step (velocity 100 or more) |
| Dim | The note's tail |

### CUSTOM voltages (CV only)

Set **Mono Scale** (**MSCL**) to **CUSTOM** and each of the 8 rows sends its own voltage instead of a scale note:

- Hold a row's audition pad and turn the **lower gold knob** to set its voltage, from 0 to 10 V in 10 mV steps (1 mV with SHIFT held). The output follows as you turn, so you can tune by ear.
- The rows start as a major scale between 0 and 1 V.
- Octave shifts add or remove 1 V on top of the row's voltage.

### How it plays

- **Synth and MIDI:** a note's octave moves the note it plays. Each row remembers which octave its note started in, so note-offs always match.
- **CV:** the octave, or the CUSTOM voltage, goes straight into the pitch voltage.
- **Limits:** recording live into a mono clip resets recorded notes to their own octave. One note per column is enforced when you place notes by hand, so pasting or nudging can still stack two in a column. On CV, the arpeggiator and pitch-bend changes can override the octave and CUSTOM voltages.

<details>
<summary>Changelog</summary>

- **v1.81:** *fixed:* pasting a line, or loading it from a pattern file, lost its octaves and slides.
- **v1.69:** lines keep the mono sequencer when you swap to another mono synth, and park on a poly one. New steps always come in plain.
- **v1.68:** accent steps.
- **v1.54.1:** *fixed:* on a clip with no notes, pressing and turning the up/down knob didn't change octave (since v1.23), so you had to place notes first.
- **v1.23:** *fixed:* loading a song with a mono clip lost the rest of that clip (notes included) and every clip after it, and a kit or synth left with no clip was thrown away (**E044** on test builds). The files were never damaged.
- **v1.16.2:** *fixed:* a new synth clip, or SHIFT + SYNTH's first preset, could come up as an old unsaved 303 left in memory, bringing the mono sequencer and scale lock with it.
- **v1.16.1:** mono clips always play in scale mode.
- **v1.15.1:** *fixed:* a lone note on the root row jumped the grid down an octave.
- **v1.7.1:** the 8 rows follow octave transposes of the whole clip.
- **v1.7:** slide steps.
- **v1.2:** the mono sequencer, for synth, MIDI and CV tracks.

</details>

[Back to top](#readme-top)

## 5. Endless Record

On the stock Deluge, hitting RECORD while a new clip is already playing records in a loop, so you're stuck inside the clip's length. To record for as long as you like, you have to stop, arm RECORD and press PLAY. Endless Record gives you that second way of recording without stopping playback.

### Turning it on

1. **SHIFT + press SELECT** to open Settings, then go to **Community Features** (**FEAT**).
2. Turn **Endless Record** (**ENDL**) on. It's off by default.

### Using it

- **Hit RECORD while playing.** Every empty clip that's playing starts recording straight away. Each time it reaches its end it grows by its own length, so a 1-bar clip grows a bar at a time. The clip stays lined up with the bars, so if you start halfway through a bar, the first half stays empty.
- **Hit RECORD again to stop.** RECORD blinks, and your notes keep recording until the next bar line. Then recording switches off and the clip's length is set there.
- **Hit RECORD while it's blinking** to cancel the stop and keep recording.
- **Press STOP while it's blinking** and recording switches off with playback.

### Good to know

- It works on synth, kit, MIDI and CV clips that are playing and have no notes yet. Clips that already have notes overdub in a loop, as normal. Audio clips work as normal.
- Song view only, not the arranger.
- With it on, the blink-and-stop-at-the-bar also applies when you record the stock way (stop, arm RECORD, press PLAY).
- If you stop just after a bar line, the clip has already grown, so you'll get one extra empty bar.
- It's what closes the loop on a [MIDI loop track](#20-midi-loop-tracks).

[Back to top](#readme-top)

## 6. Drum synth

Synthesised drums as a Deluge oscillator. A drum synth row is still a normal Deluge sound: its envelopes, filters, FX, mod matrix, automation and parameter locks all work on top.

The engines:

- **Kick / tom** (**DRUM**), **Snare** (**SNAR**) and **Cymbal / hat** (**METL**): ported from the drum voices of the open source LXR-02 firmware by Erica Synths.
- **DXIA** (**DX-L**, **DX-B**, **DX-C**): three sine operators and a carrier, phase modulating each other in three routings.
- **DIIA** (**DI-G**, **DI-I**, **DI-H**): inharmonic, metallic partials with a noise strike, in three variants.
- **Cyc engines:** **Cyc Kik** (**KIK**), **Cyc Snr** (**SNR**), **Cyc Metal** (**CMTL**), **Cyc Perc** (**PERC**), **Cyc Tone** (**TONE**), **Cyc Chord** (**CHRD**), **Vtg Snr** (**VSNR**) and **clap eng** (**CLAP**). Modelled on the Model:Cycles' six machines and the Syntakt's SD VINTAGE and CP VINTAGE, with the same knobs and starting values.
- **GIN** (**GIN**): the drum voice from SquareWave Studio's GIN for the OP-1, built on Eric Lewis's libpo32, a PO-32 style drum synth. A tone with a pitch sweep, LFO or noise modulator, and a filtered noise layer with its own envelope, mixed, driven and EQ'd. See [GIN](#gin).
- **ULTRAKIK** (**ULTRAKIK**): a kick engine. One swept oscillator into a wavefolder, four kinds of drive, grit, a click and a clean sub, with sixteen presets. See [ULTRAKIK](#ultrakik).
- **TRIBE** (**TRIBE KICK** to **TRIBE COWBELL**): an 808 / 909 drum machine, eight voices with an 808 > 909 knob each. See [TRIBE](#30-tribe).

### Making a drum synth kit

1. In clip view on an empty clip, press **SHIFT + KIT**.
2. The **New kit** (**NEW**) menu opens. Turn **SELECT** to a kit type and press **SELECT**:
   - **Kit** (**KIT**): a normal, sample based kit.
   - **Cycles** (**CYCL**): eight Cyc engine rows, from the bottom: the Model:Cycles' usual six tracks, **KIK**, **SNR**, **METAL**, **TONE**, **PERC** and **CHORD**, then **CLAP** (clap eng) and **PERC2** (Cyc Perc a fifth up). They play at the note as the Cycles does at its default tune.
   - **LXR** (**LXR**): eight LXR voice rows, from the bottom: **KICK**, **SNARE**, **CH** (closed hat), **OH** (open hat), **LTOM**, **HTOM**, **CYM** and **PERC** (a short, woody perc on the drum voice). The two hat rows choke each other.
   - **GIN** (**GIN**): eight GIN rows, from the bottom: **KICK**, **SNR**, **HAT1**, **HAT2**, **PERC1**, **PERC2**, **CLAP** and **OTHER**, on the 808 kit. The two hats choke each other, and each row is tuned to its sound.
   - **TRIBE** (**TRIBE**): eight TRIBE rows, from the bottom: **KICK**, **SNARE**, **CH**, **OH**, **RIM**, **TOM**, **CLAP** and **CYM**, on the TRIBE kit. The two hats choke each other. See [TRIBE](#30-tribe).
   - **ULTRAKIK (single row only)** (**UKIK**) and **XIA (single row only)** (**XIA**): put that engine on the kit's selected row only, and open **SYNTH MODE** on it so you can pick another engine from there. On a track that isn't a kit yet, a sample kit is made first.

Vtg Snr, clap eng, DXIA and DIIA are picked per row in SYNTH MODE.

The rows an LXR, Cycles, GIN or TRIBE kit makes are its **preset rows**. Their audition pads are softly coloured by the engine each plays: blue for the Cyc engines, orange for the LXR voices, green for DXIA and DIIA, pink for GIN and ULTRAKIK, red for TRIBE (brighter on the selected row).

Every Bribeluge kit has eight preset rows, which is what lets them swap in and out of each other so easily, and lets you build around them.

- **Swapping kits:** pick another kit in the SHIFT + KIT menu and the kit changes in place, row for row: row 1 becomes the new kit's row 1, and so on up to row 8, in every clip of the kit. The notes stay on their rows, so a pattern written on a Cycles kit plays straight away on TRIBE, LXR or GIN.
- **Adding rows:** tap an empty audition pad under the kick or over the top row and a new row appears there with **SYNTH MODE** open, to make it any engine, **Sample** or FM. Holding the empty pad and pressing **LOAD**, **SYNTH**, **MIDI** or **CV** works as on any kit. Added rows aren't coloured.
- **Added rows are kept:** rows you add above or below the kit stay exactly where they are, with their sounds and notes, when you swap the kit for another or change its preset. Only the kit's own eight rows change.
- **The kit's own rows keep their order:** they can't be deleted (hold a note pad on the row and press **SAVE/DELETE**: the screen shows **CANT**), so every kit lines up with every other. Rows you added delete as on any kit.
- **Kits with fewer rows:** a Cycles kit saved with six rows or an LXR kit saved with seven gets its missing rows the first time you open its presets, turn **SELECT** on it or swap it. They go in straight over its top preset row, under anything you added above.
- **To a sample kit:** a preset kit with added rows can't be swapped for a plain **Kit**, as the added rows would lose their sounds: the screen shows **CANT**.

### Kit presets

On an LXR, Cycles, GIN or TRIBE kit, **SHIFT + KIT** opens **Kit presets** (**PRST**): the kit files in `KITS/LXR`, `KITS/CYCLES`, `KITS/GIN` or `KITS/TRIBE` on the card.

1. Turn **SELECT**. Each preset plays on the preset rows straight away, pattern running. Notes, added rows and the other rows stay as they are, and the audition pads still play the rows.
2. **SELECT** (or **KIT**) keeps the one showing. **BACK** puts the kit back as it was and goes up to the Kit / LXR / Cycles / GIN menu: its own type goes back into the presets, another swaps the kit in place, row for row.

The list is **Default** (the rows as SHIFT + KIT makes them) and then the presets in name order. On a GIN kit, Default is replaced by GIN's sixteen built in kits (on a TRIBE kit, TRIBE's eleven), so there's nothing to copy to the card. It opens on the preset the kit is on (kept with the kit when you save), or **Current** if it's on none of them.

- **Cycles presets:** sixteen kits of my own, bank E of my Model:Cycles kits, converted for the Cyc engines: copy [`presets/KITS/CYCLES`](presets/KITS/CYCLES) to `KITS/CYCLES` on the card. Each has eight rows: the six from the Cycles, then a **CLAP** and a **PERC2** of its own.
- **LXR presets:** sixteen kits by **Hrtl** from the free [LXR-02 pack Erica Synths released in 2022](https://www.ericasynths.lv/news/fresh-kits-and-patterns-lxr-02-hrtl/), converted for the drum synth: copy [`presets/KITS/LXR`](presets/KITS/LXR) to `KITS/LXR` on the card. Close to the originals rather than identical (see the folder's README). Each has an eighth row, **PERC**: the kit's own high tom voice a fifth up and shorter. Every row sits between 15 dB under its kit's kick and the kick (levels fixed 2026-12-13: re-copy the folder if your card's kits are older).
- **Presets with fewer rows:** a preset saved with six or seven rows still loads. The kit's rows above those keep the sounds they had.
- **Making presets:** a preset is an ordinary kit file. Set the kit up, press **SAVE**, go into `KITS/LXR`, `KITS/CYCLES`, `KITS/GIN` or `KITS/TRIBE` (made the first time you open the list) and save, over an existing preset or under a new name. Only the preset rows are read back. [`tools/lxr_to_deluge.py`](tools/lxr_to_deluge.py) converts LXR-02 .SND kits.
- **The kit takes the preset's name:** keeping a preset renames the kit after it, so the name stays on the display (and in Glass) after the next audition instead of going back to **KIT 0xx**. **Default** on an LXR or Cycles kit keeps the kit's own name. The renamed kit is the song's own until you save it as a kit.
- **Turning SELECT in the clip** steps to the next or previous preset in the same list and keeps it, without opening the list. It goes round at the ends.
- **Picking LXR, Cycles or GIN** in the New kit menu opens that kit's presets on the top one: the first preset in its folder, or Default if there's none (GIN: its first built in kit).
- Swapping sounds clears the undo history.

### Choosing an engine

Every engine and variant is in one list, **SYNTH MODE**. Hold a row's audition pad and press the **SYNTH MODE** pad (or the **OSC1 TYPE** pad on a drum synth row, which opens the same list):

| Group | Choices |
|---|---|
| The Deluge's own | **Sample** on a kit row (**Subtractive** on a synth), FM, Ringmod, 303 (synths only) |
| LXR voices | Kick / tom, Snare, Cymbal / hat |
| DXIA | DXIA L, DXIA B, DXIA C |
| DIIA | DIIA G, DIIA I, DIIA H |
| Cyc engines | Cyc Kik, Cyc Snr, Cyc Metal, Cyc Perc, Cyc Tone, Cyc Chord, Vtg Snr, clap eng |
| GIN | GIN (starts on the 808 kick) |
| ULTRAKIK | ULTRAKIK (starts on its ULTRA preset, at C2 on a kit row) |
| [TRIBE](#30-tribe) | TRIBE kick, snare, hat, rim, tom, clap, cymbal, cowbell (each starts as it sits in the TRIBE kit) |
| [BRIBERING MODE](#21-bribering-mode) | Bribering modal, sympathetic, string, FM, chord (listed after 303) |

- Each engine you pick starts from its defaults, set up as its kit row is: transpose, envelopes, filters open (the high pass on for the cymbal), osc 2 and noise off, tune centred, whatever the row was before. So what SYNTH MODE previews is what the kit plays. FX are left alone.
- **Envelopes:** every drum engine shapes its hits with its own decay (the LXR voices' Decay, DXIA and DIIA's engine decay, the Cyc engines' amp decay). The Deluge envelope around it is open (attack 0, sustain full) with a release long enough for that decay to ring out after the note ends, so one tap plays the whole hit and gated sounds follow the note.
- A row that wasn't a drum synth also gets envelope 2 as a short blip (attack 0, decay 5, sustain 0, release 0) to patch to pitch for a snap.
- **DXIA and DIIA presets:** each variant starts on a preset, level with the other engines: DXIA L a tight kick, B a knocky kick, C a long deep kick (envelope 2 on pitch drops them from about 200 Hz), DIIA G a snare-ish noise perc, I a zap, H metallic noise.

### Shortcut pads

Every drum engine has the same settings on the same pads, in the **MOD1** and **MOD2** columns. Hold **SHIFT** and press a pad to open its setting. Decay is on the decay pad on every engine, drive on the drive pad, and so on. An engine without a setting leaves its pad empty.

- **MOD1, from the bottom up:** Decay, Drive, Pitch, Pitch envelope amount, Pitch envelope speed, Character A, Character B, Extra 1.
- **MOD2, from the bottom up:** Extras 2 to 9, each engine's own settings.
- **OSC1 TYPE** opens SYNTH MODE. On BRINGS, BROPHET, BRUNO106 and BROOG, which lay out as synths (see [BRIBERING MODE](#21-bribering-mode), [BROPHET](#24-brophet), [BRUNO106](#26-bruno106) and [BROOG](#34-broog)), OSC1 TYPE is their model or wave: use the SYNTH MODE pad instead.
- **Every other pad is the Deluge's own:** OSC1 level and transpose, OSC2 (a real second oscillator on a drum row), envelopes, filters, FX and the mod FX pads. The few whose Deluge setting a drum engine borrows for its controls (osc 1 pulse width, both oscillators' feedback and wave index) do nothing on a drum row, except on ULTRAKIK, which puts its extra settings there.
- **Gold knob pairs** sit in one column: Drive / Decay, Pitch envelope speed / amount, Character A / B.

| Pad | Kick / tom | Snare | Cymbal / hat | DXIA | DIIA | Cyc engines | GIN | ULTRAKIK |
|---|---|---|---|---|---|---|---|---|
| MOD1 row 1 (bottom) | Decay | Decay | Decay | Engine decay | Engine decay | Amp decay | Decay (both) | Decay |
| MOD1 row 2 | Drive | Drive | Drive | Drive | Drive | Drive | Drive | Drive |
| MOD1 row 3 | Pitch | Pitch | Pitch | Pitch | Pitch | Pitch | Pitch | Pitch |
| MOD1 row 4 | Pitch amount | Pitch amount | | | | Sweep | Mod amount | Sweep |
| MOD1 row 5 | Pitch decay | Pitch decay | | | | Contour | Mod rate | Sweep time |
| MOD1 row 6 | FM amount | Noise mix | FM amount | Blendex 1 | Weight | Color | Mix | Fold |
| MOD1 row 7 | Mod pitch | Noise cutoff | FM 2 amount | Freq 1 | Alloy | Shape | Noise freq | Grit |
| MOD1 row 8 (top) | Pitch curve | Pitch curve | Mod 2 pitch | Punch | Punch | Punch | Mod mode | Punch |
| MOD2 row 1 (bottom) | Osc wave | Osc wave | Osc wave | Blendex 2 | Shape | | Tone wave | Sub |
| MOD2 row 2 | Osc mode (FM / mix) | Noise rate | Mod wave | Freq 2 | Strike | | Tone attack | Hold |
| MOD2 row 3 | Mod wave | Noise filter | Mod pitch | Blendex 3 | | | Tone decay | Click |
| MOD2 row 4 | Mod fine | Noise resonance | Mod fine | Freq 3 | | | Noise filter | Click type |
| MOD2 row 5 | Transient | Transient | Transient | | | | Noise reso | Click tone |
| MOD2 row 6 | Transient level | Transient level | Transient level | | | | Noise env | Bend |
| MOD2 row 7 | Transient speed | Transient speed | Transient speed | | | | Noise attack | Bend time |
| MOD2 row 8 (top) | | | Mod 2 wave | | | | Noise decay | Crush |

- **Cyc names:** Sweep / Contour are Pitch sweep / Mod envelope on Vtg Snr and Spacing crunch / Body envelope on clap eng; Color / Shape are Inharm / Freq complex and Body char / Balance. On Cyc Tone, Cyc Chord and clap eng, Sweep and Contour shape something other than pitch (see [Cyc engines](#cyc-engines)).
- **Drive** on the Cyc engines is the engine's drive (0 clean, 100 to start, 127 full saturation). **Punch** is its own pad, at the top of MOD1.
- **ULTRAKIK on OSC1:** PULSE WIDTH is its body wave, RETRIGGER its snap, FEEDBACK its drive type and WAVE INDEX its presets. OSC1 LEVEL, TRANSPOSE, TYPE and NOISE keep their jobs.
- **No pad:** Mod 2 fine on the Cymbal / hat, and GIN's EQ freq, EQ gain and level. They're in the sound menu under **Drum synth**.

### Gold knobs

Every drum synth row and the 303 share one layout, after the Cycles' knobs. It's set whenever the sound loads, however it was saved, and follows the shortcut pads' shared settings.

| Knob | Every drum engine |
|---|---|
| Attack / Release | **Drive / Decay** (the envelope's attack and release are still in its menu) |
| Mod rate / Mod depth | **Pitch envelope speed / amount** |
| CUSTOM 1 | Tune |
| CUSTOM 2 / CUSTOM 3 | **Character A / B** (never decimation / bitcrush on a drum synth row) |

| Engine | Mod rate / Mod depth | CUSTOM 2 / CUSTOM 3 |
|---|---|---|
| Kick / tom | Pitch decay / Pitch amount | FM amount / Mod pitch |
| Snare | Pitch decay / Pitch amount | Noise mix / Noise cutoff |
| Cymbal / hat | LFO rate / Vibrato (no pitch envelope) | FM amount / FM 2 amount |
| DXIA | LFO rate / Vibrato (no pitch envelope) | Blendex 1 / Freq 1 |
| DIIA | LFO rate / Vibrato (no pitch envelope) | Weight / Alloy |
| Cyc engines | Contour / Sweep (Mod envelope / Pitch sweep on Vtg Snr, Body envelope / Spacing crunch on clap eng) | Color / Shape (Inharm / Freq complex on Vtg Snr, Body char / Balance on clap eng) |
| GIN | Mod rate / Mod amount | Mix / Noise freq |
| ULTRAKIK | Sweep time / Sweep | Fold / Grit |

- With **Pad Guides** off (it starts on), the drum knobs keep an older layout that doesn't follow the pads. The knobs are set when a sound loads, so reload the song after switching it.

Every continuous drum synth setting is a Deluge parameter, so it can be parameter locked (hold a step and turn) and automated.

### Modulation and automation

- **Mod matrix:** every continuous setting on every engine can be modulated. Open the setting (its pad or the Drum synth menu) and press a mod source pad, as for any Deluge parameter: LFOs, envelopes, velocity, note, random, aftertouch and MPE all work. Each voice gets its own modulation, so velocity on Decay or random on Color changes every hit.
- **Depth:** the same on every setting. A cable at 50 with its source at full moves the setting 64 steps, from the middle to either end.
- **Automation view:** on a drum synth row the MOD1 and MOD2 columns follow the drum synth's shortcut pads, so each setting is on the pad you already use for it. Pads holding a choice (waves, modes, filter type, Punch) or the pitch are blank.
- **GIN EQ freq** is a parameter too, so it can be locked, automated and modulated. EQ gain and GIN level are row settings.

### Cyc engines

| Engine | Color | Shape | Sweep | Contour |
|---|---|---|---|---|
| Cyc Kik | Odd harmonic drive | Rounder, then spiky and buzzy, then noisy around 96 | Pitch drop depth and speed | Length of the pitch drop, short blip to long boom, plus the knock at the start |
| Cyc Snr | Rattle tuning | Rattle from tonal to noise | Body pitch drop | Noise dies early, leaving a tone |
| Cyc Metal | Spread of the partials | Density | Pitch drop | How fast the top end dies |
| Cyc Perc | Bright overtone | Modulation, hollow to gnarly | Pitch drop | Overtone decay and the length of the pitch drop |
| Cyc Tone | FM ratio, knob / 12 (24 = 2) | FM index | Index burst at the start | Index decay |
| Cyc Chord | Voicing | The chord, 38 of them in the Cycles' order | Wave, sine to buzzy | How fast the wave mellows |
| Vtg Snr | Inharm: body ratio | Freq complex: snares | Pitch sweep | Mod envelope |
| clap eng | Body char | Balance: tail against claps | Spacing crunch: gap between claps | Body envelope |

- **Drive** starts at 100: a soft clipper after the amp decay that gets louder as you turn it up and hard clips at 127, cleaning up as each hit dies away.
- **Amp decay** starts longer than the original machines' (for example 50 on Cyc Kik, 60 on Cyc Snr, 80 on Cyc Chord).
- **Punch** (the top MOD1 pad) squares up and lifts the attack.
- They sound close to the originals, not identical: the same knobs and starting values, with the sound behind each knob measured from the originals and rebuilt. Cyc Kik's Contour, which barely did anything on the Cycles, sets the length of the pitch drop and the knock here, and on Cyc Perc Contour stretches the pitch drop too.

### GIN

GIN is the drum voice from [SquareWave Studio's GIN](https://github.com/squarewave-studio/op1-mods) for the original OP-1, which builds on Eric Lewis's [libpo32](https://github.com/ericlewis/libpo32), a PO-32 style drum synth. Each sound is two layers:

- **Tone:** a sine, triangle or saw with its own attack and decay, bent by a **Mod mode**: a decaying **sweep**, a **sine** LFO (at audio rates it frequency modulates the tone, for bells, cowbells and metal), or filtered **noise**.
- **Noise:** white noise through a low, high or band pass filter (or none), with its own attack and decay and an envelope that is exponential, linear or **modulated**, a decaying train of bursts for claps.
- **Mix** pans between them (0 tone, 64 both, 127 noise), then drive, a peak EQ and the GIN level, before a clipper.

Sixteen kits are built in, eight sounds each on the rows KICK, SNR, HAT1, HAT2, PERC1, PERC2, CLAP and OTHER. They're my own sounds, made for the Deluge (GIN's factory kits aren't included). Cycle through them with **SHIFT + KIT** on a GIN kit, or load any single sound onto a row with **GIN sound** (**GSND**) in the Drum synth menu.

| Kit | Style | Other |
|---|---|---|
| 808 | Classic analogue | Cowbell |
| 909 | Punchy, driven kick | Rim shot |
| ELEC | Electro: zaps, FM hats | Laser |
| MINI | Minimal, short and clicky | Bleep |
| INDU | Industrial, everything driven | Noise-bent saw |
| DUST | Lo-fi, tops rolled off | Rim tick |
| RUMB | Techno rumble, FM ride | Sub boom |
| ZAP | Fast deep sweeps, pews | Wobble blip |
| BOOM | Trap: long tuned 808, crisp tops | 808 tom |
| TITE | Tight and woody | Side stick |
| METL | Metallic: FM bells and gongs | Cowbell |
| DUB | Deep and round, syndrums | Falling syndrum |
| BLIP | Glitch: bleeps and broken noise | Noise-bent triangle |
| BRKS | Breakbeat crunch | Crash |
| PERC | Hand percussion: frame drum, shakers, congas | Clave |
| CHIP | 8-bit: triangle kick, raw noise | Coin |

- **Knobs:** Drive / Decay on attack / release, **Mod rate / Mod amount** on mod rate / depth (64 is none: above, the sweep starts high and falls; below, it starts low and rises), tune on CUSTOM 1, **Mix / Noise freq** on CUSTOM 2 / 3, as on GIN's own front panel.
- **Decay** moves the tone and noise decays together: 64 leaves the sound as it is, 0 is about 60 times shorter, 127 about 60 times longer. **Tone decay** and **Noise decay** are on their own pads.
- The pitch is the note and the row's transpose, not a setting: each kit row is tuned to its sound. Velocity works through the Deluge's usual velocity setting. There's no A / B morph (parameter locks do that job), and turning a knob changes a hit that's already playing.

### ULTRAKIK

ULTRAKIK is a kick engine, synthesised rather than sampled (put a sample on OSC2 if you want one on top). It starts as a thick, low thump with drive, fold, grit and a dark click already on and a short tail, and bends into long gliding 808s, hard 909s and fully broken kicks. Pick it in SYNTH MODE: on a kit row it plays at C2, on a synth at the note.

**How it works.** One oscillator (sine, round, triangle or saw) swept down from above by **Punch**, a very fast pitch spike (the beater), and **Sweep**, a slower drop (the boom). **Bend** moves the pitch slowly over the hit for 808 slides and drops, and **Snap** sets the phase it starts on. Then the amp (**Hold**, then **Decay**), a wavefolder (**Fold**), the **Drive** (Warm, Hard, Tube or Fuzz), **Grit** riding on the driven peaks, the **Click** (Thud, Tick, Noise or Zap), the **Crush**er, and **Sub**: a clean sine of the body under it all, so the low end survives whatever happens above it. Every setting peaks just under full scale.

| Pads | From the bottom up |
|---|---|
| MOD1 | Decay, Drive, Pitch, Sweep, Sweep time, Fold, Grit, Punch |
| MOD2 | Sub, Hold, Click, Click type, Click tone, Bend, Bend time, Crush |
| OSC1 | PULSE WIDTH body wave, RETRIGGER snap, FEEDBACK drive type, WAVE INDEX presets |

Its twelve continuous settings (everything on MOD1 and MOD2 except Pitch, Click type, Bend time and Crush) are parameters: lock them, automate them, modulate them. Gold knobs: Drive / Decay on attack / release, **Sweep time / Sweep** on mod rate / depth, **Fold / Grit** on CUSTOM 2 / 3.

**Presets.** Hold SHIFT and press OSC1 WAVE INDEX on an ULTRAKIK row (or **Kick preset**, **KPRE**, in the Drum synth menu) and turn SELECT: each turn loads the next preset, so you can play the row while you go through them. Press SELECT to leave. A preset sets every ULTRAKIK setting and the envelope release; on a kit row it also sets the pitch. FX are left alone.

| # | Preset | Kit row note | Sound |
|---|---|---|---|
| 1 | DEEP 808 | C1 | Clean, long sine 808 with a soft tick |
| 2 | GRIME SLIDE | C2 to C1 | Long 808 that slides down an octave |
| 3 | BOOM ROOM | C1 | Slow, deep sweep: a big round boom |
| 4 | 909 THUMP | C2 | Round body, short tick, tight |
| 5 | ULTRA | C2 | The default: thick, low thump with drive, fold, grit and a dark thud |
| 6 | CLUB 909 | C2 | Round body into hard clip, bright tick, hard snap |
| 7 | TUBE FAT | C2 | Triangle into heavy tube drive |
| 8 | TRAP KNOCK | C1 | Long 808 pushed hard into tube drive |
| 9 | HARDSTYLE | C2 | Saw, heavy drive and fold, long tail |
| 10 | DISTORTO | C2 | Hard clipped 909 with a noise burst and grit |
| 11 | RUMBLE | C2 | Long, gritty, driven: a techno rumble |
| 12 | GABBER | C2 | Full drive into hard clip, folded, long and thick |
| 13 | BITCRUSHER | C2 | Saw into hard clip, crushed, zap click |
| 14 | FUZZ BOMB | C2 | Triangle into fuzz, heavy grit |
| 15 | FOLD STORM | C2 | Folded almost all the way, bright and metallic |
| 16 | ANNIHILATE | C2 to C1 | Everything up, crushed, dropping an octave fast |

- **808 lines:** on a synth track, set polyphony to **LEGATO**, add some portamento and set Decay to 127 (it holds while the note does), then overlap notes to slide.
- **CPU:** a kit of ULTRAKIK sounds uses slightly less than recordings of the same sounds: 44.2% against 46.3% on my test song (v1.80). Each stage switches off once it's done.
- **Known issue:** on some rows of the Deluge's sample kits ULTRAKIK can stay silent when picked in SYNTH MODE. It plays on LXR, Cycles and GIN kit rows and on most sample kit rows.

### Snappy decay

**Snappy decay** (**SNAP**), in the sound menu of any drum synth row, makes the amp envelope's decay and release follow a steeper curve: tighter hits, and the same decay setting sounds about half as long. It starts off on new drum synth rows, as each engine's own decay does the shaping, and is saved with the row.

### Good to know

- The full settings list and a pad-per-setting editor (GIN has its own) are in the sound menu under **Drum synth** (**DRUM**). In the pad editor, turn the horizontal encoder or press **SCALE** (left) and **CROSS SCREEN** (right) to move between settings; both buttons are lit while it's open. **Load preset** (**PRST**) there has the seven kit sounds and each DXIA and DIIA variant.
- **SHIFT + press SELECT > CPU load** (**LOAD**) shows the audio engine's load, for checking how many drum synth voices you can run.
- **Settings > Render headroom** (**HEAD**), the community firmware's page, new in v1.80: the fewest samples left waiting to play (**MIN**), how often it came close to running out (**NEAR**) and how often it did (**UNDR**). It counts from when you open it.
- **CPU:** from v1.80 a kit on any of these engines uses less than the same kit played from recordings of its sounds. The figures are on the [performance page](https://www.thisisbribery.com/bribeluge/performance/).
- **One voice per row:** a kit row on a drum engine plays one voice, like a drum machine. A new hit cuts the last one and starts again, whatever the row's gate length or polyphony setting, so ratchets, Autofill fills and long notes never pile voices up. Choke groups work as normal.
- **Settings > Defaults > High CPU Indicator** (**CPU**) set to **ON** makes the **PLAY** button blink whenever the Deluge runs out of CPU and cuts notes to keep up (voice stealing). It's off until you turn it on.
- **As loud as a sample:** every drum engine plays at the level a sample row does. Up to v1.55 they all came out 12 dB quieter, so a song or kit saved on an earlier version plays its drum engine rows 12 dB louder now: turn those rows down if the balance was set around the old level.
- **Tails:** each hit ends once it's 60 dB down. The Cyc engines fade out over the last few samples. When the CPU runs short, a hit that's 40 dB down is cut before notes you can still hear.
- The Cycles engines build their sines from a lookup table, to keep their CPU down. Metal's feedback is chaotic, so its waveform never comes out exactly the same from one build to the next, but it sounds the same.
- **Kicks send to the sidechain.** Cyc Kik, ULTRAKIK, the LXR kick and the GIN kick sounds send full to the sidechain when a preset kit loads, when one is picked on a row or a synth (SYNTH MODE, an ULTRAKIK preset, a GIN kick sound, the LXR kick preset), and when a kit or synth preset loads from the card (LXR drum and GIN sounds there only if named kick, kik or bd, as kick samples are). Picking something else lets go of the full send. Songs keep what they were saved with.
- Kits with drum synth rows won't play those rows on firmware without them.
- The full reference is in the source patch, at `website/src/content/docs/features/drum_synth.mdx`.

<details>
<summary>Changelog</summary>

- **Presets update, 2026-12-13:** LXR kit levels fixed: quiet and silent hats, cymbals and toms brought up, every row within 15 dB of its kick.
- **v1.56:** every drum engine 12 dB louder, level with sample rows.
- **v1.49:** a drum engine kit row plays one voice and retriggers it.
- **v1.45.1:** keeping a kit preset renames the kit after it.
- **v1.40:** every Bribeluge kit has eight rows and swaps for another in place, row for row. Rows added above or below are kept. Cycles gains **CLAP** and **PERC2**, LXR gains **PERC**.
- **v1.39.1:** **SCALE** and **CROSS SCREEN** step through the drum synth pad editor.
- **v1.39:** TRIBE.
- **v1.32:** ULTRAKIK and XIA on a single row from SHIFT + KIT. 26 more LXR kits.
- **v1.22.2:** kick sounds send full to the sidechain.
- **v1.21:** ULTRAKIK, with its extra settings on the OSC1 pads.
- **v1.19:** turning SELECT steps a preset kit through its presets; picking a kit type opens on its top preset.
- **v1.18:** the Cycles engines' sines come from a lookup table, about a third to a quarter of the CPU, same sound.
- **v1.17:** hits end at 72 dB down (it was 100 dB, 80 on GIN), quiet tails are cut first when the CPU runs short.
- **v1.62:** hits end at 60 dB down, so each one is 16 to 21% shorter. Cyc Metal works its three oscillator pairs side by side, so it sounds a little different and slightly brighter at the top.
- **v1.16:** one shortcut pad layout for every engine, on MOD1 and MOD2. The gold knobs follow it (Pad Guides on); on the Cyc engines mod depth became Sweep and mod rate Contour. Automation view follows the pads.
- **v1.15:** Contour stretches the pitch drop on Cyc Kik and Cyc Perc. *Fixed:* CUSTOM 1 tunes rows loaded from preset kit files (it was on portamento).
- **v1.14:** drum synth settings in the mod matrix and automation view. GIN EQ freq became a parameter.
- **v1.13:** GIN, with sixteen kits built in.
- **v1.12:** kit presets (Cycles and LXR banks), preset rows, rows added from empty pads, engines picked in SYNTH MODE starting as their kit row does, one drum envelope. DXIA and DIIA start on presets, 6 dB louder.
- **v1.11:** Cycles-style gold knobs on every engine; LXR and Cycles kits on SHIFT + KIT. Drom1 and Drom2 renamed DXIA and DIIA.
- **v1.8:** the Cyc engines. *Fixed:* loading a song reset the LXR transient level and speed, and DXIA's Freq 2 and 3.
- **v1.4:** the drum synth.

</details>

[Back to top](#readme-top)

## 7. Saturation

The Deluge's own saturation squashes hard even at its lowest setting and gets quieter as you turn it up. This build replaces it with a one-knob drive that works like pushing an analog input stage: more drive is always denser and louder.

### Using it

**SHIFT + SATURATION pad**, or **FX > DISTORTION**, on any synth, kit row or audio clip. For a whole kit, turn **Affect Entire** on first: the kit's own **FX > DISTORTION** menu and the SATURATION pad now have it too.

- **Saturation** (**SATURATION**): the drive, **OFF** or 1 to 50. 1 is close to clean. The knob is gentle at first and steep at the top, up to +36 dB of gain into the curve. The peak level stays put while everything under it comes up, so it gets louder and thicker as you turn it.
- **Type** (**TYPE**): the curve.

| Type | 7-seg | Sound |
|---|---|---|
| **Tape** | **TAPE** | The default. Smooth and rounded, with a little even-harmonic warmth. Turns into a hard clip over the top half of the knob. |
| **Warm** | **WARM** | The softest knee and the most even harmonics. Hardens near the top. |
| **Clip** | **CLIP** | A firmer knee, more like an overdrive. Hardens sooner. |
| **Hard** | **HARD** | A hard clipper all the way. |
| **Fold** | **FOLD** | A wavefolder: bright and metallic as the drive rises. Best on bass and pads. |
| **Classic** | **CLAS** | The original Deluge saturation, unchanged. |

Hold **Affect Entire** while turning either setting in a kit row's menu to set every row at once.

### Good to know

- Songs and presets from the stock firmware load with **Classic**, so they sound the same. A sound that had no saturation starts on **Tape** when you turn it up.
- **Gold knobs, automation and MIDI:** the drive is a parameter. Learn it to a gold knob on any synth or kit row (open it with **SHIFT + SATURATION pad**, then hold **LEARN** and turn the gold knob, with its button's context selected), draw it in automation view on the SATURATION pad, MIDI learn it, or hold a step and turn to parameter lock it. Kit-level and audio clip gold knobs keep their fixed layout. On drum synth rows, the attack / release, mod rate / depth, CUSTOM 1 and CUSTOM 2 / 3 knobs are set again whenever the row loads, so learn saturation onto another knob there.
- Files store the drive as a parameter only, so other firmware loads them without saturation.
- Saturation sits after the filters and the amp envelope, as on the stock Deluge, so the sound's volume and velocity change how hard it drives.
- The curves are antialiased, so high notes alias less than with the original, except Fold, which aliases when pushed hard on bright sounds, as digital folders do.

<details>
<summary>Changelog</summary>

- **v1.16.1:** the drive became a parameter: gold knob learn, automation, MIDI learn and parameter locks. Files saved before keep their drive.
- **v1.5:** the one-knob drive and its curves replace the stock saturation. Older songs load as Classic.

</details>

[Back to top](#readme-top)

## 8. Sample start offset

Moves where a sample starts playing. It's a normal Deluge parameter, so every step can start from a different point.

### Using it

On any synth or kit row whose oscillator plays a sample:

- **SHIFT + the PULSE WIDTH pad** in the OSC1 or OSC2 column opens **Start offset** (**OFST**) for that oscillator. Pulse width does nothing on a sample, so the pad is reused. On synth waveforms it's still pulse width.
- The offset runs from **-512** to **+512**. **+256** starts halfway through the sample, and **+512** goes all the way round, back to the start. Negative values start earlier.
- **Offset wrap** (**WRAP**), just after it in the oscillator menu, is on by default. Off, the start stops at the sample's edges, and a negative offset that would start before the sample plays silence first.

### Per-step offsets

- **Automation view:** press the oscillator's **PULSE WIDTH** pad, then tap pads in each step's column to draw the offset across the pattern.
- **Gold knob:** in the Start offset menu, hold **LEARN** and turn a gold knob to put the offset on it. Then hold a step and turn that knob to lock the step.
- **Mod matrix:** patch velocity, an LFO or an envelope to it like any other parameter. Velocity to offset makes harder hits start later in the sample, for example.

### With loops

- The whole playback window moves, loop markers included. If that pushes the loop past the end of the sample, it plays from the loop start to the sample end, then from the sample start to the loop end, and repeats.
- In **LOOP** and **STRETCH** modes, changing the offset while a note is held moves playback straight away. A small click on the jump is normal.
- It works with reverse and time stretch too.

### Good to know

- The offset and its automation save with the song and the preset. Other firmware ignores them and plays from the normal start.
- Pitched notes with an offset skip the Deluge's sample cache, so they cost a little more CPU than the same note without one.

[Back to top](#readme-top)

## 9. 303 synth

A TB-303 style bass voice, ported from the open source [Open303](https://github.com/RobinSchmidt/Open303) by Robin Schmidt: its saw and square oscillator, its model of the 303's ladder filter, its envelopes, accent and slide. The Deluge's saturation, mod FX, EQ, delay, reverb, sidechain and volume all work after it.

### Turning it on

1. On a synth track, press the **SYNTH MODE** shortcut pad (or find **Synth mode** in the sound menu).
2. Choose **303**. The sound starts on an acid setting: cutoff 500 Hz, resonance and env mod well up, decay 400 ms.

A 303 track always plays from the mono sequencer, so its grid becomes the 8 fixed rows with octaves and slides, and the **Mono Seq** setting is hidden. Choose another synth mode to go back; the clip goes back to how it was.

### Controls

| Control | Where | What it does |
|---|---|---|
| **Cutoff** (**CUT**) | Gold knob Cutoff/Res (top), SHIFT + LPF FREQUENCY pad | Filter cutoff, 314 to 2394 Hz as on the 303 |
| **Resonance** (**RES**) | Gold knob Cutoff/Res (bottom), SHIFT + LPF RESONANCE pad | Filter resonance |
| **Env mod** (**ENV**) | Gold knob Mod rate/depth (bottom), SHIFT + OSC1 row 4 pad | How far the envelope opens the filter |
| **Decay** (**DCAY**) | Gold knob Mod rate/depth (top), SHIFT + ENV2 DECAY pad | The filter envelope's decay. The knob sets how much of the envelope is left at the end of a 16th at 130 bpm, about 30 ms at the bottom to 2.8 s at the top, so it changes a pattern evenly across its travel, and it acts as you turn it. It shapes the filter only, so turn up Env mod to hear it |
| **Drive** (**DRIV**) | Gold knob Attack/Release (top), SHIFT + LPF MORPH pad | An overdrive after the filter, on all three filters. At 2x [oversampling](#oversampling) it doesn't alias, thins the lows going into the clip and puts them back after so the bass stays full, adds a little lopsided warmth, and darkens from 12 kHz to 4 kHz as it goes up to keep the fizz down. Accents bite first, the resonance keeps its squelch, and it ends about 3 dB louder than clean. 0 is clean |
| **Amp decay** (**ADEC**) | Gold knob Attack/Release (bottom), SHIFT + ENV1 DECAY pad | How long each note's level dies away while held: 60 ms, Open303's own 1230 ms at the centre (where older 303s sit), holding at the top |
| **Accent** (**ACC**) | SHIFT + OSC1 row 1 pad | How hard accented notes hit |
| **Saw-square** (**WAVE**) | Gold knob CUSTOM 3, SHIFT + OSC1 row 3 pad | Fades from saw (0) to square (50) |
| **Slide time** (**SLID**) | Gold knob Portamento (bottom), SHIFT + OSC1 row 5 pad | How long a slide takes to arrive |
| **Filter** (**FILT**) | SHIFT + LPF MODE or OSC2 row 3 pad, the LPF MODE menu | **DIRT**, the TB-303 filter with saturation where the note meets the resonance; **303**, Open303's clean model of the TB-303's filter; or **LP18**, Open303's plainer 18 dB lowpass. A new 303 starts on DIRT, and so does a 303 saved without a filter setting |

They're all in the sound menu under **303** too. Every one except Filter is a Deluge parameter, so it can be parameter locked (hold a step and turn) and automated.

### Oversampling

The last item in the sound menu under **303**, **Oversampling** (**OVER**): how many times over the oscillator, filter and drive run for each sample the Deluge plays. It's saved with the sound.

| Setting | CPU, one 303 | Sound |
|---|---|---|
| **2x** (the default) | about 6% of the Deluge, the same as one note on a stock synth | Clean to 18 kHz, rolling off gently to 22 kHz: anything the drive and DIRT add above that is filtered off before it can fold back. The cutoff reaches 15 kHz |
| **1x** | less than 2x | Drive, DIRT and the clipper fizz in the top end as they fold back, the oscillator's top octave is duller, and the cutoff tops out at 7.5 kHz, so bright accents and big sweeps can't open all the way |

Open303 itself runs at 4x, which cost about 20% of the Deluge for one 303 voice when I measured it for v1.53 (see [Measuring CPU and memory](#measuring-cpu-and-memory)). I couldn't hear 4x pay for itself, so it's gone: every 303, saved before v1.53 or not, plays at 2x unless you pick 1x.

### Shikaka Piranha

Nine more controls, after the classic TB-303 mods, in the sound menu under **303 > Shikaka Piranha** (**SHIK**), on the OSC2 and FM MOD 1 columns' shortcut pads (from v1.78) and on Glass's [303 panel](#33-engine-panels). Every one starts where the 303 sits, so songs saved before v1.51 sound the same.

| Control | Where | What it does |
|---|---|---|
| **Acc decay** (**ACDY**) | SHIFT + OSC2 row 1 pad | The filter envelope's decay on accented notes. The centre is the 303's, half of Decay; it goes from an eighth of that to 8 times it, so accents can snap shut or bloom |
| **Soft atk** (**SOFT**) | SHIFT + OSC2 row 5 pad | Plain notes fade in over 0.3 to 30 ms, for a softer, rounder line. Off at the bottom. Accents stay instant |
| **Tracking** (**TRAK**) | SHIFT + OSC2 row 6 pad | The cutoff follows the note, through slides too. Off at the centre, up to 150% to the right; to the left it goes the other way, so low notes get brighter |
| **Filter FM** (**FFM**) | Gold knob CUSTOM 2, SHIFT + OSC2 row 4 pad | The 303's output moves its own cutoff at audio rate, so it bites harder on accents and turns metallic, then chaotic, as it goes up. Off at the centre, a different flavour each side |
| **Clipper** (**CLIP**) | SHIFT + FM MOD 1 row 1 pad | **OFF**, **SOFT** or **HARD**: clips everything above about 200 Hz after the amp and leaves the bass alone. Plain notes barely touch it; accents and Drive buzz |
| **Sweep** (**SWP**) | SHIFT + FM MOD 1 row 6 pad | The accent sweep: **NORM** is the 303's. **SLOW** builds up over a run of accents and lingers into the notes after; **FAST** kicks hard from rest, less with each accent close behind |
| **Acc sweep** (**ASWP**) | SHIFT + FM MOD 1 row 3 pad | **ON** as on a 303. **OFF**: accents no longer lift the cutoff or the level, they only change the filter decay |
| **Hi reso** (**HRES**) | SHIFT + FM MOD 1 row 4 pad | Extra resonance, growing to twice as much at the top of the Resonance knob, so the filter whistles and self-oscillates from the middle frequencies up. It has its own limiter, so the whistle sits on top of the note instead of swamping it, with Drive too |
| **Range** (**RANG**) | SHIFT + FM MOD 1 row 5 pad | **303** or **SHIK**: the cutoff from 100 Hz to 5 kHz instead of 314 to 2394 Hz, Env mod from none at all to well past the 303's most, and a fuller bottom end |

The four knobs are Deluge parameters, so they can be parameter locked and automated; the five switches are settings of the sound.

### 303 V2

A second voice for the 303, beside the first. The knobs, pads, menus, filters, Oversampling and Shikaka Piranha are all the same; the sound isn't.

- **Swap a 303 you have:** **SYNTH MODE**, one click left of 303. Every knob, switch and note stays, so you can go back and forth. The 7-segment display shows **303.2**.
- **Start a new one:** **SHIFT + SYNTH**, then **303 V2**, just before the 303, then **LEAD**, **BASS** or **MISC** for the 11 presets, or **INIT**.

| | 303 | 303 V2 |
|---|---|---|
| **Accents**, Sweep on NORM | The same bump each time | They build when they come close together, and spill into the notes after. FAST, SLOW and Acc sweep OFF are the 303's |
| **Bass and squeal** | Full, flat bass | Thinner bass, and the squeal comes forward as you raise Resonance. Range on SHIK keeps the bass |
| **Square** | One shape at every pitch | Wide and sagging down low, narrower higher up |
| **Accent decay** | Half of Decay | About 70 ms wherever Decay is. Acc decay stretches or shortens it |
| **Cutoff turned down** | Gets quieter | Some of the level is made up |
| **A fresh sound** | Decay 400 ms, long slides | Lower cutoff, more Env mod, Decay 170 ms, 22 ms slides |
| **Mono gate** | Shortens a whole tied note | Shortens its last step only, so long notes hold |

It costs 0.15 to 0.6% of the Deluge more than the 303, the most with Shikaka Piranha on. On [Glass](#33-engine-panels) its panel has a pink V2 stamp and a melting smiley. The 303 is unchanged, and so is every song saved with it. Firmware before v1.81 plays a V2 as the 303, and saving there drops the V2.

### Accent and slide

- **Accent:** any note with velocity 100 or more is accented. It opens the filter further, with the **Acc decay** time (half the Decay knob's at the centre, 200 ms at the default, as on a 303), and hits harder. Set a note's velocity as normal on the Deluge, or hold a step and click the left/right knob to accent it (see [Accent](#accent)).
- **Slide:** hold a step and click the up/down knob (see the mono sequencer). Played live, notes slide when they overlap, as on Open303.

### Good to know

- The 303's own oscillator, filter and envelopes replace the Deluge's: the oscillator, envelope and unison settings do nothing in 303 mode, nor do the HPF settings. The LPF MODE menu and pad pick the 303's own filter instead of the Deluge's. **Saturation** (SHIFT + SATURATION pad) works as on any synth, and drives the 303 the way it drives a voice.
- [PALM](#49-palm) works on both 303s: SHIFT + the LPF MORPH pad, pressed twice.
- Patch cables (LFOs and envelopes) don't reach the 303's controls yet. Gold knobs, menus, parameter locks and automation do.
- Transpose, Fine tune and the arpeggiator all work. It's mono, so it plays one note at a time.
- Songs and presets save the 303 setting. Firmware without it loads the sound as a normal subtractive synth.
- In automation view the 303's controls sit on the pads they're saved on, so OSC1 FEEDBACK there is Accent and MOD2 FEEDBACK is Drive, unlike the shortcut pads. Shikaka Piranha's knobs are on OSC1 PULSE WIDTH (Tracking), OSC2 PULSE WIDTH (Filter FM), OSC2 WAVE INDEX (Acc decay) and NOISE (Soft atk).
- **CPU:** when the Deluge is overloaded it cuts other voices, never the 303, so the 303 still uses CPU the other voices compete for. It works out its filter every 4 samples, gliding in between, to keep its cost down, and [Oversampling](#oversampling) 1x takes more off. DRIVE adds about 0.7% of the Deluge, Shikaka Piranha about 1%.

<details>
<summary>Changelog</summary>

- **v1.81:** 303 V2. PALM.
- **v1.61:** a held note follows a tuning change, at the slide's speed.
- **v1.53.1:** about 12% less CPU, the same sound.
- **v1.53:** Oversampling, 2x or 1x, instead of Open303's 4x: a 303 costs about two thirds of the CPU it did.
- **v1.51:** Shikaka Piranha. Filter FM took Accent's place on the CUSTOM 2 gold knob.
- **v1.32:** the 303 is a type in the synth browser.
- **v1.22.1:** Drive became an overdrive after the filter, on all three filters. Decay changes a pattern evenly across the whole knob (songs saved before keep their knob position, which now gives a different time). Accent decay is half the Decay knob's time. 303s saved before v1.22 start on DIRT.
- **v1.22:** the DIRT filter; LPF MODE picks the 303's filter.
- **v1.17:** the filter is worked out every 4 samples, for less CPU.
- **v1.16.3:** *fixed:* with a 303 sounding, a busy song that ran out of CPU could scramble memory and freeze.
- **v1.11:** Drive and Amp decay; Cycles-style gold knobs.
- **v1.7:** the 303 synth.

</details>

[Back to top](#readme-top)

## 10. Delay feedback and tone

On the stock Deluge, the delay's Amount sets both how loud the echoes are and how much of each echo is fed back, so turning it up always brings more repeats too. Here they're two controls, plus a filter in the delay loop to change its voicing.

### Using it

- **Amount:** the lower gold knob with the knobs on delay, or the delay amount pad. It sets only how loud the echoes are.
- **Feedback:** hold **SHIFT** and turn the Amount knob. **0** gives a single echo, **25** repeats forever, and above 25 the repeats build up and saturate. While SHIFT is held, the knob's LEDs show the feedback. On the 7-segment display the value has an F in front (**F13**).
- **Tone:** hold **SHIFT** and turn the Rate knob. Turn left for a lowpass that sweeps down from 20 kHz to 150 Hz, right for a highpass that sweeps up from 20 Hz to 5 kHz. The middle is flat, and the knob catches there. The filter sits in the loop, so every repeat goes through it again: each echo comes back darker (or thinner) than the last, like a tape echo. On the 7-segment display it shows **L12** (lowpass), **H12** (highpass) or **FLAT**.
- **On the pads:** press the delay **AMOUNT** shortcut pad twice to get Feedback, and the delay **RATE** pad twice to get Tone. The pad blinks yellow while you're on the hidden setting, the same way the envelope pads reach envelopes 3 and 4. Press once more to go back.
- Feedback (**FDBK**) and Tone (**TONE**) are also in the delay menu, just after Amount, and in automation view, so they can be drawn step by step or automated.
- They work everywhere the delay does: synths, kit rows, whole kits, audio clips and the song's master FX.

### Good to know

- New sounds start with feedback at 13 (half), so turning Amount up still gives a short tail of repeats.
- Songs and presets saved without a feedback setting (from the stock firmware, for example) keep the stock delay: feedback follows the amount exactly, automation and modulation on the amount included, so they sound the same. Once you set the feedback, the two are separate. Until then the feedback menu shows the amount.
- The tone starts flat, so it changes nothing until you turn it. When flat, the filter is switched off entirely.
- **Runaway feedback is held, not clipped:** a limiter in the loop catches repeats that build up past 12 dB under full scale, at once, and lets go over about a quarter of a second. Above 25 the delay still grows and saturates, but it sits there instead of slamming into the Deluge's hard digital clip.
- Feedback and tone save with the song and the preset. Other firmware ignores them: it uses the amount for both level and feedback, and no filter.

<details>
<summary>Changelog</summary>

- **v1.56:** a limiter in the loop holds runaway feedback 12 dB under full scale instead of hard clipping.
- **v1.38:** older songs' delays work as they did: feedback follows the amount, automation included, until you set the feedback.
- **v1.10:** Tone, and Feedback and Tone on the delay pads' second press.
- **v1.9:** Feedback on its own control.

</details>

[Back to top](#readme-top)

## 11. Affect all

A performance snapshot: push the sound around, then drop back to where you started, in time. In a clip it covers that track. In song view it covers the whole song, and every knob moves all the tracks at once.

**SHIFT + AFFECT ENTIRE** takes the snapshot and **AFFECT ENTIRE** flashes. **SHIFT + AFFECT ENTIRE** again puts everything back.

### In a synth, MIDI, CV or audio clip

1. In the clip, press **SHIFT + AFFECT ENTIRE**. **AFFECT ENTIRE** flashes (**SNAP**).
2. Wreck it. Gold knobs, settings on the shortcut pads, [Glass](#27-bribeluge-glass), learned MIDI knobs: everything you change on that clip is remembered.
3. Press **SHIFT + AFFECT ENTIRE** again. **AFFECT ENTIRE** flashes twice as fast (**BACK**) and it all goes back in time (see [Going back](#going-back)). When stopped, it goes back straight away (**DONE**).

### In a kit clip

1. In the kit's clip, press **SHIFT + AFFECT ENTIRE**. **AFFECT ENTIRE** flashes (**ALL**). You start in **All voices**.
2. **All voices:** turn any gold knob, or press **SHIFT** + a shortcut pad and turn **SELECT**, and every sound row moves by the same amount, each from where it was. Turn Sweep and every drum's sweep goes up; turn CUSTOM 1 and the whole kit retunes, staying in tune with itself.
3. **Kit FX:** press **AFFECT ENTIRE** on its own to swap to the kit's FX (**FX**), as AFFECT ENTIRE normally does, and again to go back to **All voices**. Swap as often as you like: the snapshot holds both.
4. Press **SHIFT + AFFECT ENTIRE** again (**BACK**), and every drum and the kit's FX go back.

### The whole song

1. In song view or the arranger, press **SHIFT + AFFECT ENTIRE**. **AFFECT ENTIRE** flashes (**SONG**).
2. Turn a gold knob and that control moves on **every track at once**, by the same amount, each from where it was. The display shows how far you've turned (**12**, **-5**).
   - A synth moves its own setting for that knob: its own filter for the filter knobs, its own delay for the delay knobs, and so on.
   - A kit and an audio track move their own FX.
   - A MIDI track moves whatever CC sits on that same knob in its clip.
   - A CV track moves with [CV2 lock](#17-cv2-lock) on.
   - The song's own master FX stay where they are.
3. Go into any clip and change things there too. Those changes are part of the same snapshot.
4. Press **SHIFT + AFFECT ENTIRE** again, in song view or in any clip, and the whole song goes back.

Each track moves on the clip it is playing, or last played. Song view's **AFFECT ENTIRE** is turned on for the snapshot if it was off, as its knobs do nothing without it, and put back after.

### Going back

Everything goes back where a launch would land, before that moment's first notes:

- **A clip's snapshot:** where launching that clip would start it.
- **A song's snapshot:** at the end of the longest playing clip.
- **In the arranger, or with no clip playing:** on the next bar.
- **Stopped:** straight away (**DONE**).

### Good to know

- **One snapshot at a time.** **SHIFT + AFFECT ENTIRE** in song view while a clip's snapshot is on widens it to the whole song: nothing goes back yet, and it all goes back together. Taking a snapshot in another clip puts the first one back straight away.
- It costs nothing until you use it. Nothing is copied when the snapshot is taken: a setting is remembered the first time something changes it.
- Nothing you do with the gold knobs in a snapshot is recorded as automation, so it always goes back exactly. Holding notes and turning a knob still parameter locks, as normal, and those locks stay.
- A track or drum pushed to the end of a setting keeps its place against the others when you turn back.
- **In a kit,** every sound row moves: drum synths, samples and synths. A drum engine's own controls (a decay, a sweep) move on the other drum synth rows only, each on its own engine's control for that knob or pad; settings every sound has, like the filters and envelopes, move on every row. MIDI and gate rows are left alone. Patch cable amounts stay on the one row. A kit with no sound rows gets a snapshot of its FX.
- **MIDI and CV tracks** go back by sending the old values again, for the controls you touched only.
- Choices (waves, modes, filter type) and transpose are not part of the snapshot.
- **With [scenes](#42-scenes):** a snapshot comes first. While it's on, the knobs are the snapshot's and nothing is locked into a scene. What it moves is heard on top of the scenes, and comes back off them.
- **AFFECT ENTIRE on a kit, with no snapshot:** the attack and release knobs, which the kit's FX have nothing on, move every sound row's own control on that knob: decay and drive on drum engines, attack and release on sample rows.
- In song view, the knobs with no song setting behind them (attack and release) do nothing, as before.
- Saving while a snapshot is on saves the song as it was before it. The snapshot itself is held in memory only, and loading another song drops it.
- Deleting a track or clip while a snapshot is on is fine: the rest still goes back.

<details>
<summary>Changelog</summary>

- **v1.61:** a snapshot is heard on top of [scenes](#42-scenes). With AFFECT ENTIRE on in a kit, the attack and release knobs move every sound row (they did nothing).
- **v1.60:** every clip type, and the whole song from song view. Goes back at the launch point (a kit's used to go back on the next bar). Saving during a snapshot saves the values from before it.
- **v1.32:** works on any kit, samples and synth rows included.
- **v1.15:** affect all, on LXR, Cycles and GIN kits.

</details>

[Back to top](#readme-top)

## 12. Pad Guides

Visual guides to what each pad and gold knob does. **Pad Guides** (**GUID**) is in **Community Features** and starts on.

### Persistent overlay

Bribeluge's own overlay for its kits and synths: the pads where a drum engine or a Bribesynth keeps its settings.

- In a clip on a drum synth (a synth, or the kit's selected row), hold **SHIFT**. The MOD1 and MOD2 pads that hold a setting pulse soft pink, on the slow two-beat breath a synth track's section pad has in song view: in time with the song while it plays, at its tempo when stopped.
- It shows whatever **Community Features > Shortcut Overlay** is set to:
  - **Overlay up** (SHIFT in a sound menu, or SHIFT in the clip with **On - Menu + Clip**): the pads pulse at full brightness over the overlay's dimmed colours. The pulse is how to tell them from the stock shortcuts, some of which are purple too.
  - **Overlay off, or not shown in the clip:** the pads fade in and out of whatever is on them, so notes still show.
- Press one and the pads stay lit while you edit that setting, with SHIFT still held or let go. Empty pads in those columns grey out with the rest of the grid.
- Let go of SHIFT on the clip and the pads go straight back. Select another row with SHIFT held and the pulse follows it.
- On every Bribe synth ([BRINGS](#21-bribering-mode), [BROPHET](#24-brophet), [BRUNO106](#26-bruno106), [BROOG](#34-broog), [BRASH101](#44-brash101), the [303](#9-303-synth), [BRIBERSAW](#41-bribersaw) and [CHIP](#43-chip)) the pulse is one **purple**, on its pads in the OSC1, OSC2, FM MOD 1 and FM MOD 2 columns: the [Bribesynth pads](#47-bribesynth-pads) layout.
- On a synth with a [BRIBERSAW](#41-bribersaw) oscillator it lights the oscillator's DETUNE, SHAPE and SHIFT pads and its SUB, SUB SHAPE, DENSITY and WIDTH pads.
- On a synth with a [CHIP](#43-chip) oscillator it lights the oscillator's whole column, its MACRO, SPEED, MODEL and VOL STEPS pads, and the LPF pads (where the CHIP filter is).
- No pulse with **AFFECT ENTIRE** on in a kit, where SHIFT + pad edits the kit's FX.

### Gold knob pads

- Hold any gold knob button. Its two settings' names show as on the stock Deluge, and their shortcut pads flash: **red** for the top knob, **yellow** for the bottom.
- Works on every sound (synths, FM, the 303, drum synth rows, sample rows) and on kit, audio clip and song FX.
- A setting with no pad (a learned MIDI CC, most patch cables) just shows its name. The flashing stops when you let go.

### Knob buttons

The same thing the other way round.

- Press a shortcut pad (SHIFT or an audition pad + the pad). If that setting is on a gold knob, the knob's button LED blinks four times. **LPF FREQ** or **LPF RES** blinks **CUTOFF / RES**.
- It reads the sound's own knobs, so knobs you've learned count, and so do the 303's and the drum and synth engines' layouts.
- Kit FX (AFFECT ENTIRE) and audio clips use their own knob layout. The delay feedback and delay tone pads blink **DELAY**, since SHIFT + the delay knobs edit them.
- One LED covers both knobs, so it shows the pair, not top or bottom.

### Pad names

On a 7-segment Deluge.

- Hold **SHIFT** (or an audition pad) and hold a shortcut pad. The display scrolls the full name of the setting it opens, the one the OLED shows as its title, instead of the four-letter name. On the drum synth pads that's the engine's own name for it, like Amp decay, Color or Shape.
- Let go of the pad and the display shows the value. Turning SELECT while you hold shows the value straight away.
- Press a pad twice for its second layer and that layer's name scrolls.
- Works on every shortcut pad, on every sound, and on kit, audio clip and song FX. It doesn't depend on the Pad Guides setting.

### Drum synth knobs

Drum synth rows' gold knobs follow the shared pad layout (see [Gold knobs](#gold-knobs)). With Pad Guides off they keep an older layout that doesn't follow the pads.

<details>
<summary>Changelog</summary>

- **v1.78:** one purple on every Bribe synth (the 303's Shikaka Piranha pads and BRIBERSAW's stack were Bribery pink).
- **v1.51:** the 303 pulses too, its Shikaka Piranha pads in Bribery pink.
- **v1.39.2:** the SHIFT glow became the persistent overlay: the pads pulse on the two-beat breath and show with the Shortcut Overlay on or off (it used to hide them). *Fixed:* a freeze with the overlay on Menu + Clip.
- **v1.29:** knob buttons: a shortcut pad blinks its gold knob's button.
- **v1.28:** purple pads on BRINGS and BROPHET (BRUNO106 from v1.31).
- **v1.20:** pad names on the 7-segment display.
- **v1.16.2:** the glow stays on with SHIFT held in a menu.
- **v1.16:** Pad Guides: the SHIFT glow and gold knob pads; drum knobs follow the pads.

</details>

[Back to top](#readme-top)

## 13. Synth browser

**SHIFT + SYNTH** opens the synth browser, the way SHIFT + KIT picks a kit type: choose a type, then a category, then play through its presets with your pattern running.

| Type | Screen | Folder | What it holds |
|---|---|---|---|
| **Subtractive** | **SUBT** | `SYNTHS/SUBT` | Subtractive synths |
| **FM** | **FM** | `SYNTHS/FM` | FM synths |
| **Wavetable** | **WAVE** | `SYNTHS/WAVE` | Wavetable synths: 99 presets on the free BVKER wavetables |
| **Ring mod** | **RING** | `SYNTHS/RING` | Ring mod synths |
| **Brings** | **BRINGS** | `SYNTHS/BRINGS` | [BRIBERING MODE](#21-bribering-mode) sounds: 37 presets |
| **DX7** | **DX7** | `SYNTHS/DX7` | DX7 voices: 288 presets (the DX7 engine is always on) |
| **Brophet** | **BROPHET** | `SYNTHS/BROPHET` | [BROPHET](#24-brophet) sounds: Pro-53's 512 programs and 24 more |
| **Bruno106** | **BRUNO106** | `SYNTHS/BRUNO106` | [BRUNO106](#26-bruno106) sounds: 212 presets |
| **303 V2** | **303 V2** | `SYNTHS/303 V2` | [303 V2](#303-v2) sounds: 11 presets |
| **303** | **303** | `SYNTHS/303` | [303 synth](#9-303-synth) sounds you save; with none yet, a blank 303 |
| **Broog** | **BROOG** | `SYNTHS/BROOG` | [BROOG](#34-broog) sounds: 22 presets |
| **Bribersaw** | **BRIBERSAW** | `SYNTHS/BRIBERSAW` | [BRIBERSAW](#41-bribersaw) sounds: 32 presets |
| **Chip** | **CHIP** | `SYNTHS/CHIP` | [CHIP](#43-chip) sounds: 32 presets |
| **Brash101** | **BRASH101** | `SYNTHS/BRASH101` | [BRASH101](#44-brash101) sounds: 24 presets |
| **Init** | **INIT** | | The stock blank synth |

Every type's folder holds four categories, in this order: **LEAD**, **BASS**, **PAD** and **MISC**. DX7 has six: **LEAD**, **BASS**, **PAD**, **KEYS**, **BELL** and **MISC**. BRIBERSAW has six too: **LEAD**, **PAD**, **STAB**, **PLUK**, **BASS** and **MISC**. CHIP has five: **LEAD**, **BASS**, **ARP**, **DRUM** and **MISC**. BROPHET's follow Pro-53 instead: **BNK1** to **BNK8**, then **BRIB**.

### Using it

1. Press **SHIFT + SYNTH**. The **Instrument** (**INST**) list opens on the type the track plays. On a track with no synth yet (MIDI, CV or an empty kit), it opens on your default synth type (see [Instrument Picker](#14-instrument-picker)), or SUBT.
2. **SHIFT + SYNTH** again, or turn **SELECT**, to move on. **SELECT** or **SYNTH** opens it.
3. The **Category** (**CATE**) list starts with **INIT**, then shows the categories that hold presets. **SELECT** or **SYNTH** opens one, or on **INIT** keeps the type's init synth (see below).
4. Turn **SELECT** to play through the presets, each loading as you land on it, and press **SELECT** to keep one. **BACK** returns to the categories; **BACK** again returns to the types, and **BACK** from the types puts the track back exactly as it was.

**The audition pads play the whole way.** On each type the pads play that type's init synth, through its categories and into its folder, until you land on a preset:

- **A track with no synth** starts with the init of the type the list opens on, so there's always something to play.
- **A synth track** plays its own patch on its own type, and through that type's categories and folder (opening on your preset if it lives there). Move to another type and you hear that type's init; move back and your patch comes back.
- **Your own init:** save a synth as `SYNTHS/INIT/<TYPE>.XML` (like `SYNTHS/INIT/WAVE.XML` or `SYNTHS/INIT/BRUNO106.XML`, and `INIT.XML` for INIT) and the picker plays that instead of the built in one.
- **DX7's init** is a simple two-operator FM voice rather than the DX7's own bare sine.


Also:

- It works on synth, MIDI and CV tracks, and on a kit track with no notes or sounds yet.
- A type's folders are made the first time you pick it, ready to save into. A type with no presets yet keeps its init synth, named after the type (**303_1**, then **303_2** and on if that's taken), which saves into its folder.
- Presets kept loose in a type's folder, outside the categories, open as one flat list when none of its categories hold presets.
- On the 7-segment display, a type, category or option longer than four letters (like **BRINGS**) blinks twice, then scrolls back and forth so you can read it. This works in every context menu.

### Keeping the init (INIT)

The sound you hear while a type is highlighted is the engine as it starts up, and it isn't a preset file, so it can't turn up in the folders. **INIT**, first in each type's category list, is how you keep it: highlight it to hear it (on a synth track's own type, the track's own patch plays until you do), and press **SELECT** or **SYNTH** to keep it. It's named after the type and numbered from 1 (**BRUNO106_1**, then **BRUNO106_2** if that name is already on the card or in the song), and saves into the type's folder. The cursor still opens on a category, so **SELECT**, **SELECT** goes straight to the presets as before. BRIBERSAW's and CHIP's init have the same gold knobs as their presets (DETUNE and SHIFT, or WAVE and SYNC, on **CUSTOM 3**, glide and SHAPE on **CUSTOM 2**), not the blank synth's decimation and bitcrush.

### The presets

- **WAVE:** 99 presets, one for each wavetable in the free [BVKER Custom Wavetables](https://bvker.com/free-serum-wavetables/) pack, which you download yourself (see [Download](#download)). Each starts where its wavetable has some body and moves through the part that changes, with an envelope, an LFO or velocity. They're named by recipe, wavetable family and number: basses are **Punch**, **Reese** or **Wobble**, leads **Mono**, **Poly** or **Sweep**, pads **Wide**, **Bloom**, **Air** or **Drift**, and MISC holds **Pluck**, **Bell** and **Keys**. Tables that are close to a sine get the wavefolder and a second oscillator. On every WAVE preset **CUSTOM 2** moves the wavetable position and **CUSTOM 3** sets how far LFO 1 sweeps it.
- **DX7:** 288 voices, sorted by name into LEAD, BASS, PAD, KEYS (pianos, organs, clavs), BELL (bells, mallets, chimes) and MISC, 48 in each. Yamaha's original ROM cartridges come first, then the rest of the collection with duplicates taken out. [`presets/SYNTHS/DX7/SOURCES.txt`](presets/SYNTHS/DX7/SOURCES.txt) lists the cartridge and slot each came from. The DX7 menu's cartridge browser loads `.syx` files as on the community firmware.
- **BRINGS:** 37 BRIBERING MODE presets across all five models: basses, plucked and struck leads, bowed and chordal pads, bells and drones.
- **BROPHET:** all 512 of Pro-53's programs, and 24 Bribes presets (see [BROPHET](#24-brophet)).
- **BRUNO106:** 212 presets: 13 made for this build, and 199 converted from the preset data that ships with KR-106 (see [BRUNO106](#26-bruno106)).
- **BROOG:** 22 presets made for this build in the style of the classic patch charts: basses, leads (glide, whistle, sync, wah, a feedback scream), three poly pads and some noises (see [BROOG](#34-broog)).
- **BRIBERSAW:** 32 presets made for this build: trance leads, supersaw pads, rave stabs, plucks, basses and a few noises (see [BRIBERSAW](#41-bribersaw)).
- **Your own presets:** [`tools/sort_synth_presets.py`](tools/sort_synth_presets.py) copies every synth preset in `SYNTHS` (and its other folders, like `DLFM`) into the right type and category, by name first (bass, pad, lead, pluck, bell), then by how it sounds (low transpose, slow attack, long release, mono, arpeggiator). The originals stay where they are, and a preset that lands in the wrong category can be moved by hand.

```bash
python3 tools/sort_synth_presets.py /Volumes/DELUGE --dry-run
python3 tools/sort_synth_presets.py /Volumes/DELUGE
```

<details>
<summary>Changelog</summary>

- **v1.81:** 303 V2, just before the 303. *Fixed:* on a MIDI, CV or empty kit track the list opened one type past your default synth type.
- **v1.70:** **INIT** first in every type's category list keeps the type's init synth, named **BRUNO106_1** and on. Kept inits are numbered from 1 (**303_1**, was **303**). BRIBERSAW's and CHIP's init have their presets' gold knobs.
- **v1.53:** *fixed:* a type with no presets yet (like the 303 before you've saved one) kept its init synth as SYNT and a number, not the type name the browser had shown.
- **v1.36:** WAVE presets' CUSTOM 3 is LFO 1's sweep of the position (it was Feedback).
- **v1.33:** the audition pads play each type's init the whole way, your own inits in `SYNTHS/INIT`, BACK from the types puts the track back. DX7 became a type with six categories and 288 presets. The 99 WAVE presets were rebuilt with new names.
- **v1.32:** the 303 as a type, categories LEAD first, the browser picks up where you left a category, 199 more BRUNO106 presets.
- **v1.31 / v1.28:** BRUNO106 and BROPHET types.
- **v1.27:** the BRIB type became BRINGS (folder `SYNTHS/BRINGS`); long names blink, then scroll on the 7-segment display.
- **v1.26:** the full browser: type, category, then presets as you turn. 99 wavetable and 37 BRIBERING MODE presets, and the sorting tool.

</details>

[Back to top](#readme-top)

## 14. Instrument Picker

Pick the instrument every new kit track and every new synth track starts as. Press **SHIFT + SELECT** to open Settings, then go to **DEFAULTS > UI > CLIP TYPE**:

| Setting | Screen | Options |
|---|---|---|
| **Kit Instrument** | **KIT** | **OFF** (stock), **LXR**, **Cycles**, **GIN** |
| **Synth Instrument** | **SYNT** | **OFF** (stock), **SUBT**, **FM**, **WAVE**, **RING**, **BRINGS**, **DX7**, **BROPHET**, **BRUNO106**, **303 V2**, **303**, **BROOG**, **BRIBERSAW**, **CHIP**, **BRASH101** |

With one set, a new track of that type starts on the instrument's top preset that isn't already on another track: the first in `KITS/LXR`, `KITS/CYCLES` or the synth type's folder, LEAD first (see [Synth browser](#13-synth-browser)). If there's none, you get a blank one: the kit as SHIFT + KIT makes it, or a blank synth of that kind. A GIN track starts on GIN's first built in kit.

- **Counts as a new track:** a new clip in song view, a new arranger track, the **KIT** or **SYNTH** button on a clip that has never been that type (one that has goes back to what it had), and the synth a new song starts with.
- **Then:** turning SELECT on a synth steps through its folder as usual, and on an LXR, Cycles, GIN or TRIBE kit through that kit's presets (see [Kit presets](#kit-presets)). SHIFT + KIT and SHIFT + SYNTH open the full pickers.
- Both settings start on **OFF**, so new tracks are stock until you change them.

<details>
<summary>Changelog</summary>

- **v1.81:** 303 V2, just before the 303.
- **v1.19:** Kit Instrument and Synth Instrument; new tracks start on the top free preset.
- **v1.16:** the first synth instrument picker.

</details>

[Back to top](#readme-top)

## 15. Gate out

**Gate out** (**GATE OUT**) sends a kit's bottom four rows out of the Deluge's four gate outputs as they play: row 1 to gate 1, row 2 to gate 2, row 3 to gate 3, row 4 to gate 4. On the LXR and Cycles preset kits that's kick, snare, hat 1 and hat 2, so a modular or another drum machine can follow the kit.

| Setting | Where | What it does |
|---|---|---|
| **Gate** (**GATE**) | First in a kit row's menu: hold the row's audition pad, press SELECT, press SELECT on GATE | That row's gate: **OFF** or gate **1** to **4**, showing the gate it fires. On any sound row. Picking a gate on a kit that isn't on the gates puts that row alone on them; turning the last row off takes the kit off. Saved with the song |
| **Gate out** (**GATE OUT**) | First in the kit's menu (AFFECT ENTIRE on) | On or off for the whole kit. Turning it on with no rows on a gate starts from rows 1 to 4 on gates 1 to 4. Off on new kits, saved with the song |

- **One kit at a time.** Turning Gate out on for one kit turns it off for every other kit in the song. Two rows can share a gate.
- **Gate length.** A sound with a tail (a held note, a decay that holds) holds its gate for as long as the note plays. A one-shot hit sends a 12 ms trigger. A new hit drops the gate first, so every hit retriggers, and every gate stays high at least 12 ms so a module always sees it.
- Any sound row in rows 1 to 4 fires a gate, samples included, and the arpeggiator's notes too. MIDI and gate rows don't.
- **MIDI too.** Right after **GATE** in a row's menu, **MIDI** sets a channel and note the row sends as it plays, alongside its sound and its gate. On a one-shot row the MIDI note is held 12 ms, like the gate.
- **The kit's gates are its own.** CV clips and a kit's GATE rows can't use a gate a Gate out row is on. A new CV clip skips CV channels whose gate is taken, and shows **no unused channels** if gates 1 and 2 both are. Move a row off gate 1 or 2 to free it.

<details>
<summary>Changelog</summary>

- **v1.23:** MIDI out moved up to second in a row's menu. One-shot rows hold their MIDI note 12 ms.
- **v1.22.2:** GATE first in a row's menu, CV clips keep off the kit's gates.
- **v1.22:** Gate out.

</details>

[Back to top](#readme-top)

## 16. MIDI kits

An **MKIT** is a kit whose sixteen rows are MIDI rows. Kit pattern mode, Autofill, Affect Entire and everything else a kit does then play your other gear: a drum machine, a sampler, a rack of synths.

### Making one

1. In clip view on an empty clip, press **SHIFT + MIDI**.
2. The display shows **MIDI**. Turn **SELECT** (or press SHIFT + MIDI again) to **MKIT** and press **SELECT**. Picking **MIDI** makes an ordinary MIDI track, as the MIDI button always has.
3. Pick a layout and press **SELECT**:

| Layout | Display | Rows |
|---|---|---|
| **1 channel, GM drums** | **1CH** | All on channel 10, on General MIDI drum notes. Rows 1 to 6 are kick 36, snare 38, hat 1 42, hat 2 46, perc 1 39 and perc 2 63, the same order kit patterns, Autofill and the Stolperbeats MIDI export use. Rows 7 to 16 are rim 37, low tom 45, mid tom 47, high tom 50, crash 49, ride 51, pedal hat 44, cowbell 56, tambourine 54 and claves 75 |
| **16 channels** | **16CH** | Row 1 on channel 1, row 2 on channel 2 and so on, all on note 60 (C3). One voice per channel, as Elektron boxes and multitimbral synths expect |
| **Blank** | **BLNK** | Every row on channel 1, note 60, ready to set up yourself |

An MKIT can only be made on an empty clip (the display shows **CANT** otherwise), as notes can't move between a kit and a melodic track. It lights the KIT button, not MIDI, as it's a kit.

### Setting a row's channel and note

- **Hold the row's audition pad and press SELECT:** **CHAN** and **NOTE** are first in the menu. Turn SELECT to change them.
- **Or hold the row's audition pad and turn a gold knob,** as on any MIDI row: one knob changes the channel, the other the note.
- **Or press SELECT with the row selected** for the MIDI row's own menu, which has CHAN and NOTE first too.

### Good to know

- An MKIT is an ordinary kit once it's made: it saves with the song, saves as a kit preset, and takes sample or drum synth rows if you add them.
- Autofill's pitched hits (Climb) shift a MIDI row's note, the same way they pitch a sound row.
- Kit pattern mode covers the bottom six rows, and Autofill the bottom three, as on any kit.

[Back to top](#readme-top)

## 17. CV2 lock

A CV track on both outputs (**CV channel BOTH**) sends pitch on CV 1 and, by default, aftertouch on CV 2. **CV 2 Source** (**CV2**) has one more choice, **LOCK**, where CV 2 follows the gold knobs in semitones:

- Each step of the knob is one semitone, so **12** is one octave (1 V) and **24** two. With the knob at zero CV 2 sits at 0 V.
- **Hold a step and turn a gold knob** to lock CV 2 for that step: an octave jump, a fifth, anything. Steps without a lock play the knob's own value.
- CV 2 is set before the step's gate fires, so a module that reads its pitch on the gate gets the locked value.
- The mono sequencer's **CUSTOM** voltages work alongside it: holding a row's audition pad and turning the lower gold knob sets that row's CV 1 voltage.

To set it up: open the CV clip's menu, set the channel to **BOTH**, then set **CV 2 Source** to **LOCK**.

[Back to top](#readme-top)

## 18. Elektron P-locks

On the Deluge, holding a step and turning a knob records the new value from that step up to the next note. Notes you add later in that stretch pick it up, a lone note on a row changes the whole row, and deleting the note leaves its value behind. Turn on **Elektron P-locks** and a lock belongs to its step, as on an Elektron:

- A lock runs from its note up to the next note (on the row in a kit, across the clip otherwise), even when it's the only note on the row.
- A new note placed inside a lock plays the unlocked value, and the lock before it stops at the new note.
- Deleting a locked note deletes its lock: the note before it carries on to the next note with its own value.
- Letting go of a held step with the transport stopped puts the unlocked value back on the knobs and the sound.

To turn it on: **SHIFT + press SELECT** to open Settings, go to **Community Features** (**FEAT**) and turn **Elektron P-locks** (**ELEK**) on. It's off by default.

### Good to know

- Locks are the Deluge's own automation, so songs open on any firmware. Each lock ends one tick before the next note, which keeps the unlocked value in the song; you won't hear the tick.
- The new rules apply to notes you place and delete on the grid. Loading kit patterns, pasting and recording notes live leave locks as the Deluge always has.
- Drawn automation (automation view) is left alone when you add notes. Deleting a note does move a drawn value that starts exactly on that note, as it can't be told apart from a lock. Patch cable amounts aren't covered.

[Back to top](#readme-top)

## 19. Track types in song view

In song view (rows layout), the section pads in the right-hand column keep their section colours and move by what kind of track each row's clip is on:

| Track | Section pad |
|---|---|
| Kit | Flashes bright on every beat |
| Synth | Breathes slowly, over two beats |
| MIDI | Pings bright on the beat and fades, like a sawtooth |
| CV and audio | Solid |

It follows the playhead while playing, and the song's tempo when stopped. It pauses while the VU meter is showing, during MIDI learn, and while a menu is open over song view. Grid view isn't changed. It costs almost nothing: the pads are refreshed about 30 times a second, only when something has changed, and never while the pads' connection is busy.

[Back to top](#readme-top)

## 20. MIDI loop tracks

Use the Deluge as a MIDI looper: play a synth or drum machine on its own keys or pads, the Deluge records it, and the loop plays back to it. The synth's local control stays on, so its panel keeps working as normal.

On the stock Deluge a MIDI track sends everything it receives straight back out on its channel. With local control on, the synth hears your playing twice while you record: once from its own keys, once from the Deluge. LOOP tracks don't send your playing back.

### Setting up

- **Cables:** the synth's MIDI out to the Deluge's MIDI in, the Deluge's MIDI out to the synth's MIDI in. A MIDI merger lets two or more synths share the Deluge's input, each on its own channel.
- **On each synth:** have its MIDI out send only what you play, not pass through what comes in. Set its knobs to send **CC**, not NRPN: the Deluge records CCs, and NRPN knob moves come back as nonsense. On a Prophet '08, that's **Param Xmit** on **CC** and **Param Rcv** on **CC** or **All**.
- **On the Deluge:** turn on [Endless Record](#5-endless-record) (**FEAT > ENDL**), so a loop closes at the next bar.

### Recording a loop

1. In clip view on a new clip, press **SHIFT + MIDI**, turn **SELECT** to **LOOP** and press **SELECT**. The display shows **LOOP**.
2. Launch the clip in song view and press **PLAY**.
3. Play a note on the synth. The track takes that note's channel, in and out, and the display shows **CH** and the channel (**CH2** for channel 2).
4. Hit **RECORD**, play, then hit **RECORD** again. RECORD blinks, the loop closes at the next bar and plays back to the synth.
5. For the next synth, make another LOOP track and play that synth. It takes that synth's channel, as the first one is taken.

### ECHO

Every MIDI track has **ECHO** in its menu, second after Actions:

| Setting | Display | What you play into the track |
|---|---|---|
| **On** | **ON** | Goes back out, as on the stock Deluge. The default for MIDI tracks |
| **Off** | **OFF** | Records, but never goes back out: notes, CCs, pitch bend and aftertouch. LOOP tracks start here |
| **Off while recording** | **REC** | Goes back out, except while recording |

Whatever the track plays back from its clip always goes out.

### Good to know

- A LOOP track only takes a channel nothing else is listening on: not another track's MIDI input, and not a MIDI Follow channel. Only a LOOP track you're looking at, or one that's launched, takes a channel. Learning its input by hand (LEARN + the clip's pad) still works and takes over.
- If another MIDI track already sends on that channel, the LOOP track shares the channel as a second track on it.
- With the arpeggiator on, a track sends its notes out whatever ECHO is set to, as they're the arpeggiator's notes, not yours.
- Clock isn't changed. If the Deluge starts following a synth's clock, turn off the synth's clock out, or the Deluge's receive clock for its MIDI port.
- ECHO and a LOOP track still waiting for its first note save with the song.

[Back to top](#readme-top)

## 21. BRIBERING MODE

A resonator synth engine. Each note strikes a resonator, and the resonator rings on in its own time, the way a bell, a bar or a string does: hit it again and it's struck again, ringing from wherever it was. Its DSP is built on Mutable Instruments Rings, one resonator per Deluge voice, so it plays polyphonically through the Deluge's own envelopes, filters, mod FX, delay, reverb and sidechain.

### Turning it on

1. On a synth track, press the **SYNTH MODE** shortcut pad (or find **Synth mode** in the sound menu). On a kit row, hold the row's audition pad and press SYNTH MODE.
2. Choose a model. They're listed after **303** (straight after Ringmod on a kit row):

| Display | OLED | Model | What it is |
|---|---|---|---|
| **BMOD** | Bribering modal | Modal | A bank of 24 tuned band passes, the partials of a struck object: from harmonic, string-like tones through bars and glass to bells and plates |
| **BSYM** | Bribering sympathetic | Sympathetic strings | A struck string, with more strings tuned around it that ring in sympathy |
| **BSTR** | Bribering string | Inharmonic string | One plucked string, with stiffness and dispersion that pull it out of tune, from clean to buzzy and metallic |
| **BFM** | Bribering FM | FM | A two-operator FM voice with its own strike envelope |
| **BCHD** | Bribering chord | Chord | Sympathetic strings tuned to a chord, which Structure picks |

A new BRIBERING sound starts at the note played (no transpose), with envelope 1 fully open while the note is held and a release long enough for it to ring out after you let go. Moving between the models keeps your knobs, as switching models on Rings does.

### Controls

| Control | Display | Pad (SHIFT + pad) | Gold knob | What it does |
|---|---|---|---|---|
| **Structure** | **STRU** | OSC1 row 4 | CUSTOM 3 | Modal: the partials' spacing, from harmonic to bell and plate. Sympathetic: the intervals the other strings are tuned to. String: dispersion, a curved bridge at the bottom, clean around a quarter, stiff and inharmonic towards the top. FM: the frequency ratio. Chord: which chord |
| **Brightness** | **BRIT** | OSC1 row 7 | CUSTOM 2 | How bright the strike is and how long the high partials last. FM: the modulation depth |
| **Damping** | **DAMP** | OSC1 row 6 | Attack / Release (bottom) | How long it rings: a short knock at the bottom, many seconds near the top. From about 121 it fades towards ringing forever, which it does at 127 |
| **Position** | **POSI** | OSC1 row 5 | Mod depth | Where the resonator is struck and heard from: near the end is bright and full, the middle is hollow and comb-like. FM: feedback |
| **Bow** | **BOW** | OSC1 row 8 | Mod rate | A continuous noise excitation, bowing or blowing the resonator for as long as the note sounds, on top of each strike. 0 is off: struck only |
| **Drive** | **DRIV** | OSC2 row 6 | Attack / Release (top) | A soft clip on the output. 0 is clean |
| **Pitch** | | OSC1 TRANSPOSE (row 2) | CUSTOM 1 (tune) | The Deluge's own transpose and tune |
| **Model** | **MODL** | OSC1 row 3 | | **MODA**, **SYMP**, **STRG**, **FM** or **CHRD** |
| **Poly** | **POLY** | OSC2 row 3 | | Sympathetic and chord only: **4** voices or **2** (see below) |

From v1.78 the pads are in the [Bribesynth pads](#47-bribesynth-pads) layout: the resonator on OSC1 (level and transpose at the bottom, as on any synth), Poly and Drive on OSC2. Hold **SHIFT** and they pulse purple.

They're all in the sound menu under **Drum synth**, and in the drum synth pad editor (BRIBERING has its own page: the model, poly, its knobs, then transpose, release and the filters). Every one except Model and Poly is a Deluge parameter, so it can be parameter locked (hold a step and turn), automated, MIDI learned and modulated from the mod matrix: an LFO on Position, an envelope on Brightness, velocity on Structure.

### Poly: strings per voice

Rings shares eight strings between its voices, and BRIBERING MODE does the same on the two string-bank models:

| Poly | Voices | Strings a voice | Sound |
|---|---|---|---|
| **4** (default) | 4 | 2 | Each note is a struck string and one sympathetic string. On Chord, each note plays a two-note chord: an octave down, a 2nd, minor or major 3rd, 4th, 5th, 6th, minor or major 7th, an octave up, or octaves either side |
| **2** | 2 | 4 | Fuller: three sympathetic strings a note. On Chord, each note plays a four-note chord: octaves, 5th, sus4, minor, m7, m9, m11, 6/9, M9, M7 or major |

Poly sets the sound's Max voices to match (4 or 2), so a note past the limit lets the oldest go. The other models play up to the Deluge's usual 8 voices.

### How it plays

- **Strike and ring:** every note on strikes the resonator, the way Rings' internal exciter does when it's strummed. The resonator then rings with its own decay (Damping), inside the Deluge's envelope.
- **Velocity** sets the level through the Deluge's usual velocity cable. Patch it to Brightness or Structure as well for a strike that changes with how hard you play.
- **Legato and portamento:** in Legato mode a new note retunes the ringing resonator without striking it again.
- **Bow** keeps a note sounding for as long as you hold it, so the Deluge's envelope shapes it like any synth: pads, drones, bowed metal.
- **A note ends** once its resonator has died away to silence, even with the key still held (unless Bow is up), so long chords of short notes don't keep using CPU.

### Good to know

- **CPU:** BRINGS is the dearest Bribe synth: a voice costs about 1.7 times a stock one. Modal and String are the lightest models and FM the heaviest; all three play up to 8 voices. Sympathetic and Chord are held to 4 or 2 voices by Poly, so they can't run away with the CPU. In a busy song, watch the LOAD menu if you hold big FM chords.
- On a kit row it plays at the row's note (C3), for tuned percussion, bells and plucks in a kit.
- The lowest a string goes is about 21.5 Hz, so on notes below about F1 the octave-down string of a chord stops at that.
- Rings' stereo outputs and its reverb model aren't used: the voice is mono into the Deluge's stereo, and the Deluge's own reverb is there instead.
- Songs and presets save the model, Poly and every knob. Firmware without BRIBERING MODE loads the sound as something else.

<details>
<summary>Changelog</summary>

- **v1.39.1:** *fixed:* choosing Bribering sympathetic froze OLED Deluges.
- **v1.28:** the pads follow the Deluge's own labels (OSC1 LEVEL the level, OSC1 TRANSPOSE the pitch, the resonator on FM MOD 1) and pulse purple.
- **v1.27:** the synth type and folder renamed BRINGS.
- **v1.26:** 37 presets in the synth browser.
- **v1.25:** BRIBERING MODE: five models, Bow and Poly.

</details>

[Back to top](#readme-top)

## 22. Feedback

**Feedback** (**FDBK**) feeds a synth voice's filter output back into the filter's input, like patching a mono synth's output back into its own mixer. A little thickens and warms the sound; more drives the filter, fattening and saturating the low end. Every voice has its own loop, so each note of a chord feeds back on itself only.

### Where it is

- **SHIFT + the shortcut pad directly below FOLD.**
- In the sound menu under **Distortion**, after **Wavefold**.
- In automation view, as a patch cable destination (an envelope, LFO or velocity on Feedback), and on a gold knob with LEARN.

### How it plays

- **0 is off**, and costs no CPU. The knob is gentle through its lower half and strongest at the top, where it adds about 4.5 dB of saturated low end.
- **Around the filter:** the loop goes around the low pass filter. With the LPF off it goes around the high pass filter, and with both off, around the voice itself. Resonance and Feedback together growl.
- **It can't run away from the knob alone:** the fed-back signal is soft clipped, and its DC and deepest sub (below about 55 Hz) are taken out. Patch cables can push it past the knob's range, into self-oscillation: a tone that rings for as long as the note is held.
- **Each note starts clean:** a voice's loop starts silent and stops with the note.
- It works on subtractive, wavetable, FM, ring mod and BRIBERING MODE synths, and on kit rows.
- Songs and presets save it (`voiceFeedback`). Anything saved before loads with Feedback off.

[Back to top](#readme-top)

## 23. Crush types

The Deluge's own Bitcrush and Decimation sound more like filters than crushers. Decimation draws a line from each sample it keeps to the next, which smooths the top end away instead of aliasing. Bitcrush jumps through eight steps, adds a DC offset and drops the volume near the top. **Crush type** sets how both of them sound: four types that hold each sample flat and sweep smoothly, one that breaks the sound another way (a dying BBD chip), and the original kept as Classic.

### Where it is

- **FX > DISTORTION > Crush type** (**CTYP**), after **Bitcrush** (**CRUSH**) and **Decimation**, on any synth, kit row or audio clip.
- For a whole kit, turn **Affect Entire** on first: the kit's own **FX > DISTORTION** menu has it too. For the song, press **SELECT** in song view, then **FX > DISTORTION**.
- Hold **Affect Entire** while turning it in a kit row's menu to set every row at once.

The type only changes the sound once **Bitcrush** or **Decimation** is turned up.

| Type | 7-seg | Bitcrush | Decimation |
|---|---|---|---|
| **Hard** | **HARD** | The default. Clean digital steps from 12 bits down to 1; at the end quiet parts drop out. | Sample and hold: bright, metallic aliasing. Around 5 kHz at the middle of the knob, down to 172 Hz. |
| **Vintage** | **VINT** | An old 12-bit sampler: 12 bits as soon as either control is on, down to 3, with a softly rounded input. | The clock starts around 26 kHz and goes down to about 580 Hz, with the steps a little softened. |
| **u-Law** | **ULAW** | Companded: every octave of level gets the same number of steps, so quiet tails stay grainy instead of dropping out. The top of the knob gets properly broken. | As Hard. |
| **Jitter** | **JITR** | A noisy threshold: crackles and sputters. | The clock wobbles by up to half a sample period each time: noisy and broken rather than tonal. |
| **Decay** | **DECY** | A dying BBD chip: grit that rides the level, pushed around by the sound's own 1 kHz band, then irregular sputters, stutter bursts and flickering sags in the level. More of all of it, more often, as you turn up. | A BBD clock instead of a sampler: 1x down to 32x (about 1.4 kHz), smoothed after, so it goes dark and woolly with only a little aliasing. |
| **Classic** | **CLAS** | The original. | The original. |

### Good to know

- The level stays put as you turn either control up, with no DC offset. Jitter gets a little louder at the top.
- Decay keeps silence silent: nothing is left once the sound has stopped.
- Decay's sputters run on their own random timing, not synced to the tempo.
- New sounds, kits, audio clips and songs start on **Hard**. Songs and presets saved without a crush type (from the stock firmware, for example) load as **Classic**, so they sound the same, even where Bitcrush or Decimation only comes up later from a knob or automation.
- Bitcrush and Decimation are parameters: gold knobs, automation, MIDI learn and parameter locks work on them as on the stock Deluge, and the type changes how they sound.
- Songs and presets save it (`crushType`). Other firmware ignores it and plays the original.
- It costs a few operations per sample, only while Bitcrush or Decimation is on.

<details>
<summary>Changelog</summary>

- **v1.39.3:** the **Data** type (from v1.37) was removed. Songs and presets saved with it load as **Hard**: Decimation sounds the same, and Bitcrush becomes Hard's bit depth.
- **v1.37:** the **Decay** type, and **Data**.
- **v1.27:** crush types: Hard, Vintage, u-Law, Jitter and Classic. Older songs load as Classic.

</details>

[Back to top](#readme-top)

## 24. BROPHET

A two-oscillator polyphonic synth engine: the voice of Pro-54, Cmajor's open source port of Native Instruments' Pro-53, which emulates the Sequential Prophet-5. Each Deluge voice is one of its voices, so it plays through the Deluge's own envelopes, LFOs, mod matrix, FX and unison, and its filter is in every LPF list.

### Turning it on

- **SHIFT + SYNTH**, then **BROPHET**, then a bank (**BNK1** to **BNK8**, or **BRIB**), then turn SELECT to play through the presets. See [Synth browser](#13-synth-browser).
- Or press the **SYNTH MODE** pad on any synth (or hold a kit row's audition pad and press it) and choose **BROPHET**, after the BRIBERING models. A new BROPHET sound gets the Brophet filter, envelope 2 on its cutoff, and an envelope that holds while the key is down.

### Controls

From v1.78 the pads are in the [Bribesynth pads](#47-bribesynth-pads) layout: osc A on OSC1, osc B on OSC2, the poly mod on FM MOD 1. Osc A wave, osc B wave and sync are parameters (automate, lock, patch). Hold **SHIFT** and they pulse purple.

| Control | Display | Pad (SHIFT + pad) | Gold knob | What it does |
|---|---|---|---|---|
| **Osc A wave** | **AWAV** | OSC1 row 3 | | **SAW**, **PULS** or **SAPU** (both) |
| **Osc A pulse width** | **APW** | OSC1 row 4 | CUSTOM 3 | |
| **Osc A level** | **ALVL** | OSC1 row 1 | | Osc A in the mixer |
| **Pitch** | | OSC1 row 2 | | The Deluge's own transpose: osc A, and osc B with it while it's on the keys |
| **Noise** | **NOIS** | OSC1 row 8 | | Noise in the mixer |
| **Osc B wave** | **BWAV** | OSC2 row 3 | | **SAW**, **TRIA**, **PULS**, or two or all three together: **SATR**, **SAPU**, **TRPU**, **ALL** |
| **Osc B frequency** | **BFRQ** | OSC2 row 2 | | In semitones against osc A, two octaves either way (64 is unison). Off the keys, four octaves either side of middle C |
| **Osc B pulse width** | **BPW** | OSC2 row 4 | | |
| **Osc B level** | **BLVL** | OSC2 row 1 | | Osc B in the mixer |
| **Sync** | **SYNC** | OSC2 row 8 | | Osc A restarts with every cycle of osc B |
| **Poly mod osc B** | **PMOB** | FM MOD 1 row 2 | | Osc B modulating osc A at audio rate: growls, clangs and bells |
| **Osc B fine** | **BFIN** | OSC2 row 5 | CUSTOM 2 | About half a semitone either way |
| **Osc B low** | **BLOW** | OSC2 row 6 | | Drops osc B about 91 semitones, into LFO range, for poly mod and sync |
| **Osc B keyboard** | **BKEY** | OSC2 row 7 | | **ON**: osc B follows the keys. **OFF**: it stays put, around middle C |
| **Poly mod env** | **PMEN** | FM MOD 1 row 1 | | Envelope 2 sweeping osc A: with Sync on, the classic sync sweep |
| **Analog** | **ANLG** | OSC1 row 6 | | Each note's random drift: osc A and B detune a little differently every note, and the poly mod depth with them. About a cent at the default, up to about a quarter tone at the top |
| **Poly mod dest** | **PMDS** | FM MOD 1 row 3 | | What poly mod moves: **FRQA** (osc A's pitch), **PWA** (its pulse width) or **BOTH** |

The Attack and Release gold knobs stay on envelope 1, and Mod rate and Mod depth are the Deluge's vibrato (LFO 1's rate, and LFO 1 to pitch), as on any synth. Every control except the waves and switches is a Deluge parameter, so it can be parameter locked, automated, MIDI learned and patched from the mod matrix. They're also in the sound menu under **Drum synth** and on BROPHET's page of the drum synth pad editor.

### The Brophet filter

**Brophet** (**BROPHET** on the 7-segment display) is an LPF type, after **Drive** in every LPF list: synths, kit rows, audio clips and the song. It's Pro-53's original filter: two state variable stages, 24 dB, with the output soft-clipped and fed back.

- **Resonance** self-oscillates near the top. As on the original, turning it up thins the bass and the level (about 10 dB down at half way) and lifts the cutoff a little.
- **LPF MORPH** is its drive: up to 30 dB into a soft clipper before the filter, which pushes the filter's own clipper too. A saw at full drive comes out about 4 dB louder than clean.
- On BROPHET, envelope 2 is both the filter envelope (through its cable to the cutoff) and the poly mod envelope, as on the original.

### The presets

- **BNK1** to **BNK8** hold all 512 of Pro-53's programs, 64 each. Each is named by its Pro-53 number: **411 Brass** is file 4, bank 1, program 1. **BNK4** to **BNK6** are the classic programs (Brass, Low Strings, Harpsichord, Sync II, Clangorous Bells and the rest); the other banks are Native Instruments' own sounds.
- **BRIB** holds 24 presets made for this build.
- The programs come from the preset bank Pro-54 ships. The oscillator, mixer and poly mod settings carry over exactly, since it's the same voice. The filter, envelopes, glide, LFO and delay were worked out again through the Deluge's own scales, so cutoffs land at the same frequency at middle C and envelopes take the same time.
- Some things can't carry over exactly:
  - **Mod wheel:** a Deluge cable can't start from nothing with the wheel down, so a program saved with the wheel up gets its LFO fixed at that depth, and the others leave the LFO off.
  - **Poly mod to the filter:** its envelope part is added to the filter envelope, but osc B can't sweep the filter at audio rate.
  - **Glide** is only set on unison programs: Pro-53 glides in unison only, so a poly program's glide was never heard.
  - **Delay** is the Deluge's own, at Pro-53's time (23 ms at the shortest), wet level as the amount and feedback as the feedback.
  - **Velocity** is off, as on a Prophet-5, unless the program turns it on.

### Good to know

- **CPU:** about 2% of the Deluge a voice (around 440 ns on LOAD's **VNS**), about the same as a stock synth voice, and less than one with the resonance up. Up to v1.79 it was several times that.
- On a kit row it plays at the row's note.
- Glass shows BROPHET as a panel of knobs, both ways (see [BROPHET panel](#brophet-panel)).
- Songs and presets save every setting. Firmware without BROPHET doesn't know it.

<details>
<summary>Changelog</summary>

- **v1.36:** 128 programs that played off C retuned.
- **v1.35:** Glass's BROPHET panel. *Fixed:* the 85 presets with vibrato (LFO to pitch) had almost none; they now have the original's depth.
- **v1.31:** Mod rate and Mod depth became the Deluge's vibrato, as on any synth.
- **v1.28:** BROPHET, the Brophet filter and all 512 Pro-53 programs.

</details>

[Back to top](#readme-top)

## 25. Pan spread

**Pan spread** spreads a poly synth's notes across the stereo field: every new note takes its own place, left or right, and keeps it until it ends. A chord fans out and an arpeggio moves across the speakers, as with the voice pan spread on a poly synth like the Prophet '08. It works on single voices, so it doesn't need unison (unison's own Spread still spreads each note's unison copies, and the two work together).

### Where it is

- **SHIFT + PAN pad, press again.** The pad blinks yellow and opens **PAN SPREAD**. Press **SELECT** to go on to **SPREAD MODE**.
- In the sound menu under **Voice**, after **Portamento**: **Pan spread** (**PAN SPREAD**, 0 to 50) and **Spread mode** (**SPREAD MODE**).
- Hold **AFFECT ENTIRE** to set every row of a kit.

### Spread modes

| Mode | Display | Where each new note goes |
|---|---|---|
| **Alternate** | **ALT** | Eight fixed places, taken in turn: the outer pair first, then the inner ones, always swapping sides. Two notes go wide, bigger chords fill in |
| **Key** | **KEY** | By pitch: low notes left, high notes right, middle C in the centre, the edges two and a half octaves out |
| **Random** | **RAND** | Anywhere, picked fresh for each note |
| **Ping pong** | **PING** | Left, right, left, right. The amount sets how far out: near the centre at low values, hard left and right at 50 |

### How it plays

- **0 is off**: the sound pans as normal, with no extra CPU.
- **PAN moves the whole spread**, left or right.
- **Turning Pan spread moves held notes too:** each note keeps its place and the amount scales how far out that is.
- **Poly sounds only:** Mono and Legato have one voice, so the setting is hidden there. The 303 is always mono.
- It works on subtractive, wavetable, FM, ring mod, BRINGS, BROPHET and BRUNO106 synths, and on kit rows.
- **CPU:** each voice pans itself instead of the whole sound being panned once, which costs a couple of multiplies per sample per voice.
- Songs and presets save it (`voiceSpread`). Anything saved before loads with it off.

[Back to top](#readme-top)

## 26. BRUNO106

A Juno-style polyphonic synth engine: the voice of Ultramaster KR-106, Karl LaRocca's open source emulation of the Roland Juno-106, calibrated from real hardware. Each Deluge voice is one DCO: saw, pulse with its width, the sub an octave down and noise, with the Juno-106's own levels and slider curves. It plays through the Deluge's envelopes, LFOs, mod matrix, FX and unison. Its IR3109 filter is in every LPF list, its four position HPF runs on the track, and its BBD chorus is a Mod FX type any track can use.

### Turning it on

- **SHIFT + SYNTH**, then **BRUNO106**, then **BASS**, **LEAD**, **PAD** or **MISC**, then turn SELECT to play through the presets. See [Synth browser](#13-synth-browser).
- Or press the **SYNTH MODE** pad on any synth (or hold a kit row's audition pad and press it) and choose **BRUNO106**, after **BROPHET**. A new BRUNO106 sound gets the Bruno106 filter, envelope 2 on its cutoff, and an envelope that holds while the key is down.

### Controls

From v1.78 the pads are in the [Bribesynth pads](#47-bribesynth-pads) layout: the DCO on OSC1, the sub, saw and HPF on OSC2. BRUNO CHORUS is a MOD FX type: its mode, rate and depth are in the MOD FX menu, not on these pads. Hold **SHIFT** and they pulse purple.

| Control | Display | Pad (SHIFT + pad) | Gold knob | What it does |
|---|---|---|---|---|
| **Saw** | **SAW** | OSC2 row 3 | | Saw on or off (a parameter: automate, lock, patch) |
| **Pulse width** | **PW** | OSC1 row 4 | CUSTOM 3 | 0 is a square, up to a narrow 95% pulse. With PWM source on LFO, how far LFO 1 sweeps it |
| **PWM source** | **PWMS** | OSC1 row 5 | | **MAN** (the slider is the width) or **LFO** (LFO 1 sweeps it from square to the slider), as the Juno-106's switch (new in v1.78) |
| **Level** | | OSC1 row 1 | | The Deluge's own oscillator level |
| **Pitch** | | OSC1 row 2 | | The Deluge's own transpose: 12 down for the Juno's 16', 12 up for 4' |
| **Noise** | **NOIS** | OSC1 row 8 | | Noise level, on the Juno-106's slider curve |
| **Sub level** | **SUB** | OSC2 row 1 | CUSTOM 2 | The square sub an octave down, a little louder than the saw at the top |
| **Pulse** | **PULS** | OSC1 row 3 | | Pulse on or off (a parameter) |
| **HPF** | **HPF** | OSC2 row 6 | | The Juno-106's slider: **BOST** (bass boost), **FLAT**, **236** or **754** Hz |
| **Chorus** | | MOD FX TYPE | | BRUNO CHORUS: pick it as the MOD FX type (from v1.78 it has no pad of its own) |
| **Chorus mode**, **rate**, **depth** | **CMOD** | MOD FX menu | | **I**, **II** or **I-II**, and from v1.78 its rate and depth (64 is the mode's own), while BRUNO CHORUS is the MOD FX type |
| **Slop** | **SLOP** | OSC1 row 6 | | How much each note differs from the last, as the parts of a real voice do: tuning (about 12 cents at the top), the pulse width's range and the level |

The Attack and Release gold knobs stay on envelope 1, and Mod rate and Mod depth are the Deluge's vibrato (LFO 1's rate, and LFO 1 to pitch), as on any synth. One LFO for vibrato and PWM is how the Juno does it too. Every control except PWM source is a Deluge parameter (Saw, Pulse and HPF from v1.78), so it can be parameter locked, automated, MIDI learned and patched from the mod matrix. They're also in the sound menu under **Drum synth** and on BRUNO106's page of the drum synth pad editor.

### The Bruno106 filter

**Bruno106** (**BRUNO106** on the 7-segment display) is an LPF type, after **Brophet** in every LPF list: synths, kit rows, audio clips and the song. It's KR-106's model of the Juno-106's IR3109: four poles with the BA662 feeding the output back, on the Juno-106's resonance curve.

- **Resonance** comes in the Juno-106 way and self-oscillates near the top, at the cutoff's pitch.
- **LPF MORPH** is its drive: up to 18 dB into the filter's OTAs, 12 dB of it taken back off after.
- The four stages run clean and the feedback stage carries the saturation, so it holds the voice's CPU at BROPHET's.

### HPF

The Juno-106's high pass slider, once per track on all its voices together, before the Mod FX, as on the hardware.

- **BOST** is the bass boost: a shelf of about +10 dB at the very bottom, easing off above 100 Hz.
- **FLAT** is off, and costs nothing.
- **236** and **754** cut below those frequencies, gently (6 dB an octave), for thinner pads and leads.
- Moving between positions fades over 1.5 ms, so it doesn't click.

### BRUNO CHORUS

The Juno's two-line BBD chorus, as a **Mod FX** type (**BRUNO CHORUS**) on any track: synths, kit rows, kits and the song. Pick it in the MOD FX menu, or with the chorus pad on BRUNO106.

- With it picked, **Chorus mode** (**CMOD**) appears in the MOD FX menu: **I**, a slow wide sweep; **II**, faster and a little shallower; **I-II**, a fast shallow vibrato. Rates and depths are KR-106's, measured on hardware.
- Changing mode fades out and back in over 5 ms. The Deluge's MOD FX rate, depth, feedback and offset aren't used: as on the Juno, the mode sets them.
- [Glass's BRUNO106 panel](#bruno106-panel) has a chorus **Rate** (a quarter to four times the mode's own) and **Depth** (none to twice the mode's). The middle of each is the mode's own. Songs and presets save them (`brunoChorusRate`, `brunoChorusDepth`) only once moved.
- It keeps a stereo track stereo: each delay line takes its own side.
- It runs once per track, not per voice. Songs and presets save the mode (`brunoChorusMode`).

### The presets

212 presets in `LEAD`, `BASS`, `PAD` and `MISC`:

- **13 made for this build:** basses with the bass boost, PWM leads, chorused strings and pads, brass, organ and a couple of effects.
- **199 converted from KR-106's preset data** (GPL-3.0): the factory bank and David Churcher's patch library, which KR-106 ships. They use KR-106's own curves for cutoff, envelopes, LFO, pulse width, sub and noise. Bank numbers are dropped from the names. Each plays with BRUNO CHORUS as the original's chorus switches set it, no velocity, and six voices. LFO delay has no equivalent here, so delayed vibrato starts straight away, and the longest releases stop at about 4.9 seconds. A few effects patches play only the filter ringing at full resonance. Credits in [`presets/SYNTHS/BRUNO106/CREDITS.txt`](presets/SYNTHS/BRUNO106/CREDITS.txt).

### Good to know

- **CPU:** about 1.7% of the Deluge a voice (around 380 ns on LOAD's **VNS**), less than a stock synth voice. An envelope on the filter adds some, as it does on any synth.
- On a kit row it plays at the row's note.
- Songs and presets save every setting. Firmware without BRUNO106 doesn't know it or BRUNO CHORUS.

<details>
<summary>Changelog</summary>

- **v1.47:** Glass's BRUNO106 panel rebuilt in three rows.
- **v1.34:** Glass's BRUNO106 panel, and BRUNO CHORUS Rate and Depth. *Fixed:* the 34 converted presets with DCO vibrato had almost none; they now have the original's depth.
- **v1.32:** 199 presets converted from KR-106's preset data.
- **v1.31:** BRUNO106, the Bruno106 filter, the HPF and BRUNO CHORUS.

</details>

[Back to top](#readme-top)

## 27. BRIBELUGE GLASS

<sub>Formerly known as Companion.</sub>

A second screen for the Deluge on a phone or tablet, over USB. It runs in the browser: **[thisisbribery.com/bribeluge/glass](https://www.thisisbribery.com/bribeluge/glass/)** (source: [thisisbribery/bribes-companion](https://github.com/thisisbribery/bribes-companion)).

It talks plain USB MIDI. The display mirror is the Deluge Community firmware's screen-over-SysEx feature (started by bfredl), and Bribeluge adds its own SysEx messages under the same header. Credits and the full message list are on the [Glass page](https://www.thisisbribery.com/bribeluge/glass/#credits).

### What it shows

- **Top bar:** Play, Record, the tempo and the Deluge's display mirrored (7SEG or OLED, switchable; the Deluge's own display stays on either way). Under it, **MIRROR** and **LOCK** and [the Deluge's buttons](#the-deluges-buttons).
- **Readout:** whatever the display shows, spelled out in full English (no four letter abbreviations), with a menu item's name and value side by side.
- **Track:** a drawing of the engine, the main settings as knobs (greyed out where the Deluge would say **CANT**), and each engine's own controls and switches: a drum engine's controls, the 303's knobs and filter. They work both ways: drag a knob up or down with a finger or the mouse and the Deluge follows, as if you'd turned it there; turn it on the Deluge and the knob moves. Tap a knob without dragging and it opens on the Deluge. Tap a switch to step it to its next setting. Every engine gets its own panel (below, and [Engine panels](#33-engine-panels)).
- **Gold knobs:** the two knobs of each of the eight mod buttons, with the lit pair glowing. Drag one to turn it: if its mod button isn't lit, the Deluge lights it first, as only the lit pair turns. It goes through the Deluge's own knob, so the value popup, affect all on a kit and holding notes for parameter locks work as with your hand on it. A knob on a patch cable covers its whole range, -50 to +50. On an [AUTOSLICE](#46-autoslice) row the slice knobs read the slice, the slice start in ms and the pitch in semitones, and dragging them moves in those steps. Tap a pair to light its mod button.
- **Gold knobs of a MIDI track:** the CC each one sends and its value, and a list to put a CC on one. See [Gold knobs on MIDI tracks](#gold-knobs-on-midi-tracks).
- **Kits:** every row's engine, and a list of the kit's sample rows that light as they play. Tap one to open its sample's waveform.
- **Pickers and browsers:** SHIFT + SYNTH and SHIFT + KIT as picture tiles, preset folders as a scrollable list. Tap to choose, tap again to load. Choosing an engine, an oscillator type or a crush, saturation or master clip type gets picture tiles too: see [Picture pickers](#picture-pickers).
- **Follows the Deluge:** the screen goes where the Deluge goes, so there's nothing to scroll to find. A menu, SHIFT + SYNTH, SHIFT + KIT, a browser, a waveform or the song view opens at the top with its selection in view. Choose a new kit or synth, or change track, and the page centres on its main panel, ready to play. Back out of a menu without changing anything and you're where you left off. Open a setting on the Deluge and its knob scrolls into view.
- **NAV:** a column down the left side lists the sections the track shows: TOP, PANEL (the engine panel), GOLD, ENGINE (the engine's own controls), then the sound's settings, OSC, FILTER, ENV, LFO, VOICE, EXT, FX, DRIVE, SIDE and MASTER (see [Every setting of the sound](#every-setting-of-the-sound)), plus ROWS and SAMPLES on a kit, and USB. Tap one and the page glides to it, centred. The section in view stays lit as you scroll, and while a menu or browser is up on the Deluge it's listed on top.
- **Menus:** whenever a menu is open on the Deluge (SELECT in a clip, the song menu, SHIFT + SELECT settings), Glass shows it whole page: every open level side by side as columns, like a file browser. Tap any entry at any level and the Deluge goes straight there (it goes back up to that level, turns to the entry and presses SELECT, faster than you can on the select knob), and the NAV column lists the menu's top level so any section is one tap away. A setting being edited gets its own column with its value large, **-10**, **-**, **+** and **+10**, and its choices as tiles when it has named ones. **Back** and **Close menu** sit at the top. When the menu closes, Glass goes back to what it showed before. A single setting opened from a shortcut pad (or by tapping a knob on Glass) doesn't take over the page. On an OLED Deluge with horizontal menus, the setting highlighted on a page (MASTER, ENV, FILTER and so on) gets the value column, and tapping another entry moves the highlight there.
- **Waveforms:** audio clips, sample markers and Start offset, full width with every playing note's playhead. Drag the start, loop and end markers, or the offset.
- **USB audio:** the USB audio mode, whether the computer is recording the Deluge or playing into it, a map of the four channel pairs with the tracks on each, and every track's USB bus to tap, at the bottom of the track and song views. See [USB multitrack audio](#37-usb-multitrack-audio).
- **Song:** rows view and grid view in the pads' order, each clip with its steps, playhead, the pads' colours and the section pads' glow by track type. Tap a clip to open it (in grid view, hold it), its launch pad to launch it (in grid view, tap it), or a section to launch that. The arranger shows the same stretch of the song as the pads, with the playhead.

### Mixer

Every track in the song side by side, from **MIXER** on the song page. It works both ways: move something on the Deluge and it moves here. Needs v1.81, as do the lock, the buttons and the MIDI gold knobs below.

- **From the Deluge:** in song view or the arranger, hold the **LEVEL/PAN** gold knob button and press **KEYBOARD**. The same again goes back to the song. The display says **MIX** or **SONG** (**Glass mixer** or **Glass song** on OLED). In a kit clip the same buttons open the [kit mixer](#32-kit-mixer).
- **Each strip, bottom to top:** level, pan, filter (one bar: the high-pass comes in from the left, the low-pass from the right), reverb, delay, saturation, then **M** (mute), **S** (solo) and the track's name. The faders have the tracks' colours on the Deluge. Tap a name to open that track.
- **Moving things:** drag anywhere on a fader or bar and it moves from where it is. Slide your finger off across it for finer moves, and double tap to put it back to its default.
- **Mute and solo** act at once. They don't wait for the bar as the Deluge's pads do.
- **Several clips:** a move changes the track in all of its clips by the same amount, so launching another clip doesn't jump the level.
- **MIDI and CV tracks** have mute and solo only. There are no level meters.

### Lock

Glass normally follows the Deluge. That's **MIRROR**. Press **LOCK** and it stays on the page it's showing, a synth's panel for example, while you work on another track on the Deluge. Everything you move on Glass still goes to the locked track.

- **LOCK** glows while it's on. Press it again, or **MIRROR**, to go back to following.
- It lets go by itself if you delete the track or load another song.

### The Deluge's buttons

A row of buttons under the top bar, in the order the Deluge has them.

- **SONG** goes to song view, and from there to the arranger. **CLIP** goes to the clip, from menus and browsers too.
- **SELECT** and the arrows beside it are the select knob. **SHIFT** goes with the next press: **SHIFT** then **SELECT** opens the settings.
- **SYNTH** and **KIT** open a list: change this track, or make a new one, plain, from the presets or by type. **MIDI**, **CV** and **AUDIO** do the same with what they have, and in song view they make a new track straight away.
- **BACK** goes up one level. It never undoes. **UNDO** and **REDO** are separate buttons.

### Gold knobs on MIDI tracks

On a MIDI track Glass shows its sixteen gold knobs with the CC each one sends and its value, 0 to 127. Drag one and the CC goes out. The names come from the track's MIDI device file if it has one.

- **To put a CC on a knob:** tap an empty knob, or the name of one that has a CC, and pick from the list. Pitch bend, the mod wheel and channel pressure are there too, and **NONE** clears it.
- It's the same as holding the gold knob and turning **SELECT** on the Deluge, and it's saved with the song.
- The CC rows of a [MIDI kit](#16-midi-kits) aren't covered.

### Every setting of the sound

Below the gold knobs, Glass lays out every setting of the synth or kit row being played, in blocks you can reach from the NAV column. Each one works both ways like the panels: drag a knob and the Deluge follows, turn it on the Deluge and the knob moves. A box with an arrow is a choice: tap it for its list, or its picture tiles where it has them.

- **Engine:** a bar at the top with the engine's drawing and name. Tap it (or the engine drawing in the header) to open **SYNTH MODE** on the Deluge, with the [engine picker](#picture-pickers) on Glass.
- **OSC:** each oscillator's type, level, pitch, pulse width, wavetable position and FM feedback, oscillator sync, noise, and the FM modulators.
- **FILTER:** the low-pass and high-pass filters' mode, frequency, resonance and morph, and the filter order.
- **ENV and LFO:** envelopes 1 and 2 (attack, decay, sustain, release) and LFOs 1 and 2 (shape, rate, sync with its note length).
- **VOICE:** polyphony, unison voices, detune and spread, portamento, priority, master transpose, pan, level, [pan spread](#25-pan-spread), wavefolder and [Feedback](#22-feedback).
- **EXT:** envelopes 3 and 4 and LFOs 3 and 4, kept below the main voice so the page leads with what you reach for most.
- **FX:** Mod FX (type, rate, depth, feedback, offset), delay (amount, rate, feedback, tone, sync, ping-pong, analog) and reverb (model, amount, room size, damping, width, HPF and LPF; on [VOID](#35-void-reverb) the room size reads as its time, and its feedback, warp, density, mod rate and mod depth join them).
- **DRIVE:** EQ bass and treble with their frequencies, saturation type and drive, crush type, bitcrush and decimation.
- **SIDE:** sidechain send, ducking and shape, the compressor (mode, amount, ratio, attack, release, blend and HPF, with [BR-OTT](#40-br-ott)), the arpeggiator's rate and gate, and the stutter: [mode](#36-stutter-modes), rate, mix, variation, direction and quantize.
- **MASTER:** the song's master clip type, drive and ceiling.
- **Only what applies:** a setting the sound doesn't have is left out, and a block with nothing left goes too. A drum engine kit row shows no oscillators, FM modulators only show on FM, wavetable position only on a wavetable, pan spread only on a poly sound.
- This takes the place of the main settings knobs while it shows.

### Picture pickers

When the Deluge opens one of these settings, Glass takes over the page with a tile for every choice, the current one lit. Tap a tile and the Deluge picks it and closes the setting, as if you'd turned the select knob there and pressed it.

- **Engine (SYNTH MODE):** every synth and drum engine as its Glass panel render, in three groups: Synths, Drum voices and Drum machines. It comes up when you choose SYNTH MODE on a kit row or a synth track, from the Deluge's menu or from Glass's engine bar.
- **Oscillator type:** each type with a drawing of its wave. From the menu, or the Type box under OSC.
- **Crush, saturation and master clip types:** each type as a sine going in and the shape that comes out, with a line on what it does to the sound. From the menu, or their boxes under DRIVE and MASTER.
- **Back** goes up a level on the Deluge and **Close** puts the page back.

### BRUNO106 panel

With a BRUNO106 synth or kit row selected, Glass shows a panel of sliders, switches and buttons laid out left to right like the synth BRUNO106 comes from. It works both ways: drag a slider and the Deluge follows, as if you'd turned its knob (automation recording, an open menu and the gold knob lights follow too); turn a knob on the Deluge and the slider moves.

- **First row:** **LFO** rate. **DCO** range (16', 8', 4'), LFO (vibrato, up to 4 semitones), PWM with its LFO / MAN switch, pulse and saw, sub, noise and Slop. **HPF** (bass boost, flat, 236 Hz, 754 Hz). **VCF** frequency, resonance, envelope polarity, envelope amount, LFO and keyboard follow. **VCA** ENV / GATE and level. **ENV 1**, the amp envelope.
- **Second row:** **ENV 2**, the filter envelope. **Chorus** I and II (both for I+II), Rate and Depth. **Drive** (the Bruno106 filter's drive), Crush, Deci and Sat. **Delay** amount, rate and feedback. **Reverb** amount.
- Sliders move with your finger from where they sit, so touching one doesn't make it jump. Several fingers can move several sliders at once.
- PWM on LFO works as on the original: the LFO sweeps the pulse width between square and the slider. GATE sets envelope 1 to an organ gate; ENV gives it envelope 2's shape back.
- On a phone or a narrow tablet the columns narrow so each row fits; on a short screen the sliders get shorter.

### BROPHET panel

With a BROPHET synth or kit row selected, Glass shows a panel of knobs and LED buttons in the order of the synth BROPHET comes from, left to right. It works both ways like the BRUNO106 panel: drag a knob up or down and the Deluge follows as if you'd turned its knob; turn a knob on the Deluge and the panel's knob moves.

- **First row:** **Poly-mod** filter envelope and osc B amounts, to Freq A and / or PW A. **LFO** rate, saw / triangle / square, amount to Freq and to Filter. **Osc A** frequency (semitones), saw and pulse, pulse width, Sync.
- **Second row:** **Osc B** frequency, fine, saw / triangle / pulse, pulse width, LO and KBD. **Mixer** osc A, osc B and noise. **Filter** cutoff, resonance, envelope amount, keyboard follow and drive.
- **Third row:** **Filter env** and **Amp env** (A, D, S, R). **Master** glide, analog and volume.
- **Fourth row:** **Dirt** (crush, deci, sat), **Delay** (amount, rate, feedback) and **Reverb**.
- Buttons follow the synth's rules: an oscillator keeps at least one wave on, and the LFO shapes pick one. Osc B's frequency reads two octaves each way on the keyboard and four with KBD off.
- Two looks, from the faint **P5 | P8** switch in the panel's header: **P8** (black panel, red LEDs, silver-capped knobs) or **P5** (wood cheeks, cream lettering and buttons). The tablet remembers which.

### WAVE panel

With a synth whose oscillator 1 or 2 plays a wavetable selected (any WAVE preset, or your own), Glass shows the table itself, like a wavetable synth's display, with the settings that move through it beside it. It works both ways, like the other panels.

- **The table:** its frames drawn as a stack going back, the first at the front. The bright blue frame is where the position knob sits; each note playing is an orange line moving through the stack, with everything patched to the position (envelope 2, LFO 1, velocity) included, and a tick on the rail at the side so you can follow it. Osc B gets its own view when it plays a wavetable.
- **Drag up or down on a table** to move its position, as with the knob. **3D / 2D** in its corner switches to one flat cycle, the knob's frame large with the notes over it.
- **Beside it:** **Osc A** and **Osc B** position, envelope 2 and LFO 1 amounts on the position (centre is none, either way from there), level and pitch.
- **Underneath:** **LFO 1** rate, **Env 2** (the one that sweeps the position on the WAVE presets), **Filter** cutoff and resonance, **Amp env**, **Tone** (wavefolder and [Feedback](#22-feedback)) and **Out** (volume and reverb).
- The Deluge sends a table once, a little at a time, when it's loaded or the panel opens (about a quarter of a second for a big one), then only the positions while they move.

### Engine panels

TRIBE, CYC, LXR and GIN kit rows (and synths in those SYNTH MODEs) each get a panel of their own, and so do ULTRAKIK, XIA, BRIBERING, the 303, DX7 and the Deluge's own SUBTRACTIVE, FM and RINGMOD. Touching a control on any panel lights the mod button whose gold knobs turn it, and **SHORTCUT** opens its setting on the Deluge. See [Engine panels](#33-engine-panels).

### USB audio

At the bottom of the track and song views: the USB audio mode, whether the computer is recording the Deluge or playing into it, a map of the four channel pairs with the tracks on each, and every track's USB bus to tap (Bribeluge v1.77 and later; earlier firmware shows the status only). See [USB multitrack audio](#37-usb-multitrack-audio).

### Using it

1. Connect the phone or tablet to the Deluge's USB port (with a USB-C or OTG cable).
2. Open the page in Chrome and allow MIDI when asked. It finds the Deluge by itself.
3. Optional: Chrome's menu > **Add to Home screen**. It then opens fullscreen from its icon, works offline, keeps the screen awake and reconnects on its own.

### Good to know

- It needs a browser with Web MIDI: Chrome or Edge on Android, Windows, macOS or Linux. Safari, and every browser on iPhone and iPad, doesn't have it.
- It needs Bribeluge on the Deluge. On other firmware, or an old Bribeluge, a line across the top says so and links to the latest.
- The Deluge only sends Glass's messages while Glass is connected, and DEx and other editors keep working alongside it.
- To charge a tablet while it's connected you need a USB-C hub with Power Delivery pass-through; not every tablet charges while it powers a USB device.

<details>
<summary>Changelog</summary>

- **v1.81:** the [mixer](#mixer), the [lock](#lock), [the Deluge's buttons](#the-deluges-buttons) and [gold knobs on MIDI tracks](#gold-knobs-on-midi-tracks). In song view and the arranger you can open a clip by tapping it (hold it in grid view). MIDI and CV tracks are named by their channel. A line across the top says when your firmware is out of date. *Removed:* the CLASSIC style, and STOCK mode, so Glass no longer works with the plain community firmware.
- **v1.77:** the USB block follows the community firmware's buses: one tap picks a track's bus.
- **v1.76:** on an [AUTOSLICE](#46-autoslice) row the gold knobs read the slice, the slice start in ms and the pitch in semitones; *fixed:* dragging them overshot.
- **v1.72:** *Fixed:* after dragging the [BRASH101](#44-brash101) ENV sliders or graph, the amp envelope stopped following the Deluge. The delay Time knobs on the 303, BRIBERSAW and CHIP panels now go up for a longer delay, like BRASH101's. Glass learns from the Deluge how it numbers its filter and oscillator lists, so older firmware gets the right filter when you pick one (on v1.65 and older it works this out by itself). The BRIBELUGE CONNECTED animation waits for Bribeluge to answer, so a Deluge on other firmware doesn't get it, and it's skipped when your device asks for reduced motion.
- **v1.71:** *Fixed:* picking OLED in the top bar swapped the Deluge's own display type, so a 7SEG Deluge went dark. Now the 7SEG keeps running and the Deluge draws the OLED picture for Glass alone, popups included. Close Glass or pull the cable and the picture just stops, with nothing to undo. Glass remembers which view you picked; on firmware before v1.71 it stays on 7SEG.
- **v1.68.1:** *Fixed:* the delay amount moved the feedback too on sounds saved before the delay had its own feedback, which includes most presets; it moves only the amount now, and Fdbk shows the feedback you hear. BRASH101 has a card in the synth and engine pickers.
- **v1.67:** the [BRASH101](#44-brash101) panel, laid out as the SH-101 with levers you drag (they click into each position) or tap, and delay amount, time and feedback.
- **v1.59:** the [BRIBERSAW](#41-bribersaw) panel. BRIBERSAW joins the oscillator picker with a tile of its own (a fan of saws), and the synth picker with a card. The oscillator tiles go by name now, so the ones after it stay right on older firmware without it.
- **v1.58:** the compressor gets a block of its own on the SIDE page: MODE ([BR-OTT](#40-br-ott)), amount, ratio, attack, release, blend and HPF. *Fixed:* the compressor's threshold knob did nothing in the bottom half of its turn.
- **v1.57.1:** *Fixed:* using a shortcut button while the Deluge's sample browser was open could freeze the Deluge. Shortcuts now only act where SHIFT + a pad does on the Deluge itself. Arpeggiator menu taps missing on OLED: I couldn't reproduce this on v1.57. If it still happens, please open an issue with your firmware version and whether the Deluge's own screen moves when you tap.
- **v1.57:** *Fixed:* on OLED Deluges, the menu named a page of grouped settings (ENV, LFO, ARP and the like) after the group, which has no name of its own. It goes by the page's title now, as the OLED does.
- **v1.56:** renamed Glass. *Fixed:* knob shadows turned with the knob, so on a spinning control (the 303's) the shadow went round with it; they stay put now.
- **v1.55:** the USB audio block.
- **v1.50.1:** *fixed:* on an OLED Deluge every menu tap picked the next synth mode, and CHANGE ENGINE opened the menu instead of the engine picker.
- **v1.50:** every setting of the sound below the panels, and picture pickers for the engine, oscillator, crush, saturation and master clip types.
- **v1.48:** the Deluge's menus whole page, by touch.
- **v1.47:** panels for ULTRAKIK, XIA, BRIBERING, the 303, DX7, SUBTRACTIVE, FM and RINGMOD; BRUNO106 panel rebuilt.
- **v1.45:** touching a panel control lights its gold knobs; SHORTCUT; row keys sound their row.
- **v1.44:** TRIBE, CYC, LXR and GIN panels.
- **v1.41:** every knob works both ways: main settings, engine controls, switches and gold knobs.
- **v1.38.1:** *fixed:* moves on the WAVE panel never reached the Deluge.
- **v1.36:** the WAVE panel.
- **v1.35:** the BROPHET panel; knob moves on the Deluge show on a panel within 15 ms.
- **v1.34:** the BRUNO106 panel.
- **v1.33:** engine knobs named by their own control.
- **v1.32:** BRIBELUGE GLASS.

</details>

[Back to top](#readme-top)

## 28. Master clip

The very end of the song: a clipper or limiter after the master compressor, just before the output. Without it, anything over full scale hits the Deluge's plain digital clip, which is harsh. With it, the output stops at the ceiling with the curve you pick, and **Clip drive** pushes the mix into it for more density and loudness.

### Where it is

Press **SELECT** in song view, then **MASTER**, after Volume and Pan:

- **Master clip** (**MASTER CLIP**): **Off**, **Soft**, **Tanh**, **Hard**, **Tape**, **Fold** or **Limit**.
- **Clip drive** (**CLIP DRIVE**): 0 to +24 dB into it.
- **Ceiling** (**CEILING**): where the output stops, -12 to 0 dB. -1 to start.

Drive and Ceiling appear once a type is picked.

| Type | 7-seg | Sound |
|---|---|---|
| **Soft** | **SOFT** | Clean to 80% of the ceiling, then a cubic knee into it. The most transparent curve. |
| **Tanh** | **TANH** | Clean to 70%, then a tanh shoulder: the classic warm clip. |
| **Hard** | **HARD** | Straight up to the ceiling and flat. Loud and bright. |
| **Tape** | **TAPE** | Bends from halfway, rounder and earlier: saturated, a little squashed. |
| **Fold** | **FOLD** | Folds back down from the ceiling instead of flattening: drive it for metallic, synthy distortion on the whole mix. |
| **Limit** | **LIMT** | A peak limiter with 0.7 ms lookahead instead of a curve: it turns the peaks down just ahead of time, so the mix gets louder with drive without the clip's distortion. A hard clip at the ceiling after it catches what little gets through. |

### Good to know

- The curves run at twice the sample rate, so the clipping's top harmonics don't fold back down as noise: about 14 dB less of it than a plain clip on a hard driven tone.
- Every type adds the same 1.2 ms of latency, so switching between types while it plays is seamless. Turning it on or off crossfades over 12 ms, with no click.
- **Off** touches nothing and adds no latency. Songs saved without it load with it Off, so they sound the same.
- It's on the output, so resampling and stem export (with song FX) record it too.
- Songs save it (`masterClip`, `masterClipDrive`, `masterClipCeiling`), only when it isn't Off. Other firmware ignores it.
- It costs a few percent of the CPU while on, and nothing while Off.

[Back to top](#readme-top)

## 29. SHIFT

A three-band frequency shifter as a **Mod FX** type (**SHIFT**). It splits the sound at 250 Hz and 2.5 kHz and moves every frequency in each band by its own number of hertz. A pitch shift keeps a sound's harmonics in tune with each other; a frequency shift doesn't, so a little makes things wobble and detune, and more turns them clangorous, metallic and inharmonic. Past 0 Hz frequencies fold back up.

On synths, kit rows, kits, audio clips and the song: pick **SHIFT** in the **MOD FX** menu.

| Control | 7-seg | What it does |
|---|---|---|
| **Depth** (shown as **Shift amount**) | **SHIFT AMOUNT** | How far each band moves. At 0 it's off; the shifted sound comes in over the first quarter of the knob and the shift keeps growing to the top. |
| **Rate** | **RATE** | Glide: how long a change of amount takes to arrive, 30 ms to 2.4 s. Slow it down and sweep Depth for falling and rising smears. |
| **Feedback** | **FEEDBACK** | Sends the output back in through 30 ms, so each pass is shifted again: spiralling barber pole sounds. It comes in with Depth and is level-compensated. |
| **Offset** (shown as **Shift morph**) | **SHIFT MORPH** | Morphs between two sets of band shifts. Set A: low +90, mid -300, high -1500 Hz. Set B: low -190, mid +900, high +2500 Hz. |

### Good to know

- Depth is a normal Mod FX parameter: gold knob, automation, patch cables and parameter locks all work.
- In stereo the right side's shift runs a quarter turn ahead of the left, so a mono sound spreads out as it moves.
- It runs once per track, not per voice, but costs more than the other Mod FX types (a few percent of the CPU each): use it on a handful of tracks, or the kit or song.
- Each track with it on uses about 17 kB of memory, freed when you pick another type.
- Songs and presets save it (`modFXType` = `freqShift`). Other firmware loads it as no Mod FX.

[Back to top](#readme-top)

## 30. TRIBE

An 808 / 909 drum machine as a drum synth engine: eight voices (kick, snare, clap, rim, tom, hat, cymbal and cowbell), each with an **808 > 909** knob that runs smoothly from the way the 808 makes that sound to the way the 909 makes it. The kick goes from the 808's boom to the 909's swept VCO and click on one knob, with no engine change. Every other knob is centred on the real machine: at 64 it does what the 808 or 909 (or the blend the 808 > 909 knob points at) does, and turning it down or up goes past what either machine could. All synthesised, no samples, the 909's hats and cymbals included.

Both ends of every voice are fitted to recordings of a real 808 and a real 909 at known knob settings: their envelope, their spectrum over time and their pitch. On top sit extras after Hexinverter's Mutant drums: the BD9's wave switch and square sub on the kick, and the Mutant Snare's snappy resonance.

### Getting it going

- **A kit:** in clip view on an empty clip, press **SHIFT + KIT** and pick **TRIBE** (**TRIBE**). Eight rows, from the bottom: **KICK**, **SNARE**, **CH**, **OH**, **RIM**, **TOM**, **CLAP**, **CYM**. The two hats choke each other and the kick feeds the sidechain. With [Gate out](#15-gate-out) the kick, snare and hats fire gates 1 to 4.
- **Kits:** turn **SELECT** in the clip (or **SHIFT + KIT** for the list) to step through the eleven kits built in. Your own TRIBE kits saved to `KITS/TRIBE` come after them.
- **One voice on any row:** **SYNTH MODE** has **TRIBE KICK**, **SNARE**, **HAT**, **RIM**, **TOM**, **CLAP**, **CYMBAL** and **COWBELL**. Each starts as it sits in the TRIBE kit. On a synth track a TRIBE voice plays at the note, so the kick and tom play bass lines.
- **Every new kit track:** set **Defaults > Clip type > Kit** to TRIBE (see [Instrument Picker](#14-instrument-picker)).
- TRIBE rows are tinted red.

### The knobs

The same knobs and pads as the Cyc engines. **Gold knobs:** Custom 2 is **808 > 909**, Custom 3 is **Tone**, mod depth / mod rate are **Sweep** / **Sweep time**, attack / release are **Drive** / **Decay**. All twelve are parameters: lockable, automatable and patchable.

| Knob | Pad | What it does |
|---|---|---|
| **808 > 909** | MOD1, row 6 | 0 is the 808, 127 the 909, everything between a clean blend. The level stays put as you turn it, so it's safe to automate |
| **Tone** | MOD1, row 7 | Brightness. Kick: below 64 a softer click and a purer sine, above 64 the wave goes triangle then square (the BD9's WAVE switch). Snare: the 808's head balance, the 909's snappy brightness. Cymbal: low band against high |
| **Sweep** | MOD1, row 4 | Pitch drop depth (clap: spacing between bursts) |
| **Sweep time** | MOD1, row 5 | How long the drop takes, the 909's TUNE (clap: number of bursts, 1 to 8) |
| **Drive** | MOD1, row 2 | Soft clip after the envelopes |
| **Attack** | MOD1, row 8 | The transient: click, stick or pulse. Velocity drives it too |
| **Noise** | MOD2, row 1 | The noise layer: snappy on the snare, skin on the tom, sizzle on the hats, tail on the clap, clang on the cowbell. Kick: **Sub**, a square sub oscillator, off at 0 |
| **Noise tone** | MOD2, row 2 | Its colour (cymbal and cowbell: resonance). Kick: **Sub tone**, dark to raw |
| **Noise decay** | MOD2, row 3 | Its length (cymbal: low band decay). Kick: **Sub octave**, in thirds of the knob: two octaves down, one, or on the note |
| **Spread** | MOD2, row 4 | Kick: Hold, the boom held open. Tom: overtone above 64. Clap: humanise. Others: the tuning between their parts |
| **Character** | MOD2, row 5 | Kick: fold. Snare: **resonance**, the snappy's filter ringing up to a pitched ring. Clap: resonance. Tom: bend up or down for syndrum zaps, 64 none. Rim: clave at 127. Hat, cymbal, cowbell: ring mod |
| **Decay** | MOD1, row 1 | The main decay, a sixth to six times the machine's; 127 holds while the note does. On the hats one knob runs from the 808's closed hat (about 8) to its open hat (64) |
| **Punch** | MOD2, row 6 | On / off: a transient compressor, the peak stays and the body right after it comes up |
| **Crush** | MOD2, row 7 | Sample rate and bit depth down, past the 909's 6-bit sound |

Pitch (MOD1, row 3) is the Deluge's own transpose. The kick, snare and tom put their body on the note; the others move their whole sound with it, like the tuning trimmer inside the machine. Both machines' kicks sit at 49 Hz, so the kits play them on G1.

**Accent:** every TRIBE row has a velocity cable to Attack, as well as to level. Accented steps hit harder rather than just louder, as on the real machines.

### Kits

| Kit | What it is |
|---|---|
| **TRIBE** | The hybrid: an 808 body with some 909 punch on the kick, a 909 snare, 808 clap, rim and tom, 909-leaning hats and cymbal |
| **808** | Every voice at the 808 end, the cowbell in for the cymbal |
| **909** | Every voice at the 909 end |
| **MIAMI** | The long 808 boom, a bright snappy snare, clave, a conga, cowbell |
| **TECHNO** | A driven 909 kick tuned long, a dark square sub on its note under it, tight bright hats, a ride |
| **HOUSE** | The 909 with Punch on the kick, a looser clap, an open hat for the offbeats, a crash |
| **ELECTRO** | A short droopy 808 kick, a high snappy snare, a syndrum zap on the tom, cowbell |
| **TRAP** | An 808 that holds and rings with a sub an octave under it, a cracking hybrid snare, wide clap, rapid 909 hats |
| **HARDGROOVE** | Everything 909 and driven, a square sub growling under the kick, the snare's snappy ringing, hats crushed a little |
| **LOFI** | Half way between the machines and through the crusher |
| **INDUSTRIAL** | Past both machines: a square kick folded and subbed, a self-ringing snare, ring modulated metal, driven hard |

### How to approach it

1. Play the **808**, **909** and **TRIBE** kits to hear both machines and the blend.
2. On each row set **808 > 909** first, then shape it with **Decay** and **Tone**. Most classic sounds need nothing else.
3. Leave the rest at 64 until you want something new, then reach for the extras: the kick's sub and square wave, the snare's resonance, the tom's bend, ring mod on the metal.
4. Automate it: 808 > 909 across a section, Decay on the open hat, the kick's Sweep time, the tom's Bend.

### Good to know

- No TRIBE voice uses more CPU than its Cyc counterpart (kick against Cyc Kik, snare against Cyc Snr, clap against clap eng, tom and rim against Cyc Perc, hat, cymbal and cowbell against Cyc Metal) at any setting, with Punch, Drive and modulation on or off. On my test song the 808 kit reads 31.7% against 36.1% for recordings of its own sounds (v1.80).
- Every voice peaks about 1.5 dB under the engine's full scale at its centred knobs, at any 808 > 909 setting. Since v1.56 that full scale matches a sample row's.
- The 909 never had a cowbell: TRIBE's 909 end of it is built the 909's way. The 909 cymbal's long tail is set by ear, as the recordings stop short.

[Back to top](#readme-top)

## 31. Scrolling 7SEG text

Four letters don't say much. With **7SEG text** set to **SCROLL**, the 7-segment display flashes each menu item's and option's four letter name, then scrolls its full name: **CTYP** then **Crush type**, **ENV1** then **Envelope 1**. You read the short name at once and get the full one if you wait.

To turn it on: **SHIFT + press SELECT** to open Settings, go to **Community Features** (**FEAT**) and set **7SEG text** (**TEXT**) to **SCROLL**. It starts on **7SEG**, the stock four letter names.

- **Menu names and options:** the four letter name flashes three times (with its dot), then the full name scrolls back and forth until you move on.
- **When the full name says nothing more,** the four letter name shows as it always did, with no flash and no scroll: a name that fits (**FX**), the same letters in other case or spacing (**LFO1** for LFO 1, **ULAW** for u-Law), or one that fits once its spaces go (**LP18** for 18 dB).
- **Context menus:** the four letter option blinks, then its full name scrolls.
- Turning SELECT replaces the text at once. You never wait for a scroll to finish.
- **Performance view:** the first press on a column flashes the name of the setting it plays twice, then shows its value as before, so you know which effect you're on. This one works whatever 7SEG text is set to. The filter columns read **LPFF** and **LPFR** (frequency and resonance), **HPFF** and **HPFR**.

### Good to know

- The setting only shows on a 7-segment display, real or emulated. OLED Deluges don't change.
- A few menus still show four letters: those that build their own display text, such as DX7 parameters and MIDI channels, and option names inside Community Features such as **SCAL** and **FILL**.
- Some letters (M, W, K, X, V) are rough on seven segments, as with any scrolling name on the Deluge.

<details>
<summary>Changelog</summary>

- **v1.57:** the filter columns in performance view read LPFF, LPFR, HPFF and HPFR. Both columns of a filter used to read LPF (or HPF).
- **v1.56:** performance view flashes a column's setting name on its first press.
- **v1.46:** the four letter name flashes three times before the full name scrolls, and names where the full one says nothing more show as four letters.
- **v1.42:** 7SEG text, with SCROLL showing full names.

</details>

[Back to top](#readme-top)

## 32. Kit mixer

On the stock Deluge, balancing a kit means holding each row and turning its LEVEL knob, one row at a time, with nothing showing how the rows sit against each other. The kit mixer turns the grid into a fader per row.

In a kit clip, hold the **LEVEL/PAN** gold knob button and press **KEYBOARD**. The display shows **MIX** (**Mixer** on OLED) and **KEYBOARD** blinks. Do the same again to go back to the steps (**STEP**).

- **The bars:** each row's pads show its level, from the bottom of the LEVEL knob on the far left to the top on the far right. The brightest pad is where it sits now.
- **Setting a level:** press a pad on the row. It does what turning that row's LEVEL gold knob would: the value pops up, undo takes it back and MIDI follow sends it.
- **The bars keep up** when the level changes some other way: the gold knob, automation playing back, MIDI or [Glass](#27-bribeluge-glass).
- **Mute and audition pads** work as normal. A muted row's bar goes grey.
- **SHIFT + pad** shortcuts open their menus as normal.
- Scroll up and down to reach more rows. Scrolling left and right does nothing, as there are no steps on screen.

### Good to know

- It works on every kit: the Bribeluge kits (TRIBE, Cycles, LXR, GIN) and your own, sample and synth rows included. MIDI and gate rows stay dark.
- Notes, automation and parameter locks are never touched. While the bars show, the pads can't reach the steps, and the note editors and Euclidean edits stay closed.
- Automation behaves as it does with the knob: a pad press holds the new level until the next automation point, or records it if you're recording.
- Leaving the clip, or changing it from a kit to something else, brings the steps back.

[Back to top](#readme-top)

## 33. Engine panels

Every engine gets a panel on [Glass](#27-bribeluge-glass) with its name across the top, looking and working like the instrument it comes from: the drum machines, the drum voices, every synth engine and the Deluge's own synth modes, next to the [BRUNO106](#bruno106-panel), [BROPHET](#brophet-panel) and [WAVE](#wave-panel) panels.

With a kit row or a synth on one of these engines selected, Glass shows its panel.

**Drum machines** (built in kits, a row per voice):

- **TRIBE:** an 808 on the left (dark panel, cream knobs, orange lettering) and a 909 on the right (silver panel, black knobs), blending into each other in the middle, where the big **MORPH** knob sits. Pitch sweep, attack and **PUNCH**, the noise (or the kick's sub, the snare's snappy, the clap's tail), the voice's own two, tone, decay, drive and crush, then the row's tuning, level, pan, filters and sends.
- **CYC:** bone and grey, with the four big machine knobs (**Color**, **Shape**, **Sweep**, **Contour**, or what the machine calls them), decay, drive and **PUNCH**, and a row of lights showing which machine the row plays.
- **LXR:** black with pink LED rings around every knob. The layout follows the voice: kick and toms (osc, pitch envelope, FM), snare (osc, pitch envelope, noise and its filter) or cymbals and hats (osc and two modulators), then the transient, decay and drive.
- **GIN:** machined gunmetal with aluminium knobs, and a scope showing the tone's wave bent by its pitch modulation next to the noise burst. Tone, pitch mod, mix, the noise and its filter and envelope, drive, decay, EQ and the row's tuning, level, pan and sends.

**Drum voices** (one engine on a row):

- **ULTRAKIK:** an oxblood kick drum shell with a chrome hoop and chrome knobs, and a drum head drawing the pitch drop as you turn it. Pitch (a big **PUNCH**, sweep, bend), body (wave, fold, grit, sub, hold), click, drive and its type, crush, decay, tuning and a **PRESET** knob that loads its 16 kicks as its preset menu does.
- **XIA:** silver modules on black rails. DXIA shows its three operators (blendex and frequency each), DIIA its partials (weight, alloy, shape) and strike, then drive, decay, **PUNCH** and the **VARIANT** (L, B, C or G, I, H), which loads that variant as SYNTH MODE does.

**Synths** (next to BRUNO106, BROPHET and WAVE):

- **BROOG:** see [The BROOG panel](#the-broog-panel).
- **BRIBERSAW:** see [The BRIBERSAW panel](#the-bribersaw-panel).
- **BRASH101:** see [The BRASH101 panel](#the-brash101-panel).
- **BRIBERING:** deep teal, with a resonator drawn in rings that follow **Structure**, **Brightness** and **Damping** and a string struck at **Position**. Model, strings per voice, bow, drive, the four big knobs, tuning, attack and release, filters and sends.
- **303:** brushed metal, big black knobs and a sprayed-on acid smiley: tuning, a big cutoff, resonance, env mod, decay, accent, the saw to square wave, the level up top, slide, the filter type (303, LP18, DIRT) and its drive, amp decay, delay amount, time and feedback and reverb, and a row for [Shikaka Piranha](#shikaka-piranha). A [303 V2](#303-v2) has a pink **V2** stamp beside the name, and its smiley melts down behind the knobs.
- **DX7:** a brown body with a green screen showing the voice's name, which operators are on, the algorithm and feedback. Six operator strips (on, ratio and fine beside a tall level fader), the algorithm and feedback, the LFO, transpose and sends.
- **SUBTRACTIVE, FM and RINGMOD:** the Deluge's own synth modes, in aluminium with dark sections and a strip of pads, pink, teal and amber. SUBTRACTIVE: both oscillators (type, transpose, pulse width, level, sync), noise, both filters and their modes, two envelopes, two LFOs, mod FX, delay, reverb and unison. FM: both modulators (amount, transpose, feedback, where modulator 2 goes) and both carriers, with a drawing of the routing. RINGMOD: both oscillators ring modulated, through the filters. An oscillator can switch between the plain waves here; a wavetable or sample is picked on the Deluge.

The **BRUNO106** panel sits in three rows that fill the width (the synth's own panel, then the amp and both envelopes, then the effects), with **PWM SRC**, **ENV POL**, **ENV AMT**, and **SLOP** in its own **VOICE** section.

Every panel works both ways: drag a knob up or down and the Deluge follows, as if you'd turned it there; turn it on the Deluge and the panel's knob moves. Buttons pick a setting (a wave, a filter type, **PUNCH** on or off).

- **The voice's names:** knobs are labelled the way the Deluge names them for that voice. TRIBE's kick shows **Sub**, **Hold** and **Fold** where the snare shows **Snappy** and **Resonance**; the Cyc clap and Vtg snare rename the machine knobs.
- **Row keys:** a key for each of the kit's rows on that engine runs along the bottom, the one being edited lit. Press one and the Deluge selects that row and sounds it for as long as you hold the key, as its audition pad would, and the panel follows it.
- **Gold knobs follow your finger:** touch any control on any engine panel (BRUNO106, BROPHET and WAVE too) and the Deluge lights the mod button whose gold knobs turn it: touch **LPF** and cutoff/resonance lights, touch **Tune** on a drum row and **CUSTOM 1** lights. Controls no gold knob holds (a wave, **PUNCH**) leave the buttons as they are.
- **SHORTCUT:** a button at the bottom right of every panel. While it's lit, touching a control also opens its setting on the Deluge, as holding **SHIFT** and pressing its shortcut pad would. It stays as you left it on that tablet.
- **The kit picker** draws TRIBE, CYC, LXR and GIN as these panels look, so a new kit shows what you're about to get.
- **Every row's own settings** sit on each drum panel too: tuning (48 semitones each way), level, pan, the filters and the delay and reverb sends.
- **No engine panel:** sample kit rows and audio inputs have their own views, and wavetable sounds have the WAVE panel.

<details>
<summary>Changelog</summary>

- **v1.81:** the 303 V2 stamp and melting smiley.
- **v1.67:** the BRASH101 panel.
- **v1.59:** the BRIBERSAW panel.
- **v1.52:** the BROOG panel.
- **v1.51:** the 303 panel redrawn, with Shikaka Piranha, delay time and feedback (it showed the delay amount as feedback before).
- **v1.47:** panels for ULTRAKIK, XIA, BRIBERING, the 303, DX7, SUBTRACTIVE, FM and RINGMOD. BRUNO106 panel rebuilt in three rows with shorter sliders and clearer names.
- **v1.45:** row keys sound their row; touching a control lights its gold knobs; SHORTCUT; the kit picker draws the drum machines as their panels.
- **v1.44:** TRIBE, CYC, LXR and GIN panels.

</details>

[Back to top](#readme-top)

## 34. BROOG

A three oscillator monosynth after the 1970s Minimoog Model D. Its sound comes from **CA-72** by Idle Foundry, an open source model of the instrument built from its circuit: every board transcribed into SPICE and simulated, then calibrated against a real Model D. CA-72 fits a light voice to that model, and BROOG runs its laws on the Deluge: the oscillators' waveforms, levels, ranges and FREQUENCY dials, the mixer's loaded volume pots, white and pink noise, the modulation's depths, and the transistor ladder's emphasis, corner, passband, ring and input stage. It plays through the Deluge's envelopes, LFOs, glide, mod matrix and FX.

### Turning it on

- **SHIFT + SYNTH**, then **BROOG**, then **BASS**, **LEAD**, **PAD** or **MISC**, then turn SELECT to play through the presets. See [Synth browser](#13-synth-browser).
- Or press the **SYNTH MODE** pad on any synth (or hold a kit row's audition pad and press it) and choose **BROOG**, after **BRUNO106**. A new BROOG sound starts **mono**, with the Broog filter, envelope 2 as the filter contour, envelope 1 as the loudness contour, and the mod wheel (MIDI CC 1) cabled to its MODULATION wheel. Polyphony is in the sound's VOICE menu, or the VOICE switch on Glass.

### Controls

From v1.78 the pads are in the [Bribesynth pads](#47-bribesynth-pads) layout: oscillators 1, 2 and 3 on OSC1, OSC2 and FM MOD 1, each the same way up (level, tuning or frequency, wave, range), and the modulation on FM MOD 2. Hold **SHIFT** and they pulse purple.

| Control | Display | Pad (SHIFT + pad) | Gold knob | What it does |
|---|---|---|---|---|
| **Osc 1 level**, **Osc 2 level** | **LVL1**, **LVL2** | OSC1, OSC2 row 1 | | Each oscillator's mixer volume, on the Model D's pot law |
| **Pitch** | | OSC1 row 2 | | The Deluge's own transpose |
| **Osc 2 freq** | **FRQ2** | OSC2 row 2 | CUSTOM 2 | Oscillator 2's FREQUENCY dial: about 8.5 semitones each way, in tune at the centre |
| **Osc 1 wave**, **Osc 2 wave** | **WAV1**, **WAV2** | OSC1, OSC2 row 3 | | Triangle, shark tooth, sawtooth, square, wide or narrow rectangle |
| **Osc 1 range**, **Osc 2 range** | **RNG1**, **RNG2** | OSC1, OSC2 row 4 | | **LO** (about seven octaves under 8'), **32**, **16**, **8**, **4**, **2** |
| **Noise level** | **NOIS** | OSC1 row 8 | | The noise's mixer volume |
| **Sync 2>1** | **SYNC** | OSC2 row 8 | | Oscillator 2 hard synced to oscillator 1 (a Bribe mod) |
| **Osc 3 level**, **freq**, **wave**, **range** | **LVL3**, **FRQ3**, **WAV3**, **RNG3** | FM MOD 1 rows 1 to 4 | | Oscillator 3, whose third waveform is a reverse sawtooth |
| **Osc 3 keys** | **KEY3** | FM MOD 1 row 6 | | Off: oscillator 3 stops following the keys, for an LFO (on LO) or a drone, and its FREQ covers its whole range |
| **FM 3>1** | **FM31** | FM MOD 1 row 5 | | Oscillator 3 frequency modulating oscillator 1, linear (a Bribe mod) |
| **Mod amount** | **MAMT** | FM MOD 2 row 1 | CUSTOM 3 | The MODULATION wheel: the mod wheel is cabled to it, so the wheel and this knob add |
| **Slop** | **SLOP** | OSC1 row 6 | | Each oscillator a little off its key and slowly wandering, as real ones are (a Bribe mod) |
| **Mod mix** | **MMIX** | FM MOD 2 row 6 | | MODULATION MIX: oscillator 3 at 0, noise at the top |
| **Noise colour** | **NCOL** | OSC1 row 7 | | **WHIT** or **PINK** |
| **Filter mod** | **FMOD** | FM MOD 2 row 4 | | The modulation moves the cutoff, at audio rate |
| **Osc mod** | **OMOD** | FM MOD 2 row 3 | | The modulation moves the oscillators' pitch |

Every control except the ranges, Osc 3 keys, noise colour, filter mod, osc mod and the decay switch is a Deluge parameter (the waves and sync from v1.78), so it can be parameter locked, automated, MIDI learned and patched from the mod matrix. They're also in the sound menu under **Drum synth** and on BROOG's page of the drum synth pad editor. The Attack and Release gold knobs stay on envelope 1, and Mod rate and Mod depth are the Deluge's vibrato, as on BROPHET and BRUNO106.

### The Broog filter

**Broog** (**BROOG** on the 7-segment display) is an LPF type, after **Bruno106** in every LPF list: synths, kit rows, audio clips and the song. It's the Model D's transistor ladder: four poles with an input stage that compresses and adds a little second harmonic, CA-72's laws for how emphasis builds and where it rings.

- **Resonance** (the Model D's EMPHASIS) rings from about 37 of 50, down to about 80 Hz at the top, and in tune to 3.5 kHz. As it rises the bass drops away, as on the instrument.
- **Morph** is drive: up to 24 dB into the input stage, getting louder as it saturates.
- **Feedback** (the Deluge's voice [feedback](#22-feedback)) feeds the output back into the filter: the Model D's old trick of patching the output into its external input.
- Keyboard tracking is a patch cable from Note to cutoff; Glass's KBD 1 and KBD 2 switches set it as the instrument's do.

### The BROOG panel

Glass lays BROOG out as the instrument, in one wide band: the controllers (glide, mod mix, the wheel, OSC MOD), the oscillator bank with its rows numbered and its switches (SYNC 2>1, FM 3>1, 3 KB CTRL) under them, the mixer with an on / off rocker for each source and the noise's white / pink, the filter in the middle with its contour and the loudness contour under it, the output (volume, delay, reverb, VOICE: mono or poly) and the Bribe mods (drive, slop, feedback, legato). The DECAY rocker makes both contours release at their decay's time, as the instrument's switch does. Black knobs with chrome caps and printed scales, rocker switches, in two looks: **D**, a walnut case with orange and blue rockers, and **V**, a black rack panel with blue backlit scales that light up to each knob's value, red and blue rockers and an LCD. **D | V** in the panel's header picks. The mixer's on / off switches are only on Glass: on the Deluge, a volume of 0 does the same.

### Good to know

- **CPU:** with one oscillator up, about 2% of the Deluge a voice (around 440 ns on LOAD's **VNS**): slightly more than a stock synth with the filter open, less with the resonance up. Noise, sync and the modulation switches add to it.
- Songs and presets save BROOG. Firmware without it loads the sound as a drum synth row it can't play.

[Back to top](#readme-top)

## 35. VOID reverb

A huge delay-reverb, as a fourth reverb model: **REVERB > MODEL > VOID** (**VOID**). Like the other models, it's the one reverb every track sends to. Sixteen delay lines up to a second long run through a scattering stage and three allpass stages, all inside one feedback loop, and one slow LFO moves them. Short times ring metallic, long ones smear into a wash, and with the feedback up it hangs on as a drone.

| Setting | What it does |
|---|---|
| **Time** (**TIME**, the room size) | How long the lines are: 0 to 1 second, 250 ms in the middle. On VOID the room size control is its time. Turned while it rings, what's in it bends in pitch as the lines stretch |
| **Feedback** | How long it rings. Near the top it barely dies away |
| **Damping** | Darkens it on every pass round the loop |
| **Width** | Mono to full stereo |
| **HPF** and **LPF** | Low and high cut on what comes out |
| **Warp** (**WARP**) | Spreads the lines' lengths apart below the time |
| **Density** (**DENS**) | How much the lines feed into each other on each pass |
| **Mod rate** (**MODR**) and **Mod depth** (**MODD**) | The slow LFO that moves the lines: 0.01 to 10 Hz, and how far |

Feedback, Warp, Density, Mod rate and Mod depth only show while VOID is the model. On [Glass](#every-setting-of-the-sound), the reverb's settings and VOID's own sit under every synth and engine panel.

### Good to know

- VOID takes 2.7 MB of the Deluge's sample memory while it's the model, and gives it back when you pick another.
- Songs save VOID and its settings. Firmware without it loads the song on Freeverb.

[Back to top](#readme-top)

## 36. Stutter modes

**STUTTER > MODE** (**MODE**) picks what holding the stutter knob does. **CLASSIC** (**CLAS**) is the Deluge's own repeat. The other three are the micro-loop engine from Seal Microloops, in Seal Eggs, my firmware for the Sealegs: press and hold the stutter knob and it starts recording, building loops out of whatever plays while you hold it, over the sound. Let go and it stops.

| Mode | What it does |
|---|---|
| **OCTAVES** (**OCTV**) | Up to four loops of different lengths, at octave speeds |
| **SHUFFLE** (**SHUF**) | Slices of the last moments replayed in a shuffled step pattern |
| **DRONE** (**DRON**) | Short samples looped until they sustain into a drone, moved by the variation |

- **The stutter knob, while held:** the loop length. It starts at the beat division the knob picks when you press it, as CLASSIC's repeat does: turn right for shorter loops, left for longer, a step for every 8 clicks, from a 16th of a beat up to two beats.
- **VARIATION** (**VARI**): A to D, below.
- **MIX** (**MIX**): 25, where it starts, plays the sound and the loops both at full. Turn up and the sound fades out, until at 50 there are only loops; turn down and the loops fade, to only the sound at 0.
- **DIRECTION:** reversed plays the loops backwards.
- **QUANTIZE:** as for CLASSIC: on, the length the press picks snaps to note values.

| Variation | OCTAVES | SHUFFLE | DRONE |
|---|---|---|---|
| **A** | Normal and double speed | A random filter on each step | The loop length breathes, shrinking and growing back |
| **B** | Normal and half speed | Some steps at half speed, an octave down | A sub-octave drone under a resonant low-pass sweep |
| **C** | All double speed | Overlapping layers, each step swept | Each sample through a resonant band-pass, a new band each time |
| **D** | Half, normal, double and quadruple | Interlocking layers, crushed, with a sub-octave layer | The loop length follows the input: play harder and it shrinks |

A sound that follows the song's stutter (**DIRECTION** on **USE SONG**, where every sound starts) plays the song's mode, so on that sound MODE, VARIATION and MIX set the song's, as its RATE does. Pick a direction of its own to give the sound its own stutter. All of them are on [Glass](#every-setting-of-the-sound) too, under SIDE.

### Good to know

- The micro-loop modes take 1 MB of the Deluge's sample memory from the press, and give it back when you let go.
- Songs and presets save the mode, variation and mix. Firmware without them plays CLASSIC.

[Back to top](#readme-top)

## 37. USB multitrack audio

Plug the Deluge into a computer and it shows up as an audio device next to its MIDI ports, with no driver needed. Record it into your DAW as a stereo mix or track by track, and play audio from the computer through it. Tested on a Mac with Ableton Live.

From v1.77 this is the community firmware's USB audio exactly as merged: the same driver, menus and song format as the community firmware. It runs fully on DMA, with no USB audio interrupts while the Deluge renders.

Pick what the computer gets in **SETTINGS > USB AUDIO > MODE** (**USBA > MODE**), then switch the Deluge off and on again: the computer only finds out what kind of device the Deluge is when it first connects.

| Mode | What the computer gets |
|---|---|
| **STEREO** (**STER**, where it starts) | The main mix as one stereo pair, and one pair back from the computer |
| **MULTITRACK** (**MULT**) | Eight channels from the Deluge (the main mix on 1-2 and three USB buses on 3-4, 5-6 and 7-8) and four back |
| **OFF** | USB MIDI only, as before |

### Sending a track to a USB bus

In MULTITRACK, open the track's menu (**SELECT** on a synth or audio clip; on a kit, turn on **AFFECT ENTIRE** first, since a kit goes out as a whole) and set **USB BUS** (**USBB**) at the end of it:

| USB BUS | Where the track goes |
|---|---|
| **MAIN MIX** (**MIX**, where it starts) | The Deluge's main mix, as usual: its own outputs, and channels 1-2 to the computer |
| **USB 3/4**, **USB 5/6**, **USB 7/8** (**U34**, **U56**, **U78**) | That pair of channels instead, and out of the Deluge's main mix and its own outputs |

- Channels 1-2 are always the main mix: every track left on MAIN MIX, plus the song's effects and master volume.
- Several tracks on one bus mix together there.
- A track on a bus keeps its own volume, pan and effects, but not the song's effects or master volume. Its reverb send stays in the Deluge's reverb, so its reverb arrives on 1-2.
- **One track per channel:** the buses are stereo pairs. Pan a track hard left and it arrives on the bus's left channel alone, hard right on the right, so two mono tracks share a bus and six fit in all.
- The bus belongs to the track, so all its clips share it, and it's saved with the song. In STEREO it's kept but does nothing.
- A track on a bus isn't in resampling or recordings of the Deluge's mix. Stem export includes every track, wherever it's routed.
- MIDI and CV tracks have no USB bus.

### The other settings

In **SETTINGS > USB AUDIO**:

| Setting | What it does |
|---|---|
| **USB SMART MONITOR** (**USBM**) | **ON** mixes the computer's audio straight into the Deluge's outputs, unless an audio clip is monitoring it |
| **OUTPUT** (**USBO**) | What goes out on channels 1-2: the main mix (**MIX**) or the line input as it arrives (**LINE**) |

An audio clip can record or play the computer's audio: **AUDIO SOURCE > USB INPUT** (**USB**) for its channels 1-2, and in MULTITRACK **USB INPUT 3/4** (**USB2**) for the other two.

The computer's own volume control works for the Deluge: the Deluge turns the computer's audio down itself as it arrives. At full volume it's untouched, so turn it all the way up to record from the computer at full level.

### On Glass

[Glass](#27-bribeluge-glass) has a **USB** block at the bottom of the track and song views: the mode, whether the computer is recording the Deluge and whether it's playing into it, a map of the four pairs showing which tracks land on each, and every track's USB bus, which you can tap to change. On firmware before v1.77 it shows the USB status only.

### Songs from earlier versions

- Songs that never routed a track to USB load and sound exactly as before.
- Songs routed on v1.55 to v1.76: a track sent to channels 3-8 (a channel or a pair) opens on the bus that carries them, and so leaves the Deluge's own outputs even if MAIN was on. Anything sent to channels 1-2 stays in the main mix. Save the song and it's in the new format. Opened back on v1.76, the buses are ignored and every track plays in the main mix.
- Audio clips set to the computer's channels 3-4 open on **USB INPUT 3/4**, and songs from sticknobills' USB Audio 1.0 builds open their single-channel USB inputs on the pair that carries them.
- **Gone from v1.76:** SEND and MAIN (a track is on one bus or in the main mix, never both), single-channel sends (pan instead, above) and DELAY COMPENSATION (CMP). The community firmware has none of them.
- Your USB AUDIO settings (MODE, monitoring and OUTPUT) carry over from v1.76.

### Good to know

- MULTITRACK sets aside about 130 KB of the Deluge's fast on-chip memory when the Deluge starts in that mode. STEREO and OFF use none.
- Bribeluge keeps its USB AUDIO settings in a different place in the Deluge's memory from the community firmware's, so they don't carry over if you go back and forth.
- Kits are routed as a whole, not row by row.
- **Windows:** MULTITRACK shows up as an ordinary 8-channel (7.1) input and a 4-channel (quad) output; the channels are really the stereo pairs above. The Windows side hasn't been confirmed on a Windows machine yet: reports welcome in [Issues](https://github.com/thisisbribery/deluge-bribes-v1/issues).
- The full details, including latency and recording from the computer, are on the [USB audio page](https://github.com/thisisbribery/DelugeFirmware/blob/bribes-beta-1.81.7/website/src/content/docs/features/usb_audio.mdx) in the source.

USB audio is the community firmware's, by m-m-adams, merged after v1.3.0 and in Bribeluge ahead of a community release. Its multitrack mode grew out of sticknobills' [USB Multitrack Audio 2.0](https://github.com/sticknobills/DelugeFirmware/releases/tag/USB-Multitrack-Audio). See [Design and credit](#design-and-credit).

[Back to top](#readme-top)

## 38. Boot smiley

A pink acid smiley on the pads. When the Deluge starts, it fades up, holds, and blows apart in pink and purple debris, about a second and a half. As a screensaver, it comes back slow and dim while the Deluge sits stopped: the face forms, explodes, rests in pieces and drifts back together, over and over.

### Using it

- **At boot:** on from the start. To turn it off: **SHIFT + press SELECT** to open Settings, go to **Community Features** (**FEAT**) and set **Boot smiley** (**BOOT**) to **OFF**.
- **As a screensaver:** **SETTINGS > DEFAULTS > SCREENSAVER** (**SAVR**). **MODE** picks what shows, **TIMEOUT** (**TIME**) how many minutes without a touch, 1 to 60 (5 to start).
  - On a 7-segment Deluge the choices are **OFF** and **SMLY**. Any mode but OFF shows the smiley, so it's on after 5 minutes unless you turn it off.
  - On an OLED Deluge **SMILEY** is a fifth mode, after Blank, Starscape and Deluge, which run on the screen as before.
- **Any pad or button** stops it and hands the pads back, as they were. That press goes nowhere else, so waking the Deluge never plays a note or changes anything.

### Good to know

- The screensaver smiley only comes while the Deluge is stopped. Press PLAY and it waits until you stop again.
- It only draws on the pads, over whatever they were showing, so nothing is lost when it stops. The 7-segment display keeps what it shows; an OLED goes blank while the smiley plays.
- Earlier versions had no screensaver on 7-segment Deluges, so the SCREENSAVER menu only shows there from v1.56.

[Back to top](#readme-top)

## 39. LINK

A track's clips share one sound. With LINK on, turning a gold knob, changing a menu value or moving a Glass control in one clip moves the same setting by the same amount in every other clip of the track. Clips that matched stay matched, and clips you've set apart keep their difference. Automation goes across too.

### Turning it on

- **A synth, MIDI, CV or audio track:** in one of its clips, hold **AFFECT ENTIRE** and press **CLIP**. The display shows **LINK** (on) or **UNLK** (off). It's also **Link clips** (**LINK**) in the track's menu.
- **A whole kit:** with AFFECT ENTIRE on, hold it and press CLIP. That links the kit's own settings and every row that follows the kit, which is all of them to start with. It's also **Link clips** in the kit's menu (AFFECT ENTIRE on).
- **One kit row:** with AFFECT ENTIRE off, select the row (press its audition pad), then hold AFFECT ENTIRE and press CLIP.
  - On a linked kit it switches the row between **LINK** and **EXCL**. An excluded row stays its own in each clip, so you can set it differently per clip while the rest of the kit stays linked.
  - On a kit that isn't linked it switches the row between **LINK** and **UNLK**: that row alone is linked.
  - It's also **Link clips** (**LINK**) in the row's menu (hold the audition pad + SELECT): **KIT** (follow the kit), **LINK** or **EXCL**.
  - With no row selected the display shows **ROW**: select one first.
- While what the gold knobs move is linked, the **CLIP** LED dips briefly every couple of seconds.

### What it does

- **Linking makes the clip you're on win.** Its settings and automation go to every other clip of the track, and automation only the other clips had is deleted. That goes for a track, a kit and its rows, or one row moving from EXCL or UNLK to LINK. Unlinking changes nothing.
- **Moves are relative.** A setting at 20 in one clip and 30 in another, turned up 5, ends at 25 and 35.
- **Over automation:** where another clip automates the setting, its whole curve moves by the same amount, held back where it needs to be so no point goes past either end of the range. The shape is never squashed or flattened, and nothing clips.
- **Automation:** recording, drawing, editing or deleting automation on a linked setting gives every other clip the same automation, repeated to fill a longer clip and cut at the end of a shorter one.
- Saved with the song. A row's LINK or EXCL is saved in songs only, not in kit presets. Other firmware ignores it, and the clips play as they were saved.

### Good to know

- Not linked: parameter locks on held notes, [affect all](#11-affect-all) snapshots, MPE expression, and undo and redo (each clip gets its own state back from the undo).
- A knob turned over automation in the clip you're in only lasts to the next automation point, so it isn't passed on.
- Settings that aren't knobs, such as SYNTH MODE and oscillator types, were already the same in every clip of a track, LINK or not.

[Back to top](#readme-top)

## 40. BR-OTT

A compressor that smashes on purpose. BR-OTT is a second MODE for the Deluge's own compressor, so it's on every compressor the Deluge has: a synth, a kit row, a whole kit, an audio clip and the song. It splits the sound into three bands, crushes each one flat on the hits and drags everything quiet back up between them. The sound pumps hard, and tails, room and noise come right up. Nothing about it is subtle.

### Turning it on

- In the compressor's menu, set **Mode** (**MODE**) to **BR-OTT** (**BOTT**). **Classic** (**CLAS**) is the stock compressor.
- Turn **Threshold** up. In BR-OTT it's the amount: at 0 (the default) BR-OTT is off and the sound passes untouched, and all the way up is the full smash. Coming on from 0 fades in over a moment, so it doesn't click.
- On [Glass](#27-bribeluge-glass) the compressor has a block of its own on the SIDE page.

### The controls

- **Threshold:** the amount. Every band's squeeze, lift, makeup and drive grow with it.
- **Ratio:** the upward lift, how hard the quiet parts between hits get dragged up. The menu shows it as **1.00 UP** in the middle (as tuned) and **2.00 UP** at the top. At 0 it only squeezes down.
- **Attack and Release:** at their default positions BR-OTT runs its own fast times, tuned on a Deluge for a fast, aggressive pump: attack 3, 1 and 0.5 ms and release 25, 20 and 15 ms on the low, mid and high bands. Turning the knobs scales them: up for a slower, breathing pump, down for faster still.
- **Blend:** wet and dry. It's mixed inside the bands, so the dry sound and the smashed one never comb against each other.
- **HPF:** does nothing in BR-OTT.

### How it works

- The sound splits at 88 Hz and 2.5 kHz, with crossovers whose bands stay in phase, so they never cancel each other out.
- Each band is squeezed down at an infinite ratio over one threshold, and pulled up hard (up to 30 dB, 60 dB at the top of Ratio) under a higher one. Between the two, a louder input comes out quieter: that's the pump.
- A big makeup, then the track's volume, then up to 18 dB of drive into a soft clip at full scale, for grit.
- Very quiet signal (about 75 dB down) isn't lifted, so a sound that has stopped stays silent.
- Saved with songs and presets. Other firmware ignores it and plays the compressor as Classic.

### Good to know

- It changes the level a lot. Set the track's level by ear after turning it on.
- CPU: about 2.4% for each compressor in BR-OTT, measured on a Deluge with a synth sound, against 1.3% for Classic. Nothing at all while Threshold is at 0.
- The sound comes out one sample late (about 0.02 ms).

[Back to top](#readme-top)

## 41. BRIBERSAW

A hypersaw oscillator. BRIBERSAW stacks up to nine saws in one oscillator, detuned around the note: a little apart they chorus, further apart they become a wall, and at the top of the knob they spread an octave wide. SHAPE turns them from saws into squares and SHIFT syncs every one of them up to three octaves, for the tearing, screaming sound of a hard synced stack. It's an oscillator type, so it goes anywhere a saw would: a synth's oscillator 1 or 2, through the Deluge's filters, envelopes, LFOs and FX. There's a BRIBERSAW synth type with its own presets too.

### Getting it

- **SHIFT + SYNTH**, then **BRIBERSAW**, then **LEAD**, **PAD**, **STAB**, **PLUK**, **BASS** or **MISC**, then turn SELECT to play through the presets. See [Synth browser](#13-synth-browser). Its init synth plays BRIBERSAW on oscillator 1.
- Or on any SUBTRACTIVE or RINGMOD synth, set an oscillator's **Type** to **BriberSaw** (**BSAW**), after **Wavetable**.

### The controls

Three ride on settings the oscillator already has, so they have gold knobs, patch cables, automation and parameter locks like any other:

- **DETUNE** (**DETN**), on the oscillator's **WAVE INDEX** pad: how far apart the saws are. Gentle at first, about half a semitone each side by the middle of the knob, 2 semitones at three quarters and a whole octave at the top.
- **SHAPE** (**SHAP**), on the **PULSE WIDTH** pad: saws to squares. A full square stack is about 5 dB louder.
- **SHIFT** (**SHFT**), on the oscillator's **FEEDBACK** pad: super sync. Every saw restarts with its own detuned copy of the note while running up to three octaves higher, so turning it sweeps the classic sync tear across the whole stack. Patch cables reach it on BRIBERSAW, not only in FM.

And four are settings of the oscillator, in its menu:

- **DENSITY** (**DENS**): how many saws, 1 to 9. The level stays the same whatever the count.
- **WIDTH** (**WIDT**), 0 to 50: pulls the saws apart into two groups, left and right, with the centre saw in the middle. Above 0 the voice goes stereo.
- **SUB** (**SUB**), 0 to 50: a sub an octave under the stack. It isn't synced.
- **SUB SHAPE** (**SUBS**): the sub as a saw or a square.

### Pads

- Hold **SHIFT**: DETUNE, SHAPE and SHIFT are on the oscillator's own WAVE INDEX, PULSE WIDTH and FEEDBACK pads.
- Oscillator 1's SUB, SUB SHAPE, DENSITY and WIDTH are on the bottom four pads of the **FM MOD 1** column, from the bottom up, and oscillator 2's on the **FM MOD 2** column.
- [Pad Guides](#12-pad-guides) pulse all seven **purple** (the stack's four were Bribery pink before v1.78).
- The presets put DETUNE (top) and SHIFT (bottom) on **CUSTOM 3**'s gold knobs, and glide (top) and SHAPE (bottom) on **CUSTOM 2**'s.

### The presets

32 made for this build, in trance and rave territory: hyper leads, big supersaw pads, rave stabs, plucks, basses with a sub under them and a few noises. Their delay and reverb are kept low, so they sit in a track: turn them up to taste.

### The BRIBERSAW panel

[Glass](#27-bribeluge-glass) draws BRIBERSAW as a late night rave flyer: black and magenta under a halftone, a chrome saw blade along the top, the skewed chrome name and the 303's pink acid stamp. A scope draws the stack as the knobs set it: DETUNE fans the saws out, WIDTH pulls them apart, SHAPE squares them, SHIFT syncs them and the sub runs under them in acid yellow.

- **Hyper 1 and Hyper 2:** both oscillators' DETUNE, SHAPE, SHIFT and DENSITY, with oscillator 1's WIDTH, SUB and sub wave, tuning and level, and oscillator 2's on switch.
- **Filter, filter envelope and amp:** cutoff, resonance, drive, envelope amount and HPF, and both envelopes.
- **Motion:** LFO 2 and how far it moves DETUNE.
- **FX and master:** mod FX and depth, delay, time, reverb, level, glide and the voice (auto, poly, mono, legato).

It shows on a SUBTRACTIVE synth with BRIBERSAW on oscillator 1. Every control works both ways, as on the other [engine panels](#33-engine-panels).

### Good to know

- **CPU:** 16 notes of nine saws read 51.7% on my test song, against 48.4% for one stock saw and 64.1% for a stock saw with 8 unison (v1.80). WIDTH and SHIFT add to it.
- When the Deluge runs out of CPU, a BRIBERSAW note that starts then plays three saws for its whole length, before the Deluge starts cutting voices. SHIFT always plays.
- *v1.70 fixed:* under a heavy load (most often on the LEAD presets: nine saws, WIDTH, chords) SHIFT dropped in and out every eighth of a second, so turning it up didn't hold. The CPU fallback switched SHIFT off as the load climbed, and SHIFT itself adds load, so it kept turning itself back on. The knob and Glass showed the right value the whole time.
- Songs and presets save it. Older firmware plays a BRIBERSAW oscillator as a triangle.

[Back to top](#readme-top)

## 42. Scenes

Eight scenes per song, after the Octatrack's. A scene is a set of locks: settings held at a value. Two scenes sit on a fader, **A** on the left and **B** on the right. Slide the fader and every locked setting slides between the two.

### How it works

- With the fader on A, every lock in scene A is in force. On B, every lock in scene B. In between, each setting sits part way.
- A setting only one of the two scenes has locked slides to where the track itself has it. A setting neither has locked is never touched.
- A lock belongs to the **track**, not to a clip. It holds in whichever of the track's clips is playing, and each clip keeps its own value underneath. A lock can also sit on one sound row of a kit, or on the song's own master FX.
- While a scene holds a setting, it beats that setting's automation.

### Turning it on

Hold **AFFECT ENTIRE** and press **SONG**, in song view or in a clip (**SCEN**). The same again turns it off (**OFF**). While scene mode is on:

- **SONG** blinks briefly every couple of seconds, in every view.
- In song view the audition column is the eight scene pads, and the top gold knob is the fader.
- Song view's **AFFECT ENTIRE** is turned on if it was off, and put back after.

### Making a scene

1. Turn scene mode on.
2. In song view, tap a scene pad. It goes on **A** (yellow) and becomes the **focus scene** (**A 1**). **SHIFT** + tap puts a pad on **B** (red).
3. **Hold AFFECT ENTIRE** and change things, in song view (the master FX) or inside any clip: gold knobs, menus, settings on the shortcut pads, learned MIDI knobs, [Glass](#27-bribeluge-glass). While it is held, every change is locked into the focus scene and the track itself stays as it was.
4. Tap the other A or B pad to make it the focus, and build that one.
5. Turn the fader.

The focus scene is the A or B scene you pressed last, wherever the fader is. So you can build B with the fader on A: nothing is heard until you slide across, and the gold knob's lights show the lock you're turning.

Nothing goes into a scene unless you are holding **AFFECT ENTIRE** (or a scene pad). Let go and every knob, menu and pad edits the tracks as usual, so scene mode can stay on all through a set without overwriting anything by accident. A quick tap of **AFFECT ENTIRE** with nothing turned still does its usual job.

**Undo:** each hold that changed a scene is one step. **BACK** undoes it, **SHIFT + BACK** redoes it.

Turn scene mode off and the scenes keep sounding, and the fader stays where you left it.

### The scene pads

| In song view | |
|---|---|
| **Tap a pad** | An A or B pad: makes it the focus. Any other: puts it on A (yellow) and makes it the focus |
| **SHIFT + tap a pad** | Puts it on B (red) and makes it the focus |
| **Turn the top gold knob** | The fader |
| **Hold a pad + turn a knob or change a setting** | Lock into that scene, whichever it is, on the fader or not |
| **Hold a pad + push a gold knob** | Take that lock out (**FREE**) |
| **Hold a pad + a track's mute pad** | Lock that track silent in the scene (**OUT**), so it fades out as the fader comes over. Again lets it back in (**IN**) |
| **Hold a pad + tap another** | Copy the scene there (**COPY**) |
| **Hold a pad + SAVE/DELETE** | Clear the scene (**CLR**). Again brings it back (**UNDO**) |
| **Hold an A or B pad + AFFECT ENTIRE** | Mute that end of the fader (**MUTE** / **UNMU**) |

- The A and B pads show where the fader is: each brightens as the fader comes its way, and is full at its end.
- The focus pad flashes twice every second.
- Scenes with locks that aren't on the fader pulse blue. Empty ones sit dim.
- One scene on both ends shows orange.

### In a clip

- With scene mode on, hold **AFFECT ENTIRE** and every edit locks into the focus scene, as in song view.
- **In a kit** the lock goes where the knobs already point: with a row selected it locks that row (a row's menu too), with the kit's **AFFECT ENTIRE** on it locks the kit FX.
- **Take a lock out:** hold **AFFECT ENTIRE** and push the gold knob (**FREE**). In a menu, hold **AFFECT ENTIRE** and press **SAVE/DELETE** for the setting on screen.
- Let **AFFECT ENTIRE** go without touching anything and it does its usual job.

### Tuning

Transpose locks too. Open it from its shortcut pad, hold **AFFECT ENTIRE** and turn **SELECT**: that scene gets the transpose and the track's own stays put. The fader glides the pitch between them.

- It works on master transpose, each oscillator's transpose and the FM modulators'.
- A scene can move the pitch up to 48 semitones either side of the track's own.
- The [303](#9-303-synth) follows a lock on master transpose.

### With snapshots

An [affect all](#11-affect-all) snapshot (**SHIFT + AFFECT ENTIRE**) comes first. While one is on, the gold knobs are the snapshot's, the fader's knob included. What the snapshot moves is heard on top of the scenes, and comes back off them when it goes back. Holding **AFFECT ENTIRE** or a scene pad still locks into that scene.

### Good to know

- **Not locked:** the arranger, performance view and the automation editor, MPE, and a knob turned while a step is held (a parameter lock, as ever).
- **Choices** (waves, modes, types) can't be locked. With **AFFECT ENTIRE** held they still change the track.
- A scene holds up to 128 locks (**FULL**). **CANT** means the setting can't be locked, and **NONE** that there's no scene on the fader to lock into.
- The fader is on the top gold knob in song view only.
- Loading another preset of the same kind onto a track keeps the track's locks. A kit's row locks go with the old kit.
- Deleting a track or a kit row drops its locks.
- [LINK](#39-link) leaves a lock alone: it already holds in every clip of the track.
- Saved in the song: the scenes, which two are on the fader, the fader's position and scene mode. Saving writes each held setting as the track has it, not as the fader has it now. Other firmware ignores the scenes and plays the tracks as they were.

[Back to top](#readme-top)

## 43. CHIP

A chiptune synth. CHIP is one oscillator that plays the voices of the old 8-bit computer and console sound chips, with the tracker tricks that make them chiptune: arps and drum hits played a frame at a time, and volume that moves in steps. It's an oscillator type, so it goes anywhere a saw would, through the Deluge's filters, envelopes, LFOs and FX, and there's a CHIP synth type with 32 presets. Its own filter mode, CHIP, is in every LPF list.

**Jump to:** [Getting it](#getting-it-1) · [The models](#the-models) · [The controls](#the-controls-1) · [The CHIP filter](#the-chip-filter) · [Pads](#pads-1) · [The CHIP panel](#the-chip-panel) · [Good to know](#good-to-know-29)

### Getting it

- **SHIFT + SYNTH**, then **CHIP**, then **LEAD**, **BASS**, **ARP**, **DRUM** or **MISC**, then turn SELECT to play through the presets. See [Synth browser](#13-synth-browser). Its init synth plays CHIP on oscillator 1.
- Or on any SUBTRACTIVE or RINGMOD synth, set an oscillator's **Type** to **Chip** (**CHIP**), after **BriberSaw**.

### The models

**MODEL** (**MODL**) picks the chip family. Each has its own list of waves, all stepped and low-bit like the real thing:

- **COMBO** (**COMB**), a SID-style chip: triangle, saw, pulse, the combined waves (tri + saw, pulse + tri, pulse + saw, all three), ring mod and noise. The combined waves are the 8580's own, as sampled from a real chip.
- **STEP**, an NES-style chip: the 4-bit stepped triangle, the pulse in three duties, long noise and the short metallic noise.
- **WAVE**, 4-bit 32-step wavetable chips: bite, vox, bell, hollow, organ, sine, half sine and saw, plus metallic and long noise.
- **POLY**, a POKEY-style chip: a square gated by the chip's polynomial counters. Which bits land on each edge depends on the pitch, so the timbre jumps about across the keyboard, as it did on the chip.
- **BUZZ**, an AY-style chip: its envelope run at audio rate as the "buzzer" saw or triangle, the square, the square gating the saw, and noise.

### The controls

Three ride on settings the oscillator already has, so they have gold knobs, patch cables, automation and parameter locks like any other:

- **WAVE**, on the oscillator's **WAVE INDEX** pad: the model's wave.
- **DUTY**, on the **PULSE WIDTH** pad: the pulse's width (on STEP, its three duties).
- **SYNC**, on the oscillator's **FEEDBACK** pad: hard sync, up to three octaves.

And four are settings of the oscillator, in its menu:

- **MACRO** (**MACR**): a frame-rate arp, **OCT**, **5TH**, **POW**, **MAJ**, **MIN**, **SUS**, **MAJ7**, **MIN7** or **DIM**, or a drum macro, **KICK**, **SNAR** or **ZAP**, as a tracker plays them. Hold a note and it steps through the chord one frame at a time.
- **SPEED** (**SPED**), 0 to 50: the frame rate MACRO and VOL STEPS move at, from 6 Hz (an arp you can count) to 400 Hz (a buzzing chord). 25 is 50 Hz, a European tracker's rate. The OLED shows it in Hz.
- **MODEL** (**MODL**): the chip family, above.
- **VOL STEPS** (**VSTP**): the voice's level, envelope and all, moves once a frame in 1.5 dB steps, as a tracker sets it.

### The CHIP filter

LPF MODE **CHIP**, after BROOG in every LPF list, is a 12 dB filter after the SID's. **MORPH** sweeps its mode: low pass, band pass, high pass, then low and high together (a notch), each fading into the next. Resonance runs from flat to a squeal, the cutoff stops near 12 kHz as the chip's did, and loud input or a hot resonance goes gritty instead of ringing clean. It works on any synth, not only CHIP, and every CHIP preset uses it.

### Pads

- Hold **SHIFT**: WAVE, DUTY and SYNC are on the oscillator's own WAVE INDEX, PULSE WIDTH and FEEDBACK pads.
- Oscillator 1's MACRO, SPEED, MODEL and VOL STEPS are on the bottom four pads of the **FM MOD 1** column, from the bottom up, and oscillator 2's on the **FM MOD 2** column.
- [Pad Guides](#12-pad-guides) pulse all of them **purple**, with the oscillator's whole column and the LPF pads.

### The presets

32 made for this build: tracker leads, basses, arps that play chords a frame at a time, drums from the KICK, SNAR and ZAP macros, and a few game noises. Their delay and reverb are kept low, so they sit in a track.

### The CHIP panel

[Glass](#27-bribeluge-glass) draws CHIP as a circuit board, with a pixel screen of the wave as the knobs set it. It has both oscillators' MODEL, WAVE, DUTY, SYNC, MACRO, SPEED (in Hz) and VOL STEPS, the filter with its MODE (LP, BP, HP, notch), both envelopes, FX and the voice. It shows on a SUBTRACTIVE synth with CHIP on oscillator 1. Every control works both ways, as on the other [engine panels](#33-engine-panels).

### Good to know

- **CPU:** 16 CHIP notes read 50.3% on my test song, against 48.4% for a stock saw (v1.80). STEP, POLY and noise are cheapest, and MACRO and VOL STEPS add about 1%.
- Songs and presets save it. Older firmware plays a CHIP oscillator as a triangle and the CHIP filter as its default.

[Back to top](#readme-top)

## 44. BRASH101

A one oscillator monosynth after the SH-101. Only what makes that instrument sound as it does is new: its source mixer, with a sub oscillator locked to the main one, and its filter's resonance. The LFO, the envelopes, the glide and the trigger are the Deluge's own, set up and laid out to work as the 101's panel does, so it costs about as much as a plain Deluge voice.

**Jump to:** [Getting it](#getting-it-2) · [The source mixer](#the-source-mixer) · [The BRASH101 filter](#the-brash101-filter) · [The rest of the 101](#the-rest-of-the-101) · [Pads](#pads-2) · [The BRASH101 panel](#the-brash101-panel) · [Good to know](#good-to-know-30)

### Getting it

- **SHIFT + SYNTH**, then **BRASH101**, then **BASS**, **LEAD**, **PAD** or **MISC**, then turn SELECT to play through the 24 presets. See [Synth browser](#13-synth-browser).
- Or **SYNTH MODE > BRASH101** on any synth. It starts mono, with snappy decay, the BRASH101 filter and envelope 2 cabled to the cutoff.

### The source mixer

One oscillator, four levels, all running off the same phase so nothing drifts apart:

- **PULSE** (**PULS**), its width on **PULSE WIDTH** (**PW**, gold knob Custom 3).
- **SAW**.
- **SUB** (gold knob Custom 2), with **SUB MODE** (**SUBM**, a parameter from v1.78: automate, lock, patch): **1 oct down** (**-1OC**), **2 oct down** (**-2OC**) or **2 oct thin** (**THIN**), a narrow pulse two octaves down.
- **NOISE** (**NOIS**): white noise.

**SLOP** adds a little analog pitch wander. The oscillator keeps running between notes, as the 101's does, so every note starts somewhere different.

### The BRASH101 filter

LPF MODE **BRASH101**, after CHIP in every LPF list, is the [BRUNO106](#26-bruno106) four pole filter with the SH-101's resonance loop: only the fed back signal is clipped, harder, and part of it comes back to the output. Next to BRUNO106 its resonance is gentler at low settings, then climbs fast from about 70% and sings over the note from about 83%, where BRUNO106's stays under the note until the very top. With the resonance up it keeps less bass. **MORPH** is its drive. It works on any synth.

### The rest of the 101

| On the SH-101 | On the Deluge |
|---|---|
| MODULATOR (rate, wave) | LFO 1 |
| VCO MOD | LFO 1 cabled to pitch |
| PWM LFO / MAN / ENV | **PWM SOURCE** (**PWMS**, new in v1.78) on OSC1 row 5 or in the menu: MAN, LFO (LFO 1) or ENV (envelope 2). On LFO and ENV, PULSE WIDTH is how far the sweep goes from square, as on Glass |
| VCF ENV, MOD, KYBD | envelope 2, LFO 1 and the note cabled to the cutoff |
| ENV | envelope 2 |
| VCA ENV / GATE | envelope 1 following envelope 2, or set as a gate |
| PORTAMENTO, TRIG | portamento, MONO / LEGATO |

Glass sets the cables and envelopes for you; on the Deluge they're the usual patch cables and envelope settings.

### Pads

- Hold **SHIFT**: OSC1 holds the pulse level, tune, pulse width, PWM source, slop and noise; OSC2 the saw; **FM MOD 1** the sub level and SUB MODE. See [Bribesynth pads](#47-bribesynth-pads).
- [Pad Guides](#12-pad-guides) pulse them **purple**.

### The presets

24 made for this build: acid and rubber basses, sub and gate basses, leads, two pads, zaps and noise. The bass presets play legato, so overlapping notes glide.

### The BRASH101 panel

[Glass](#27-bribeluge-glass) lays BRASH101 out left to right as the SH-101, in grey, red or blue: CONTROLLER, MODULATOR, VCO, SOURCE MIXER, VCF, VCA, ENV with its graph, the bender, then the Bribe mods (slop, drive, a 101 / 106 filter lever) and the effects (delay, time, feedback, reverb). Its levers drag like a slider that clicks into each position, or tap a position's name. They set the Deluge settings they stand for: **PWM** moves the pulse width slider between the width (MAN) and how far LFO 1 or envelope 2 sweeps it; **VCA GATE** turns the loudness envelope into a gate and **VCA ENV** makes it follow ENV; **PORTA** AUTO and **TRIG** GATE are legato; **RANGE** and **TRANSPOSE** move the pitch in octaves.

### Good to know

- **CPU:** a voice costs about 1.8% of the Deluge (around 370 ns on LOAD's **VNS**), less than a stock synth voice. Each track has its own cost on top. A mono track stays one voice with overlapping notes.
- Songs and presets save it. Older firmware plays a BRASH101 synth as a plain subtractive and the BRASH101 filter as its default.
- After the SH-101; not affiliated with or endorsed by Roland.

[Back to top](#readme-top)

## 45. CHOP

An old-sampler time stretch for samples and audio clips. The Deluge's own stretch hunts for the smoothest place to splice so you don't hear it. CHOP doesn't hide it: it plays a fixed slice of the sample, then jumps back a slice to slow down or skips one to speed up, the way late-80s rack samplers did. Slowed-down loops chatter, sped-up ones stutter, and vocals go grainy and rhythmic.

**Jump to:** [Switching CHOP on](#switching-chop-on) · [Chop length](#chop-length) · [CHOP and the rest](#chop-and-the-rest)

### Switching CHOP on

- On any sample (a kit row or a synth with a sample oscillator), **SHIFT + the PITCH/SPEED pad** (OSC1 column, fourth row from the bottom; OSC2's column for the second sample) and turn: **LINKED**, **INDP**, **CHOP** (**CHOP**).
- CHOP keeps pitch and speed apart, as INDP does. Change **TIME STRETCH** (speed) or transpose the sample and it chops.
- Repeat mode **STRETCH** chops too. Leaving STRETCH turns CHOP off.
- On an **audio clip**, the same pad and the same three settings. Change the tempo and it chops.
- Switch between INDP and CHOP while it plays: the next slice follows, no restart.

### Chop length

- **Press the PITCH/SPEED pad a second time** on a CHOP sample or audio clip: **Chop length** (**CHOP**), 8 to 50 ms, 24 ms to start. The pad blinks yellow while it's open.
- 8 ms chatters and buzzes, 50 ms smears and stutters in bigger pieces.
- It's a parameter: it records as automation, and on synths and kit rows you can learn it to a gold knob. One chop length per sound, shared by both samples.
- On LINKED or INDP the second press does nothing new. Bitcrush, decimation and the CRUSH knob are untouched.

### CHOP and the rest

- **CPU:** measured on the Deluge, the same as INDP stretch or a little less: 16 stretching kit rows read 68% on CHOP against 70.5% on the Deluge's own stretch. The 8 ms setting costs the most and is still under it.
- Tempo-stretched audio clips that loop get a softer version of the chop than one-shot samples and kit rows.
- Songs and presets save CHOP only when it's on and the chop length only when you've moved it, so older songs load and sound the same. Older firmware plays a CHOP sample as INDP.
- After the time stretch in alphaminus's [DelugeFirmwareAkaiStyle](https://github.com/alphaminus/DelugeFirmwareAkaiStyle) fork. Not affiliated with or endorsed by Akai Professional.

[Back to top](#readme-top)

## 46. AUTOSLICE

Slice a sample into even pieces inside one kit row and pick which piece each step plays, without stopping and without the slicer's save step. Record a loop into a row, slice it, and start rearranging it straight away. Nothing is cut or written to the card: the row still holds the one sample, and the gold knobs pick, move and pitch its slices.

**Jump to:** [Slicing a row](#slicing-a-row) · [The three knobs](#the-three-knobs) · [Reslicing](#reslicing) · [AUTOSLICE and the rest](#autoslice-and-the-rest)

### Slicing a row

- On a kit row with a sample (or a synth whose OSC1 is a sample), **SHIFT + the pulse width pad** (OSC1 column, fourth row from the bottom) opens start offset, as before. **Press the pad again** for **SLICES** (**SLCS**). The pad blinks yellow.
- Turn SELECT to pick the number: OFF, then 16 on the first click, then anything from 2 to 64. Nothing changes until you **press SELECT**, which slices the row and shows the number. BACK leaves it as it was.
- On an OLED Deluge with Horizontal Menus on, SLICES sits on the OSC1 page and works the same way: turn, then press SELECT (fixed in v1.79).
- The slices split the part of the sample between its start and end markers. Each slice plays to its own end; in CUT mode a short note ends it sooner. New steps on a sliced row are one slice long.

### The three knobs

On a sliced row the last two gold knob modes change jobs:

- **CUSTOM 2 = SLICE** (upper knob, last mod button): one slice per click (**S 5**, OLED **Slice 5/16**).
  - **Hold a step and turn** to lock that step to a slice. Each click plays the new slice.
  - **Hold the row's pad and turn** to play through the slices by hand.
  - With nothing held it sets the row's slice for every step without a lock.
- **CUSTOM 3 = SLICE START** (lower knob, last mod button): moves the start of a slice, and every step on that slice hears it, so a late hit gets fixed once. Hold a step (or the row's pad) to pick the slice. 1 ms a click turned slowly, 5 ms turned briskly, 20 ms spun fast, up to a whole slice either way (**+12**, **+1.25** past a second; OLED **Slice 5: +12ms**).
- **CUSTOM 1 = PITCH** (lower knob, the mod button before): one semitone a click, up to two octaves either way (**+3**). Hold a step for a pitch lock. A synth gets portamento back on this knob when slicing goes off.

### Reslicing

- Open SLICES again and pick another number at any time, even while playing. Locks are kept as a place in the sample, not a slice number, so a step on slice 9 of 16 plays slice 5 of 8: the same audio.
- A new number puts every slice start back where it was (CUSTOM 3 moves were made for the old slices). So does loading a different file into the row.
- **OFF** puts the row back to a plain sample: CUSTOM 2 goes back to decimation and CUSTOM 3 to bitcrush, and locked steps play from their start offset.

### AUTOSLICE and the rest

- **CPU:** measured on the Deluge, a sliced row costs the same as a plain sample row: one row read 29.8% against 29.6%, eight rows 50.5% against 49.9%, and a busy mixed song 70.8% against 73.2%. The slice is worked out once when each note starts.
- Every slice's start is kept loaded so any slice starts straight away, even on a long file.
- Slice and pitch locks are ordinary automation, so snapshots, scenes and LINK capture them. Slice start moves belong to the row, like its markers: they aren't in undo, snapshots or scenes.
- STRETCH repeat mode ignores slicing. CHOP works on a sliced row: each slice chops from its own start.
- Songs and presets save the slice count and slice starts only when used, so older songs load and sound the same. Older firmware plays a sliced row's whole sample.
- **Glass** (v1.76): the gold knobs read **Slice of 16** with the slice you're on, **Slice 5 start ms** with that slice's move, and **Pitch (semitones)**. Drag them on the tablet and they move whole slices, milliseconds and semitones, as the knobs on the Deluge do.
- Includes two community firmware fixes to the kit slicer by gismya ([#5452](https://github.com/SynthstromAudible/DelugeFirmware/pull/5452), [#5454](https://github.com/SynthstromAudible/DelugeFirmware/pull/5454)).

[Back to top](#readme-top)

## 47. Bribesynth pads

From v1.78 every Bribe synth follows one pad layout, and every control it has is on the Deluge as well as on [Glass](#27-bribeluge-glass). The stock synth types (SUBT, FM, WAVE, RING, DX7) are unchanged.

**Jump to:** [The layout](#the-layout) · [Switches you can automate](#switches-you-can-automate) · [PWM source](#pwm-source) · [The pad editor](#the-pad-editor) · [Old songs](#old-songs)

### The layout

- A synth's own controls sit on pad columns 3 to 6 (OSC1, OSC2, FM MOD 1, FM MOD 2): the engine on columns 3 and 4, extras on 5 and 6.
- Row 2 is always the oscillator's tuning (transpose, or osc B / osc 2 / osc 3 frequency).
- Every other pad is the stock shortcut: envelopes, LFOs, filters, FX, all as on any synth. No second presses, no pads taken from other columns.
- Anything without a pad is in the sound menu under **Drum synth** and on the synth's Glass panel.
- [Pad Guides](#12-pad-guides) pulse the pads in one purple. Rows count from the bottom.

| Synth | Column 3 (OSC1) | Column 4 (OSC2) | Column 5 (FM MOD 1) | Column 6 (FM MOD 2) |
|---|---|---|---|---|
| [BRINGS](#21-bribering-mode) | Volume, Transpose, Model, Structure, Position, Damping, Brightness, Bow | row 3 Poly, row 6 Drive | | |
| [BROPHET](#24-brophet) | Mix A, Transpose, Wave A, PW A, -, Analog, -, Noise | Mix B, Freq B, Wave B, PW B, Fine B, Low B, Keys B, Sync | PM env, PM osc B, PM dest | |
| [BRUNO106](#26-bruno106) | Volume, Transpose, Pulse, PW, PWM source, Slop, -, Noise | Sub, -, Saw, -, -, HPF | | |
| [BROOG](#34-broog) | Mix 1, Transpose, Wave 1, Range 1, -, Slop, Pink, Noise | Mix 2, Freq 2, Wave 2, Range 2, -, -, -, Sync | Mix 3, Freq 3, Wave 3, Range 3, FM 3>1, Osc 3 keys | Mod amount, -, Osc mod, Filter mod, Decay switch, Mod mix |
| [BRASH101](#44-brash101) | Pulse, Transpose, -, PW, PWM source, Slop, -, Noise | Saw | Sub, -, Sub mode | |
| [303](#9-303-synth) | Accent, -, Wave, Env mod, Slide | Acc decay, -, Filter, Filter FM, Soft atk, Tracking | Clipper, -, Acc sweep, Hi reso, Range, Sweep | |
| [BRIBERSAW](#41-bribersaw) | the stock osc pads: DETUNE on wave index, SHAPE on pulse width, SHIFT on feedback | the same for osc 2 | osc 1: Sub, Sub shape, Density, Width | osc 2: the same |
| [CHIP](#43-chip) | the stock osc pads: WAVE, DUTY, SYNC | the same for osc 2 | osc 1: Macro, Speed, Model, Vol steps | osc 2: the same |

On the 303, cutoff and resonance stay on the stock LPF pads, and three stock pads drive its own knobs: the amp envelope's DECAY is Amp decay, the filter envelope's DECAY is Decay, and LPF DRIVE is Drive. BRUNO CHORUS is a MOD FX type, so it has no pads: its mode, rate and depth are in the MOD FX menu.

### Switches you can automate

These engine switches are Deluge parameters from v1.78: automate them, lock them to a step, patch a cable to them, and snapshots, scenes and LINK take them in.

- BROPHET: Wave A, Wave B, Sync.
- BRUNO106: Pulse, Saw, HPF.
- BROOG: Waves 1 to 3, Sync.
- BRASH101: Sub mode.

A switch changed in the middle of a note can click, as on the real thing. The other choices stay settings of the sound: PWM source, BROPHET Low B, Keys B and PM dest, BROOG's ranges, Osc 3 keys, Osc mod, Filter mod, Pink and Decay switch, BRINGS Model and Poly, the 303's switches, BRIBERSAW's Sub, Width and Density, and CHIP's Macro and Speed.

### PWM source

**PWM SOURCE** (**PWMS**) on BRUNO106 (**MAN**, **LFO**) and BRASH101 (**MAN**, **LFO**, **ENV**), on OSC1 row 5 and in the menu.

- **MAN:** the PW control is the pulse width.
- **LFO:** LFO 1 sweeps the width, and PW sets how far from square it goes.
- **ENV:** envelope 2 does the same, once per note.

It sets the same patch cables as the PWM lever on the Glass panel, so the two always agree.

### The pad editor

The **Drum synth** item's pad editor shows each synth's engine controls only, in the same order as its Glass panel, with the switches as columns you can tap through.

### Old songs

Songs and presets from before v1.78 load and sound the same: each switch plays what was saved until you move it. Nothing new is saved unless you change it.

[Back to top](#readme-top)

## 48. FM-1 satellite

An M-VAVE FM-1 running my BribeFM1 firmware plays synth and kit tracks for the Deluge. The Deluge sends the notes and settings over USB, the FM-1 makes the sound and sends it back into the Deluge's mix. They're ordinary Deluge tracks: pads, shortcuts, gold knobs, automation and songs all work as usual.

**Jump to:** [Setting it up](#setting-up-the-satellite) · [What goes across](#what-goes-across) · [When it's full](#when-its-full) · [Timing](#satellite-timing) · [Its screen](#the-fm-1s-screen)

The FM-1 firmware and the installer are at [thisisbribery.com/bribeluge/fm1](https://www.thisisbribery.com/bribeluge/fm1/), which can also put M-VAVE's own firmware back. While BribeFM1 is on, the FM-1 is a satellite only. The two have the same number: BribeFM1 beta 1.81.7 goes with Bribeluge beta 1.81.7. BribeFM1 1.81.7 is the same file as 1.81.6 with the new number, so if you already have 1.81.6 there's nothing to install. Both play tracks with [PALM](#49-palm) on. If you have 1.81.2 to 1.81.5 on your FM-1 everything still works, but a track with PALM on plays on the Deluge until you update it. An FM-1 that's too old to talk to shows **OLD**, and the Deluge plays everything itself.

### Setting up the satellite

1. **SHIFT + press SELECT** to open Settings, go to **Community Features** (**FEAT**) and turn **FM-1 satellite** (**SATL**) on. It's off by default, and while it's off none of the settings below are there.
2. With the Deluge off, connect its USB port to the FM-1, then turn it on.
3. Open a synth or kit track's clip, press **SELECT**, turn right to **Satellite** (**SATL**), just after **Master**, and turn it on. A kit has one switch for the whole kit.
4. If you like, pick where it comes out in **Satellite out** (**OUT**), right after it:

| Satellite out | 7SEG | Where the track comes out |
| --- | --- | --- |
| Main outs | **MAIN** | The Deluge's outputs, in the mix as usual |
| FM-1 stereo | **3-4** | The FM-1's output, in stereo |
| FM-1 out 3 | **OUT3** | The left side of the FM-1's output |
| FM-1 out 4 | **OUT4** | The right side of the FM-1's output |

Both are saved with the song. Without an FM-1, the song plays on the Deluge.

### What goes across

- **Synths:** Subtractive, FM, Ring mod, DX7, 303, 303 V2, BRINGS (without unison), BROPHET, BRUNO106, BROOG, BRASH101, BRIBERSAW and CHIP.
- **Drum engines:** TRIBE, LXR, Cyc, GIN, ULTRAKIK, DXIA and DIIA.
- **On kit rows:** every drum engine, plus Subtractive, FM, Ring mod, DX7, BRIBERSAW and CHIP. The 303, BRINGS, BROPHET, BRUNO106, BROOG and BRASH101 only go across as synth tracks, and a row with its own mod effect, delay, arpeggiator or unison stays on the Deluge.
- **Of each sound:** oscillators, envelopes, most LFOs, filters, saturation, PALM, crush, bass and treble, and the compressor.
- **What stays on the Deluge:** samples, wavetables and audio inputs. So do delay, reverb, mod FX and stutter: they work on satellite tracks as usual, but not on tracks sent to the FM-1's own output. The compressor stays too on a track with mod FX or delay, as it comes after them.

How much CPU comes back depends on the song. One of my test songs goes from 85% to 44% with the FM-1 plugged in.

### When it's full

There's no set number of tracks. The FM-1 has 30 synth voices, fewer for the heavier synths, plus kit rows, about 40 voices in all. **FULL** means a track didn't fit, and it plays on the Deluge. If the FM-1's CPU gets too busy, it hands effects back to the Deluge first, then lets the oldest notes go. Pull the cable and its notes stop, and the next ones play on the Deluge.

### Satellite timing

The trip there and back takes about 11 ms. Sequenced notes are sent early to make up for it, so they're in time, and playback starts about 11 ms after you press **PLAY**. These can't be sent early and sound about 11 ms late:

- notes you play by hand, arpeggios, and notes with a probability
- clips playing in reverse or ping-pong, and kit rows with automated volume, pan or reverb
- everything on the FM-1 while the Deluge follows an external clock

### The FM-1's screen

- **HOME**: how busy it is. At 100 it starts letting notes go.
- **SEL**: the tracks it's playing.
- **GLO**: the Deluge's screen as an OLED shows it, on 7-segment Deluges too.

### Good to know

- The FM-1 takes the Deluge's USB port, so there's no Glass or USB audio at the same time.
- I've tested it on one FM-1 and one 7-segment Deluge.

[Back to top](#readme-top)

## 49. PALM

A palm mute for your synths. One control, 0 to 50, makes each note shorter and darker, like resting the side of your hand on the strings. It works on any synth track, the [303](#9-303-synth) and [303 V2](#303-v2) included, and it's off until you turn it on.

**Jump to:** [Turning it on](#turning-palm-on) · [Playing it](#playing-it) · [On a 303](#on-a-303) · [Good to know](#palm-good-to-know)

<a id="turning-palm-on"></a>

### Turning it on

1. Hold **SHIFT** and press the **LPF DRIVE** pad (**LPF MORPH**), just above ENV1 ATTACK. That's the drive, as always.
2. Press it again: **PALM** (**PALM**), which says **OFF**.
3. Turn **SELECT** left. It's on.

| Setting | What it does |
|---|---|
| **OFF** | The patch as it is |
| **50** | On, and still the patch as it is |
| **49 to 0** | Muted: lower is shorter and darker |

To put it on a gold knob, hold **LEARN** and turn the knob while you're on the PALM screen. That switches it on too.

### Playing it

- **Ride it:** on a gold knob it goes from open and ringing to tight.
- **Chug:** hold a step and turn the knob to mute that step and leave the rest open.
- **The knob wakes it:** with PALM **OFF**, turning its gold knob down, or locking a step, switches it back on.
- **OFF is a bypass:** automation you've recorded stays in the clip and comes back when you turn it on.

The switch is saved with the sound and the amount with each clip. Automation, parameter locks, [snapshots](#11-affect-all), [scenes](#42-scenes) and [LINK](#39-link) all take the amount.

### On a 303

- **Accents poke through.** The palm is lighter on accented notes, and the **Accent** knob sets how much.
- **Slides sound again.** A slide lifts the palm, so the note is there even after a hard mute, and it rings longer than a picked one.
- **The squelch stays.** Cutoff, Env mod and the decays stay where you set them.
- **Drive comes after it,** so mutes last longer with Drive up high.

<a id="palm-good-to-know"></a>

### Good to know

- **CPU:** nothing while it's off. On, it costs 1 to 2% of my Deluge per synth track and 0.7 to 1% per 303. Hard mutes on fast chords give back much more than that, as the notes end sooner: one riff went from 64% to 36%.
- Any setting below 50 means a held note ends, so a drone runs out.
- On a clean patch with the LPF open, a new note briefly brightens older ones that are still ringing. They share one filter, which is what keeps it cheap.
- Undo brings the amount back but leaves PALM on at 50, which sounds the same as **OFF**.
- Kits don't have it. On [Glass](#27-bribeluge-glass) it's in the menu, with no control of its own yet.
- The [FM-1](#48-fm-1-satellite) plays it too, from BribeFM1 beta 1.81.6, for under 1% of its CPU a track. With an older one, a satellite track with PALM on plays on the Deluge until you turn it off.
- Firmware without PALM plays the sound open, and drops PALM if you save there.

[Back to top](#readme-top)


## Quick reference

| Control | What it does |
|---|---|
| **SHIFT + turn TEMPO** | Swing amount (Classic) or level 0 to 6 (Stumble). The display stays up while SHIFT is held. |
| **SHIFT + push and turn TEMPO** | Step through the Stumble swing styles: HOPP, DEEP, SQEZ, FOLD (Stumble on) |
| **SHIFT + click TEMPO** | Clear tempo automation, on release |
| **SYNC SCALING** | Kit pattern mode on/off (with Sync Scaling Action set to Kit pattern mode) |
| **Hold a row's audition pad + turn SELECT** | Step that row through its saved patterns (kit pattern mode) |
| **Turn SELECT, then press SELECT** | Pick a pattern bank, then load it into all six rows (kit pattern mode) |
| **Hold a row's audition pad + SAVE** | Save that row's pattern over its slot (kit pattern mode) |
| **TAP** | Play a fill (with Tap Tempo Action set to Autofill). Hold for a longer fill. |
| **Hold TAP + turn TEMPO** | Pick the fill: Ghost, Drive, Build, Climb, Stutter (Autofill) |
| **SHIFT + TAP** | Metronome on/off |
| **SETTINGS > USB AUDIO > MODE** | **STEREO**, **MULTITRACK** or **OFF**, from the next time the Deluge is switched on (USB multitrack audio) |
| **SELECT on a track > USB BUS** | MULTITRACK only: **MIX**, **U34**, **U56** or **U78**. On a kit, turn on AFFECT ENTIRE first (USB multitrack audio) |
| **Hold a note + turn the up/down knob** | Shift the note's octave, up to 4 either way (Mono sequencer) |
| **Hold a note + press and turn the up/down knob** | Ratchet the note (note repeat), as normal (Mono sequencer) |
| **Hold a note + click the up/down knob** | Slide on or off for that step (Mono sequencer) |
| **Hold a note + click the left/right knob** | Accent on or off for that step (Mono sequencer) |
| **Hold a row's audition pad + turn the lower gold knob** | Set that row's voltage (Mono sequencer, CV CUSTOM) |
| **RECORD while playing** | Start recording an empty playing clip with no loop limit (Endless Record on) |
| **RECORD again** | Stop recording at the next bar. RECORD blinks until then; press it again to keep going (Endless Record on) |
| **FX > DISTORTION > CTYP** | How Bitcrush and Decimation sound: **HARD**, **VINT**, **ULAW**, **JITR**, **DECY** or **CLAS** (Crush types) |
| **SELECT in song view > MASTER > MASTER CLIP** | Clip or limit the song's output: **SOFT**, **TANH**, **HARD**, **TAPE**, **FOLD** or **LIMT**, with **CLIP DRIVE** and **CEILING** (Master clip) |
| **MOD FX > SHIFT** | Three-band frequency shifter: Depth is the amount, Rate the glide, Feedback, Offset morphs between two sets of shifts (SHIFT) |
| **SHIFT + KIT** | New kit: choose **Kit** (samples), **Cycles**, **LXR**, **GIN** or **TRIBE** (eight rows each; on one of them, picking another swaps it in place, row for row, keeping rows you added above or below), or **ULTRAKIK** or **XIA** on the selected row only |
| **SHIFT + KIT on an LXR, Cycles, GIN or TRIBE kit** | Kit presets: turn SELECT to play each preset on the kit's rows, SELECT to keep, BACK to go back (Drum synth) |
| **Turn SELECT on an LXR, Cycles, GIN or TRIBE kit** | Step to the kit's next or previous preset and keep it (Instrument Picker) |
| **Tap an empty audition pad on an LXR, Cycles, GIN or TRIBE kit** | Add a row there and open SYNTH MODE to choose its sound (Drum synth) |
| **Hold a row's audition pad + SYNTH MODE pad** | Put the row on any drum synth engine or variant, or back to **Sample**. On a drum synth row the OSC1 TYPE pad opens the same list |
| **SHIFT + a MOD1 / MOD2 pad on a drum synth row** | That engine's setting: MOD1 from the bottom is Decay, Drive, Pitch, Pitch env amount, Pitch env speed, Character A, Character B, Extra 1; MOD2 holds Extras 2 to 9 (Drum synth) |
| **Attack / Release gold knobs** | Drive / Decay (drum synth rows and the 303) |
| **Mod rate / Mod depth gold knobs** | Pitch envelope speed / amount: Contour / Sweep on the Cyc engines, the filter envelope's Decay / Env mod on the 303, vibrato on BROPHET, BRUNO106 and BROOG |
| **CUSTOM 2 / CUSTOM 3 gold knobs** | Character A / B: Color / Shape on the Cyc engines, Mix / Noise freq on GIN, Filter FM / Saw-square on the 303, Osc 2 freq / Mod amount on BROOG. Hold a step and turn to parameter lock |
| **Hold SHIFT on a drum synth** | Its setting pads pulse pink, and stay lit while you edit one; purple on BRINGS, BROPHET, BRUNO106 and BROOG. Shows with the Shortcut Overlay on or off (Pad Guides) |
| **Hold a gold knob button** | Its two settings' pads flash: red for the top knob, yellow for the bottom (Pad Guides) |
| **SHIFT + a shortcut pad** | If the setting is on a gold knob, that knob's button LED blinks (Pad Guides) |
| **Hold SHIFT + hold a shortcut pad** | The 7-segment display scrolls that setting's full name; let go to see its value (Pad names) |
| **SHIFT + OSC1 WAVE INDEX pad on an ULTRAKIK row, turn SELECT** | Play through ULTRAKIK's sixteen presets, each loading as you turn (**KPRE**) (ULTRAKIK) |
| **SHIFT + OSC1 PULSE WIDTH / RETRIGGER / FEEDBACK pad on an ULTRAKIK row** | Body wave / Snap / Drive type (ULTRAKIK) |
| **SHIFT + SYNTH** | Synth browser: pick a type (**SUBT**, **FM**, **WAVE**, **RING**, **BRINGS**, **DX7**, **BROPHET**, **BRUNO106**, **303 V2**, **303**, **INIT**), then a category (**INIT** first keeps the type's init), then turn SELECT to play through its presets. The audition pads play the type's init (or your own patch) the whole way. SHIFT + SYNTH again moves on, BACK goes up a level (Synth browser) |
| **SETTINGS > DEFAULTS > UI > CLIP TYPE > KIT / SYNT** | The kit and synth new tracks start as (Instrument Picker) |
| **Drum synth setting open + a mod source pad** | Patch that source (LFO, envelope, velocity, random...) to the setting (Drum synth) |
| **SHIFT + the pad below FOLD** | **Feedback** (**FDBK**): the voice's filter output fed back into its input (Feedback) |
| **CUSTOM 2 / CUSTOM 3 gold knobs on a WAVE preset** | Wavetable position / LFO 1's sweep of it (Synth browser) |
| **SHIFT + SATURATION pad** | Saturation drive, 0 to 50. Press BACK, then turn SELECT to reach **Type** |
| **SHIFT + SATURATION pad, then hold LEARN and turn a gold knob** | Put saturation drive on that gold knob, in the context its button has selected (Saturation) |
| **SHIFT + OSC1 / OSC2 PULSE WIDTH pad** | Sample start offset, when that oscillator plays a sample |
| **Automation view: OSC1 / OSC2 PULSE WIDTH pad** | Draw the start offset step by step, when that oscillator plays a sample |
| **SYNTH MODE pad, choose 303** | Turn a synth into the 303 (303 synth) |
| **SYNTH MODE pad, choose 303 V2** | The 303's second voice, one click left of it. Knobs and notes stay (303 synth) |
| **SYNTH MODE pad, choose BMOD, BSYM, BSTR, BFM or BCHD** | Turn a synth or kit row into BRIBERING MODE on that model (BRIBERING MODE) |
| **SYNTH MODE pad, choose BROPHET** | Turn a synth or kit row into BROPHET (BROPHET) |
| **SHIFT + an OSC1, OSC2 or FM MOD pad on BRINGS, BROPHET or BRUNO106** | That engine's setting, by the pad's own label: levels on LEVEL, pitch on TRANSPOSE, waves on TYPE |
| **LPF MODE: Brophet** | Pro-53's filter on any synth, kit row, audio clip or the song. LPF MORPH is its drive (BROPHET) |
| **SYNTH MODE pad, choose BRUNO106** | Turn a synth or kit row into BRUNO106 (BRUNO106) |
| **LPF MODE: Bruno106** | The Juno-106's IR3109 filter on any synth, kit row, audio clip or the song. LPF MORPH is its drive (BRUNO106) |
| **SHIFT + FM MOD 1 LEVEL pad on BRUNO106** | **HPF**: **BOST**, **FLAT**, **236** or **754** (BRUNO106) |
| **SHIFT + FM MOD 1 TRANSPOSE pad on BRUNO106** | BRUNO CHORUS on or off, flipping with each press (BRUNO106) |
| **MOD FX > TYPE > BRUNO CHORUS** | The Juno's chorus on any track; **Chorus mode** (**CMOD**: **I**, **II**, **I-II**) appears below it (BRUNO106) |
| **Cutoff/Res and Attack/Release gold knobs** | Cutoff / Resonance and Drive / Amp decay (303 synth) |
| **SHIFT + LPF MORPH pad, press again** | **PALM**: a palm mute for synths, **OFF** or 0 to 50. Hold LEARN and turn a gold knob to map it (PALM) |
| **SHIFT + LPF MODE pad on a 303** | The 303's filter: **303**, **LP18** or **DIRT** (303 synth) |
| **SHIFT + LPF MORPH / ENV1 DECAY / ENV2 DECAY pad on a 303** | Drive / Amp decay / Decay (303 synth) |
| **SHIFT + OSC2 column, NOISE, OSC SYNC or OSC1 TYPE pad on a 303** | Shikaka Piranha: Acc decay, Soft atk, Tracking, Filter FM, Clipper, Sweep, Acc sweep, Hi reso, Range (303 synth) |
| **Audition pad + SELECT > GATE** | That kit row's gate output: off or 1 to 4 (Gate out) |
| **Kit menu (AFFECT ENTIRE on) > Gate out** | Rows 1 to 4 play out of gate outputs 1 to 4, one kit at a time (Gate out) |
| **Audition pad + SELECT > MIDI** | That kit row's MIDI out: channel and note, sent as the row plays, gate or not (Gate out) |
| **SHIFT + MIDI** | **MIDI** track, **MKIT** or **LOOP**, then for MKIT the layout: **1CH**, **16CH** or **BLNK**. SHIFT + MIDI again moves on, SELECT or MIDI picks (MIDI kits) |
| **MIDI track menu > ECHO** | **ON**, **OFF** or **REC**: whether what you play into the track goes back out (MIDI loop tracks) |
| **Hold a MIDI row's audition pad + SELECT** | That row's **CHAN** and **NOTE**, first in the note row editor (MIDI kits) |
| **Hold a MIDI row's audition pad + turn a gold knob** | Change that row's channel or note |
| **CV track on BOTH > CV 2 Source > LOCK** | The gold knobs set CV 2 in semitones, 12 to an octave. Hold a step and turn to lock it (CV2 lock) |
| **SETTINGS > Community Features > Elektron P-locks** | Parameter locks stay on their own step (**ELEK**) |
| **SETTINGS > Community Features > Boot smiley** | The pad smiley at boot, **ON** or **OFF** (**BOOT**) |
| **SETTINGS > DEFAULTS > SCREENSAVER** | **MODE** (**OFF** or **SMLY** on 7SEG) and **TIMEOUT** in minutes: the smiley on the pads while stopped (Boot smiley) |
| **SETTINGS > Community Features > FM-1 satellite** | An FM-1 on USB can play tracks for the Deluge, **ON** or **OFF** (**SATL**) |
| Sound menu > **Satellite** / **Satellite out** | The FM-1 plays this track (**SATL**), and where it comes out (**OUT**) |
| **SETTINGS > Community Features > 7SEG text** | **7SEG**: four letter names. **SCROLL**: the four letter name flashes three times, then the full name scrolls (**TEXT**) |
| **In song view or the arranger: hold LEVEL/PAN + press KEYBOARD** | Open the mixer on Glass, or go back to the song (Glass) |
| **In a kit clip: hold LEVEL/PAN + press KEYBOARD** | Kit mixer: each row's pads show and set its level, left at the bottom of the knob, right at the top. The same again goes back to the steps (Kit mixer) |
| **SHIFT + turn the delay Amount gold knob** | Delay feedback, 0 to 50. The knob on its own still sets the delay amount (Delay feedback and tone) |
| **SHIFT + turn the delay Rate gold knob** | Delay tone: lowpass to the left, flat in the middle, highpass to the right (Delay feedback and tone) |
| **SHIFT + PAN pad, press again** | **Pan spread**: each poly note gets its own place in the stereo field. The pad blinks yellow; SELECT goes on to **Spread mode**: **ALT**, **KEY**, **RAND** or **PING** (Pan spread) |
| **SHIFT + delay AMOUNT pad, press again** | Delay feedback. The pad blinks yellow; press again to go back to Amount (Delay feedback and tone) |
| **SHIFT + delay RATE pad, press again** | Delay tone. The pad blinks yellow; press again to go back to Rate (Delay feedback and tone) |
| **SHIFT + AFFECT ENTIRE in a clip** | Snapshot that track (**SNAP**). On a kit (**ALL**) every knob also moves all its sound rows at once. AFFECT ENTIRE flashes (Affect all) |
| **SHIFT + AFFECT ENTIRE in song view or the arranger** | Snapshot the whole song (**SONG**): a gold knob moves that control on every track together (Affect all) |
| **AFFECT ENTIRE during a kit's snapshot** | Swap between All voices (ALL) and the kit's FX (FX), keeping the snapshot (Affect all) |
| **SHIFT + AFFECT ENTIRE again** | Put the snapshot back where a launch would land, or straight away when stopped. AFFECT ENTIRE flashes twice as fast until then (Affect all) |
| **Hold AFFECT ENTIRE + press CLIP** | LINK on or off for the track's clips (**LINK** / **UNLK**). On a kit: with AFFECT ENTIRE on, the whole kit; with it off, the selected row, **LINK** / **EXCL** on a linked kit, **LINK** / **UNLK** otherwise (LINK) |
| **Hold AFFECT ENTIRE + press SONG** | Scene mode on or off (**SCEN** / **OFF**). On: hold AFFECT ENTIRE and edits lock into the focus scene, and SONG blinks (Scenes) |
| **Tap a scene pad** (song view, scene mode) | Puts the scene on A and makes it the focus. **SHIFT** + tap: on B. An A or B pad: just the focus (Scenes) |
| **Top gold knob** (song view, scene mode) | The fader between scene A and scene B (Scenes) |
| **Hold a scene pad + push a gold knob** | Take that lock out of the scene (**FREE**). In a clip: hold AFFECT ENTIRE + push the knob (Scenes) |
| **Hold a scene pad + a track's mute pad** | Lock that track silent in the scene (**OUT** / **IN**) (Scenes) |
| **Hold a scene pad + tap another** | Copy the scene (**COPY**) (Scenes) |
| **Hold a scene pad + SAVE/DELETE** | Clear the scene (**CLR**); again brings it back (**UNDO**) (Scenes) |
| **Hold an A or B pad + AFFECT ENTIRE** | Mute that end of the fader (**MUTE** / **UNMU**) (Scenes) |
| **SHIFT + SYNTH > BRIBERSAW** | The BRIBERSAW synth type and its presets (BRIBERSAW) |
| **Oscillator > Type > BSAW** | The hypersaw: DETUNE on WAVE INDEX, SHAPE on PULSE WIDTH, SHIFT on FEEDBACK; DENSITY, WIDTH, SUB and SUB SHAPE in its menu (BRIBERSAW) |
| **SHIFT + SYNTH > CHIP** | The CHIP synth type and its presets (CHIP) |
| **Oscillator > Type > CHIP** | The chiptune oscillator: WAVE on WAVE INDEX, DUTY on PULSE WIDTH, SYNC on FEEDBACK; MACRO, SPEED, MODEL and VOL STEPS in its menu (CHIP) |
| **LPF MODE > CHIP**, then MORPH | The CHIP filter: low, band, high pass and notch (CHIP) |
| **SHIFT + SYNTH > BRASH101** | The BRASH101 monosynth and its presets (BRASH101) |
| **SYNTH MODE > BRASH101** | Pulse, saw, sub and noise levels, PULSE WIDTH, SUB MODE and SLOP in the drum synth menu (BRASH101) |
| **SHIFT + PITCH/SPEED pad, turn to CHOP** | Old-sampler stretch on a sample or audio clip (**CHOP**) (CHOP) |
| **PITCH/SPEED pad pressed again, on CHOP** | Chop length, 8 to 50 ms (**CHOP**) (CHOP) |
| **SHIFT + pulse width pad, pressed again** | SLICES on a sample: turn to pick OFF or 2 to 64, SELECT to slice (**SLCS**) (AUTOSLICE) |
| **CUSTOM 2 / CUSTOM 3 / CUSTOM 1 on a sliced row** | Slice, that slice's start, pitch in semitones. Hold a step to lock it (AUTOSLICE) |
| **LPF MODE > BRASH101**, then MORPH | The SH-101's filter voicing, MORPH as drive (BRASH101) |
| **Compressor > MODE** | **CLAS** the stock compressor, **BOTT** [BR-OTT](#40-br-ott): Threshold is the amount, Ratio the upward lift |
| **REVERB > MODEL > VOID** | The huge delay-reverb. Its room size becomes its time (VOID reverb) |
| **STUTTER > MODE** | **CLAS**, **OCTV**, **SHUF** or **DRON**: what holding the stutter knob does (Stutter modes) |
| **Hold the stutter knob + turn** (OCTAVES, SHUFFLE, DRONE) | Loop length: right for shorter, left for longer (Stutter modes) |


[Back to top](#readme-top)

## About

My approach to Bribeluge isn't to stack features on top of the Deluge's existing architecture. It's to make the Deluge a more deliberate and direct instrument for my needs: almost a brand new ultra version of what the Deluge has been for me since about 2018.

- **It isn't built for everyone.** I haven't optimised it for widespread use.
- **Backwards compatibility isn't the priority.** I haven't worried too much about songs made on earlier firmware. That said, I've tested a lot of older songs I've cut in the past and haven't found errors in any of them, so most of it seems to be backwards compatible.
- **A studio in a box.** I'm not working towards an infinite canvas with a million different tracks playing at once, or a multitrack mini DAW. I'm working towards a curated collection of tracks: a handful of drum machines, synths and effects, each with an exceptional amount of capability. There's no track limit, and a song can still hold dozens of tracks.
- **Performance first.** I'd rather it be super optimised and performance friendly, with the features I've been missing since the Deluge was first released, like sample start offset.

[Back to top](#readme-top)

## Changelog

Newest first: what changed in each release, why, and what it taught me.

- **v1.81: Songs with a transpose track.** *Fixed:* loading a song while another was playing could crash the Deluge if either one had a MIDI TRANSPOSE track. Thanks to fuzzi for finding it and sending the song. The community firmware has it too ([issue 5594](https://github.com/SynthstromAudible/DelugeFirmware/issues/5594)). *Learned:* while a song loads there's no screen open, and a transpose note that played in that gap tried to redraw one.
- **v1.81: PALM.** A [palm mute](#49-palm) for synths and both 303s: one control that makes notes short and dark, on a second press of the LPF MORPH pad. It's off until you turn it on. Put it on a gold knob and ride it, or lock it per step for chugs. On a 303 accents poke through and slides lift it. The FM-1 satellite plays it too. *Why:* metal rhythm guitar flicks between muted and open notes, and doing that on a synth meant locking an envelope and a filter on every step. *Learned:* one filter for each note made an eight note patch cost about 59% more. One filter for the whole track sounds right for about 11%.
- **v1.81: Pasting mono lines.** *Fixed:* pasting a [mono sequencer](#copying-a-line) or 303 line dropped its octaves and slides, and so did loading one from a pattern file. Both keep them now. Thanks to vhs for asking about it. *Learned:* a step's octave and slide sit in the note's release velocity, which the Deluge copies and saves but never put back on paste.
- **v1.81: Glass mixer.** [Glass](#27-bribeluge-glass) gets a [mixer](#mixer) with a strip for every track in the song, a [lock](#lock) that keeps it on one track while you play another, [the Deluge's buttons](#the-deluges-buttons), so you can get around and make tracks from the screen, and the [gold knobs of MIDI tracks](#gold-knobs-on-midi-tracks), with a list to choose each one's CC. Hold LEVEL/PAN and press KEYBOARD in song view or the arranger to open the mixer from the Deluge. Glass also says when your firmware is out of date. The firmware file is about 450 KB smaller, as part of it is now packed and unpacks when the Deluge starts. *Removed:* Glass's CLASSIC style and its STOCK mode for the plain community firmware. *Why:* balancing a song on the Deluge means opening every track in turn. MIDI gold knobs on Glass were a request from fuzzi. *Learned:* the Deluge can only start a firmware file up to a certain size, and beta 1.81.2 was 161 bytes short of it.
- **v1.81: FM-1 satellite.** An M-VAVE FM-1 with my BribeFM1 firmware [plays synth and kit tracks](#48-fm-1-satellite) for the Deluge over USB, and can put them out of its own output as outputs 3 and 4. It's off until you turn it on in Community Features. *Fixed:* pulling out a USB device in the middle of a send could stop all USB MIDI until a restart; on 7-segment Deluges the dot of a switch that's on went out while its name scrolled; and pop-up lists didn't scroll in the OLED picture [Glass](#27-bribeluge-glass) shows for a 7-segment Deluge. *Changed:* while it isn't busy, the Deluge makes its audio in slightly bigger pieces, which takes less work. *Why:* busy songs run out of CPU, and the FM-1 is a small box with a decent chip and a USB port. *Learned:* the trip there and back takes about 11 ms, so the Deluge has to read the song ahead and send each note early.
- **v1.81: 303 V2.** A second voice for the [303](#303-v2), beside the first, with the same knobs, pads, menus and Shikaka Piranha. Accents build when they come close together and spill into the notes after, the bass is thinner and the squeal comes forward with Resonance, the square changes shape with the pitch, and accents stay short whatever Decay is. It sits just before the 303 in SHIFT + SYNTH and SYNTH MODE, comes with 11 presets, and has its own stamp on [Glass](#33-engine-panels). The 303 and songs saved with it are unchanged. *Fixed:* SHIFT + SYNTH on a MIDI, CV or empty kit track opened one type past your default synth type, so a default of 303 opened BROOG. *Why:* our 303's accents were the same every time, and on a 303 they pile up. *Learned:* the accent circuit's capacitor takes longer than a note to empty, and that's the climb. It moves slowly enough to work out once every four samples, so V2 costs 0.15 to 0.6% of my Deluge more than the 303.
- **v1.80: Performance.** The Bribe synths and drum engines cost a lot less CPU, and busy songs hold more voices. On my Deluge, against the community firmware's 1.3.0 on the same song, sampled kits use about 22% less CPU, stock synths 10 to 15% less, and a mix of two kits and a synth holds 41 voices where it held 32. BRUNO106, BRASH101, BROPHET, BROOG and CHIP now hold more voices than the stock synth in a fast 64th-note arp. When a chord asks for more than the Deluge can start at once, the extra notes wait a moment instead of being cut. *New:* **SETTINGS > RENDER HEADROOM** (**HEAD**), from the community firmware, counts how close the audio comes to dropping out. *Fixed:* [mono sequencer](#4-mono-sequencer) and 303 lines wider than the grid came back blank after a reload, and undo after a transpose could leave wrong notes; clicks when the low-pass filter comes in mid-note, when START OFFSET jumps and when SATURATE is turned off; and Autofill's pitched hits starting late. *Changed:* the Cyc engines, BRIBERSAW's stereo filter and a few BRUNO106 presets (Resonance Funk, FX Rise 2, Pulsating Thump, Wacky LFO Resonance) sound slightly different. Your songs load as they were. **Still heavy:** DX7 holds about half the voices of the other synths, and BRINGS fewer again. BROOG, BROPHET, BRUNO106 and BRASH101 with a basic patch are now close to a stock synth, or under it, and every drum kit costs less than recordings of its own sounds. Thanks to vhs for the mixed-song reports, to ilovesteak for pushing me to test against the nightly, and to m-m-adams, whose community firmware work on voice starting, filters and oscillators is a big part of this. *Why:* the engines used too much CPU to fit in a full song. *Learned:* timing changes on a computer didn't predict the Deluge (one was 42% faster on a Mac and 6% faster on the Deluge), so every figure here was measured on my own unit. How I tested, and all the numbers, are on the [performance page](https://www.thisisbribery.com/bribeluge/performance/).
- **v1.79: Stability.** No new features. Bribeluge is now built on the community firmware's 1.3.1 release, with its memory fixes and the crash fixes that came after it. *Fixed:* pressing buttons or pads while the Deluge starts up could freeze it on a black screen; a song with a setting this firmware doesn't know froze it, and now it skips the setting and loads; about 90 places that could read or write past their own memory; crashes in the automation overview, on parameter locks held on a longer row, on pasting automation in the arranger, and on learning pitch bend to a kit; arp notes that could be left hanging; one audio clip handing over to another; and CV and gate notes waiting behind the screen on OLED Deluges. [AUTOSLICE](#46-autoslice)'s SLICES now works on OLED: v1.76.1 said it did, and it didn't. *Changed:* the gold knobs stop at the centre on the way across and jump less far on a fast spin. On a MIDI clip, TRANSPOSE is now under SELECT > ACTIONS, not at the end of the channels. Slicing a recording with a loop asks **LOOP ONLY** or **WHOLE FILE**. Saving a kit that has unused sounds in it can empty the undo history, as those old steps pointed at sounds that were gone. Songs saved here still open on v1.78. *Why:* testers asked me to slow down and make it solid, and the community had fixed a lot that Bribeluge didn't have yet. *Learned:* I now run every build on an emulated OLED Deluge as well as my own 7-segment one. It showed in a morning that my v1.76.1 fix had never worked. The arp and audio clip bugs never showed up in my tests on v1.78 either, so if you still get either one, please tell me. 3.7 KB more fast on-chip memory. The fixes are by Mark Adams, Sean Ditny, Lars Johansson, Rob MacDonald, Katherine Whitlock and the community, listed in [Design and credit](#design-and-credit).
- **v1.78: Bribesynth pads.** Every Bribe synth (BRINGS, BROPHET, BRUNO106, BROOG, BRASH101, the 303, BRIBERSAW, CHIP) is on [one pad layout](#47-bribesynth-pads): its own controls on pad columns 3 to 6, tuning on row 2, every other pad the stock shortcut, and every control in the sound menu as well as on Glass. The engine switches (BROPHET's waves and sync, BRUNO106's pulse, saw and HPF, BROOG's waves and sync, BRASH101's sub mode) are parameters, so they automate, lock to steps and take patch cables. A PWM SOURCE switch on BRUNO106 and BRASH101 matches Glass's PWM lever. The pad editor shows each synth's engine controls in its Glass panel's order, BRUNO CHORUS gets rate and depth in the MOD FX menu, and Pad Guides are one purple on every Bribe synth. The stock synths are unchanged. Thanks to vhs for spotting that BRASH101's PWM source and some BRUNO106 settings were only on Glass. *Why:* each synth had grown its own pad map, some reaching into the envelope and filter columns, and some controls could only be reached from Glass. One layout means learning it once, and the stock shortcuts always do what they say. *Learned:* the switches could become parameters without breaking old songs by keeping the saved setting as the fallback: a parameter at zero follows it, so songs saved before v1.78 sound the same. Same CPU as v1.77 (the voices only read the switch once per block); 0.8 KB more fast on-chip memory.
- **v1.77: USB audio, the community version.** [USB audio](#37-usb-multitrack-audio) is now the community firmware's exactly as merged: the same driver, menus and song format. It runs fully on DMA, with no USB audio interrupts while the Deluge renders, and brings the community's fixes with it: the computer's volume control works for the Deluge, USB MIDI stops sending once a device is unplugged, and every interrupt saves the floating-point registers. In MULTITRACK, channels 1-2 carry the main mix and each track picks a **USB BUS** (**USBB**): MAIN MIX, or 3/4, 5/6 or 7/8, which takes it out of the main mix. This replaces v1.55's SEND and MAIN: no more both at once, single-channel sends (pan a track hard left or right on a bus instead) or delay compensation. Songs routed on v1.55 to v1.76 open with each track on the bus that carried it, and your USB settings carry over. [Glass](#27-bribeluge-glass) picks a track's bus with one tap. Also in: the v1.76.1 AUTOSLICE fix for OLED. Thanks to ilovesteak for pointing out that Bribeluge was running an early experiment, not the merged version, and to m-m-adams for the work itself. *Why:* USB audio was reported as buggy, and the fixes had all gone into the community's merged version. Running theirs as it is means their fixes land here as they are, and a song moves between the two firmwares the same. *Learned:* measured on my Deluge with a test song that routes three tracks to the buses: the same CPU as v1.76 in STEREO and MULTITRACK, and the computer recording all eight channels costs nothing measurable. MULTITRACK holds about 130 KB of fast on-chip memory, STEREO none.
- **v1.76.1: AUTOSLICE on OLED Deluges.** *Fixed:* on an OLED Deluge, [AUTOSLICE](#46-autoslice)'s SLICES number never got past 16, jumped back to OFF, and pressing SELECT left the row unsliced. Thanks to bushradio for the report and the steps. *Why:* nobody with an OLED could slice at all. *Learned:* on OLED the community firmware shows the OSC1 settings side by side on one page, and that page reads every setting back from the sound each time it redraws. SLICES waits for SELECT before it changes the sound, so each redraw put the number back to OFF. It now keeps the number you're picking until you press SELECT. I test on a 7-segment Deluge, which never shows those pages, so I missed it; OLED side-by-side pages are now a check on everything I build. *Later:* this didn't hold: SLICES still stuck on OLED until v1.79.
- **v1.76: AUTOSLICE in Glass.** On a sliced row, [Glass](#27-bribeluge-glass)'s gold knobs now say what they do: **Slice of 16** with the slice you're on, **Slice 5 start ms** with that slice's start move, and **Pitch (semitones)**. *Fixed:* dragging those knobs in Glass on v1.75 overshot, four slices at a time on 16 slices; now a drag moves whole slices, milliseconds and semitones, as the hardware knobs do. Every sound is the same as v1.75. *Why:* Glass showed a sliced row's knobs as a raw start offset, bitcrush and pitch, which told you nothing about the slices. *Learned:* Glass sends a knob position and the Deluge turns it into clicks, so a knob whose clicks are slices or semitones has to translate the position itself; the labels alone wouldn't have fixed the drag. The Glass page didn't change: the Deluge sends the names and numbers.
- **v1.75: AUTOSLICE.** [AUTOSLICE](#46-autoslice) splits a sample into 2 to 64 even slices inside one kit row, while it plays, with no save step: SHIFT + the pulse width pad, press it again, pick the number and press SELECT. CUSTOM 2 picks the slice (hold a step to lock it, hold the row's pad to play through them), CUSTOM 3 moves a slice's start for every step on it, and CUSTOM 1 sets the pitch in semitones. Reslicing keeps every lock on the same part of the sample. A sliced row costs the same CPU as a plain sample. This release also brings in two community firmware fixes to the kit slicer by gismya ([#5452](https://github.com/SynthstromAudible/DelugeFirmware/pull/5452), [#5454](https://github.com/SynthstromAudible/DelugeFirmware/pull/5454)), merged after v1.3.0. *Why:* chopping a loop on the Deluge meant stopping, slicing it out to a kit of new files and saving, so nobody did it mid-jam. *Learned:* the first idea, a synth with a slice per note, felt like pitching up the keyboard, not playing a break; one row with a knob per step plays like a sampler. And the slice start moves first fit in two bytes, which stopped them at 743 ms: plenty on a 16th of a loop, not on a long slice.
- **v1.74: CHOP.** A third PITCH/SPEED setting for samples and audio clips: [CHOP](#45-chop) stretches the way late-80s rack samplers did, repeating or skipping a fixed slice instead of hiding the splice, so slowed loops chatter and sped-up ones stutter. Press the PITCH/SPEED pad again for the slice length, 8 to 50 ms. It costs the same CPU as the Deluge's own stretch or a little less. This release also brings in two community firmware fixes to the time stretch by m-m-adams ([#5273](https://github.com/SynthstromAudible/DelugeFirmware/pull/5273), [#5292](https://github.com/SynthstromAudible/DelugeFirmware/pull/5292)), merged after v1.3.0, so a stretch that jumps back near the start of a sample no longer reads before it. Thanks to borututuforte on Reddit for the request, and to alphaminus, whose fork the stretch comes from. *Why:* the old samplers' stretch is a sound people chase, not a flaw, and the Deluge already had everything around it. *Learned:* the first test put the chop length on the CRUSH knob, which took bitcrush away on every CHOP sound; the setting belongs on the pad that turns CHOP on.
- **v1.73: BRUNO106's HPF, tidied.** The first time a [BRUNO106](#26-bruno106) track's HPF slider left FLAT, the Deluge set up the filter's memory in the middle of making the sound, which can cost a busy song a buffer. It now sets it up straight after, so the first few milliseconds after switching the HPF on play flat. Every sound is the same as v1.72. *Why:* the last place the weekend sweep found where an engine asked for memory while the audio was being made. *Learned:* the HPF setting lives with the engine's own settings, which a dozen places can change (menus, Glass, presets, snapshots), so there's no single moment to set it up ahead of time; doing it right after the render covers every one of them.
- **v1.72: Weekend sweep.** A review of everything that shipped from v1.63 to v1.71, and a fix for each thing it found. *Fixed:* in [scenes](#42-scenes), holding AFFECT ENTIRE in song view and letting go inside a clip flipped that clip's AFFECT ENTIRE and left song view's stuck on, and a scene edited while the card was busy could miss its undo step. On a song saved before the delay had its own feedback, SHIFT + the delay amount knob started the feedback from almost nothing; it now starts from the amount, as the menu does. Moving the delay amount in [Glass](#27-bribeluge-glass) on a sound with a cable or automation on it no longer freezes the feedback. The [CHIP](#43-chip) filter's morph knob is called morph, not LPF drive. Scrolling a parked [mono line](#swapping-synths) back onto a mono preset no longer re-guesses the song's scale. Glass reads an oscillator set to INPUT R or INPUT STEREO correctly. The 303 no longer asks for memory while it plays, and the DX7 core gives back 4 KB of on-chip memory it no longer used. *Why:* a dozen releases in a weekend, so it was time to stop and read them all again before adding more. *Learned:* most of what the review found sat where two features meet (scenes and views, the old delay and Glass, scale mode and the mono sequencer), not inside any one of them. Every sound is the same as v1.71.
- **v1.71: Glass's OLED view keeps the 7SEG on.** Picking OLED in [Glass](#27-bribeluge-glass) used to swap the Deluge's own display type, so a 7SEG Deluge went dark until you switched back, and stayed dark if the tablet dropped off first. Now the 7SEG keeps running and the Deluge draws the OLED picture for Glass alone, popups and scrolling names included. Close Glass or pull the cable and the picture just stops: there's nothing to undo. On an OLED Deluge the OLED button is the plain mirror, as before, and the 7SEG button no longer blanks the OLED. *Why:* the Deluge's own display should never switch off. *Learned:* the Deluge draws its OLED screen fresh from the song every time, so a second, hidden OLED can draw it too, as long as it only takes over for the length of one frame and hands straight back. BENCH2 played the same with Glass's OLED view on or off (load within 0.2%).
- **v1.70: Keep the init, and SHIFT holds.** The [synth browser](#keeping-the-init-init)'s category lists now start with **INIT**: the sound each type plays while you scroll the types, kept on the track with SELECT and named after the type (**BRUNO106_1**, **BRUNO106_2**...). BRIBERSAW's and CHIP's init now have their presets' gold knobs (DETUNE and SHIFT on CUSTOM 3, glide and SHAPE on CUSTOM 2) instead of decimation and bitcrush. *Fixed:* on [BRIBERSAW](#41-bribersaw), SHIFT dropped in and out under load, worst on the LEAD presets, so turning it up didn't hold, though the knob and Glass showed the value. Every other note sounds exactly as in v1.69. *Why:* you could hear every engine's own sound while picking a type and then never find it again. *Learned:* that sound is built in code each time, not loaded from a file, so the browser had nothing to list. Only an empty folder let you keep it, and every type ships presets. SHIFT's fault was a CPU fallback that changed the sound itself: it switched SHIFT off whenever the load got high, and SHIFT is what pushed the load up, so the two chased each other. The fallback now decides once when each note starts and only thins the saws.
- **v1.69: Swap the synth, keep the line.** A [mono sequencer](#swapping-synths) line now keeps its octaves, slides and accents when you swap its synth for another mono one: a 303 line plays straight on a BRASH101, BROOG or any MONO or LEGATO preset, or out to MIDI or CV. A poly preset parks the line and the next mono one brings it back, so you can turn SELECT through a folder of presets and hear the line on each. New steps on a mono clip now always come in plain: since v1.68, touching an accented step could make 127 the default, so every new step came in accented. *Why:* the point of a 303 line on the Deluge is hearing it on other synths, and swapping off the 303 dropped it out of the mono sequencer, so the line fell apart. *Learned:* the 303 made its clips mono without ever setting the clip's own Mono Seq switch, so the switch was off underneath every 303 line. Any swap took the 303 away and the line with it. And the accent default came from a stock habit: the Deluge takes the velocity of the last note you touched as the default for new ones, which is handy for a keyboard part and wrong for accents.
- **v1.68.1: Glass's delay amount moves only the amount.** On most presets, turning the delay amount on a Glass panel moved the feedback with it, and the feedback slider showed 0 while the delay was clearly feeding back. Now the amount moves on its own, the feedback slider shows what you hear, and nothing changes in the sound until you move one. Glass also has a [BRASH101](#44-brash101) card in its synth and engine pickers. *Why:* a panel with separate amount and feedback sliders has to keep them separate. *Learned:* songs and presets saved before the delay had its own feedback keep it tied to the amount, so they sound as they always did, and that's every preset that didn't come with this build. Glass now splits the two the first time you touch the amount, starting the feedback from the amount's value so the echo stays the same. The first test bin didn't: the Deluge hands out each setting through one shared scratch area, so fetching the amount wiped out the feedback I'd just fetched.
- **v1.68: Accent steps.** In the [mono sequencer](#accent), hold a step and click the left/right knob to accent it, the partner of slide on the up/down knob. The step goes to velocity 127 and turns yellow, and the [303](#9-303-synth) hits it as an accented note: louder, brighter and snappier. Click again and it goes back to plain. Other synths play an accent louder, and MIDI sends it at 127, so a 303 line carries its accents to whatever plays it. *Why:* the 303 has always accented notes at velocity 100 and up, but on the Deluge that meant setting each step's velocity by hand, which nobody does while writing a line. An acid line without accents is half a line. *Learned:* an accent didn't need anything new stored in the song. It's velocity, so old songs, copy and paste, undo, MIDI out and every synth already understand it, and the toggle only has to jump over the line the 303 draws at 100.
- **v1.67: BRASH101.** A one oscillator monosynth after the SH-101: [BRASH101](#44-brash101) is a source mixer of pulse, saw, a sub locked to it and noise, into LPF MODE **BRASH101**, the BRUNO106 filter with the SH-101's resonance loop, which sings over the note as the resonance comes up. 24 presets, and a Glass panel laid out as the instrument with levers that drag into place, with delay amount, time and feedback. About 4% of the CPU per track. *Why:* the 101 is a bass and acid workhorse, and almost all of it was already in the Deluge: the LFO, the envelopes, glide and mono. Only the sub oscillator and the filter's resonance needed new code; the panel and the presets make the rest feel like a 101. *Learned:* the first build gave the new filter voicing its own copy of the filter loops, and it took 12 KB of the Deluge's fastest memory. A single number in the filter's settings does the same job for under 4 KB, with BRUNO106 unchanged bit for bit. And switches you can only tap feel broken on a touch screen: they have to slide.
- **LXR kits, levels fixed (presets update, 2026-12-13, firmware still v1.66.1).** Every [LXR kit](#6-drum-synth) row can now be heard: re-copy [`presets/KITS/LXR`](presets/KITS/LXR) to `KITS/LXR` on the card. Hats and cymbals in many kits were near silent and some rows sat 20 to 30 dB under the kick; now every row is between 15 dB under its kit's kick and the kick. Only row volumes and high pass cutoffs change. Songs you already saved keep their old values, so load the kits fresh. Thanks to thejesiah on Reddit for the report. *Why:* a kit where you can't hear the hats looks broken, and turning the row up didn't bring them back. *Learned:* the converter that made the kits from LXR-02 files guessed two of the Deluge's curves and got both wrong. The Deluge squares its volume setting, so every level gap in a source kit doubled. And its high pass filter shuts completely from 40 up, where the converter thought 50 was 20 kHz, so hats meant to be filtered at 5 to 9 kHz were set to 42 to 45: shut. I measured the real filter by running the firmware's own code on the Mac. A preset kit now gets every row rendered and checked before it ships.
- **v1.66.1: CHIP's Glass panel works.** Turning a knob on the [CHIP](#43-chip) panel in Glass (Hollow Tracker) now changes the sound and stays put. In v1.66 the panel showed the move, but the Deluge ignored it, so the knob jumped back about two seconds later; touching a control didn't light its gold knob pair either. Thanks to bushradio for the report. *Why:* a panel you can't turn is just a picture. *Learned:* the Deluge only accepted Glass moves for panels up to the one before CHIP. Each new panel has to be let through, and that was missed for CHIP, so the firmware now refuses to build if a new panel isn't.
- **v1.66: CHIP.** A chiptune synth: [CHIP](#43-chip) is one oscillator with five families of old sound chips (SID-style, NES-style, 4-bit wavetable, POKEY-style and AY-style), frame-rate arps and drum macros at a SPEED from 6 to 400 Hz, VOL STEPS, a CHIP synth type with 32 presets, a Glass panel, and the CHIP filter: a 12 dB mode after the SID's that MORPH sweeps through low, band, high pass and notch. *Why:* a few people asked for a SID oscillator, and once I looked at what the old chips did between them it was clear a single oscillator could cover the lot without becoming a whole new engine. *What it taught me:* the first test bin's SPEED had four choices from 25 to 100 Hz, and every one of them was already fast enough to blur an arp into a chord, so turning it sounded like nothing happened. A rate control has to reach down to where you can count it. And the first bin used the stock filter: a chip synth without the chip's filter just sounds like a thin subtractive.

- **v1.65: Scenes, hold to write.** With [scene mode](#42-scenes) on, nothing goes into a scene unless you hold **AFFECT ENTIRE** (or a scene pad). Hold it and whatever you change, in song view or any clip, locks into the focus scene. Let go and every knob, menu and pad edits the track as normal. In song view the hold locks the master FX, and a quick tap still toggles **AFFECT ENTIRE**. Each hold is one step of the usual undo: **BACK** takes it back, **SHIFT + BACK** puts it back. *Why:* in v1.61 every edit went into the scene as soon as scene mode was on, so anyone who left it on and kept playing was quietly overwriting their scenes. *What it taught me:* I went back to the hold because that's how I first set it up, and how the Octatrack does it. In v1.61 the hold felt like nothing happened, and the fix should have been to make the hold easier to see, not to write all the time. A mode that writes without you touching anything is the dangerous one.
- **v1.64: Less CPU, more room.** Another round of the same instruments for less, measured on my Deluge against v1.63 voice by voice. DX7 patches on the accurate core (the ones with feedback on algorithms 4 and 6) cost 17 to 26% less, and the modern core 6%. BROPHET voices cost 17% less, BRUNO106 6 to 11%, BROOG 2 to 5%, and a 303 at 2x 4 to 10%. With the CPU full, a BROPHET chord that lost 48 notes in my test song now loses none, and a 16 note BRUNO106 pad loses none. The Deluge's fast on-chip memory also gets a lot of room back: a busy test song that left 3 KB free on v1.63 now leaves 226 KB. Patch cables, chord tables, note rows and the arpeggiator's defaults take less of it, and Glass's buffers moved to the bigger, slower memory. Everything sounds the same as v1.63, bit for bit, apart from one thing: the 303's 2x decimator is now a cheaper filter (after Laurent de Soras' hiir design). It rolls off the top 18 to 22 kHz a little differently, and I couldn't hear it in a blind A/B where it switched in and out at random. *Why:* v1.63 went down well and there was still room left in the engines. *What it taught me:* the Deluge's processor has two maths units, NEON (several numbers at once) and floating point (one at a time), and only one of them works at any moment. Every switch between them waits for the other to finish. So mixing the two inside a filter's sample loop made it slower, even though the computer said it was faster: BROOG's first try came out 30% worse on the Deluge. What worked was plain one-at-a-time maths in the loop, with the NEON work done in big passes around it. Also: a BRIBERSAW chord reads 75% of the CPU again, as in v1.61 and v1.62. Its code didn't change; v1.63's 64% came from where that build happened to put it in memory.
- **v1.63: Less CPU, same sound.** BROOG voices cost 19% less and 303 voices 12% less, measured on my Deluge with the same test songs as v1.62, so a BROOG chord now plays 13 notes before the Deluge starts cutting them, where it managed 9. Saturation and the crush types now work several samples at a time: a BRIBERSAW chord went from 75% of the CPU to 64%, and sample and drum kits run 3 to 4% lighter. The sound is the same as v1.62: bit for bit on BROOG, the 303 and the HARD, VINTAGE, ULAW and JITTER crush, and within -90 dB on the saturation types. The 303's saving is on its standard sound at 2x (no drive, Clipper or high resonance); SHIK, drive and 1x gain a few percent. Fast on-chip memory free drops by about 30 KB for the new code, out of the 300 KB+ v1.62 gave back. *Why:* m-m-adams ported Bribeluge's saturation, mu-law crush and sample and hold into the community firmware, written a much faster way, which showed there was a lot of room left in ours. *What it taught me:* v1.62 made BROOG's filter 42% faster on the computer and only 6% faster on the Deluge. The Deluge's processor does one thing after another, so a filter step that has to wait for the step before it just sits there, while a computer's processor quietly gets on with other work in the gap. Ordering the steps so the next one starts while the last one finishes did more than cutting maths. And the 303 spent close to a third of its time on sums that only need doing when a knob moves.
- **v1.62: Performance.** Same instruments, a lot less CPU. Measured on my Deluge with the same test songs on v1.61 and v1.62: sample kits take 18 to 21% less, a CYCLES kit played live 23% less, TRIBE and LXR kits 14 to 18% less, a 303 19% less, and an idle song up to 25% less. A sample voice costs 29% less. BRUNO106, BROPHET and BROOG voices cost 6 to 16% less, and a 16 note BRUNO106 pad that used to lose 115 notes to the CPU now loses 5. Sample kits and the stock subtractive synth now run 7 to 16% lighter than on the community firmware itself. The Deluge's fast on-chip memory also goes from almost full (0.3 KB free with a test song loaded) to over 300 KB free, so voices and buffers stop spilling into the slower SDRAM. What changed: rarely used code (screens, menus, file loading, Glass) now lives in SDRAM, using the community firmware's own layout from 1.4; kits and audio tracks stop running their FX once they're silent and their tails have rung out; the reverb sleeps once its own tail is gone; a voice skips its filter while the filter is fully open; the Deluge picks which notes to cut by how close each render comes to running late; the reverb, delay, compressor, crush and GRAIN do the same maths in fewer steps; the BRUNO106, BROPHET and BROOG filters work out their four stages together; and the CYCLES engines add straight into the mix. Drum engine hits now end at 60 dB down (72 before). Cyc Metal sounds slightly different. Everything else measures within a fraction of a dB of v1.61. Also: CPU and Glass messages over USB now go out whole or not at all, so the CPU readout no longer drops reports. *Why:* I measured Bribeluge against the community firmware on the same songs, and the results were pretty damning: the same samples cost more on Bribeluge, the engines cost much more than the samples they replace, and the fast memory was full. *What it taught me:* most of it wasn't the engines. Bribeluge's own code had filled the fast memory, so everything else ran from the slow memory, and silent tracks were paying for FX nobody could hear. Moving the cold code out and skipping the silent work helped every sound on the Deluge, the stock ones included. Several of these changes are ported from the community firmware's 1.4 work, see [Design and credit](#design-and-credit).
- **v1.61: Scenes.** Eight [scenes](#42-scenes) per song, after the Octatrack's. A scene locks whatever you change, on any track, a kit row or the master FX, and two scenes sit on a fader on song view's top gold knob: slide it and every locked setting moves between them. **AFFECT ENTIRE + SONG** turns scene mode on, and from then on every edit, in song view or inside a clip, goes into the focus scene while the track stays as it was. Locks come from gold knobs, menus, shortcut pads, learned MIDI knobs and Glass, and transpose locks too. A track can be locked silent in a scene, and scenes copy, clear, undo and mute. A snapshot still comes first and is heard on top of the scenes. Also: with AFFECT ENTIRE on in a kit, the attack and release knobs now move every sound row (they did nothing), and a held 303 note follows a tuning change. *Why:* snapshots are for wrecking a song and dropping back. I wanted the other half: two states of the whole song that I set up ahead of time and morph between by hand, which is the thing I've always missed from the Octatrack. *What it taught me:* the first build made you hold a pad or AFFECT ENTIRE to lock, as the Octatrack does, and on the Deluge that felt like nothing was happening. Scene mode on now means armed. And a lock into the scene you can't hear looks broken, so the knob lights show the lock and the focus pad flashes wherever the fader is. Transpose took three goes: it isn't a setting like the others, it's written straight into the sound, and the pad marked transpose is the oscillator's, not the master's. A scene now holds it on the pitch setting next to it.
- **v1.60: Snapshots everywhere.** [Affect all](#11-affect-all) used to be a kit trick. Now **SHIFT + AFFECT ENTIRE** takes a snapshot in any clip (synth, MIDI, CV and audio as well as kits), and in song view it takes one of the whole song: turn a gold knob and that control moves on every track together, each from where it was, while the master stays put. **SHIFT + AFFECT ENTIRE** again and it all drops back where a launch would land. A clip's snapshot can be widened to the song, changes made inside clips during a song snapshot go back too, and saving in the middle of one saves the song as it was before. A kit's snapshot now goes back at the launch point, not the next bar. *Why:* the kit snapshot is the thing I reach for most when playing live: wreck it, then drop back on the one. It stopped at kits, and the best use of it is the whole song at once. *What it taught me:* "the same knob on every track" isn't one setting. A song view knob turns the song's master FX, a synth keeps its own version of that control somewhere else, and a MIDI track has whatever CC you put on that knob. So each kind of track is asked what that knob means to it. And the kit version only watched the gold knobs and the menu. To cover a song, the snapshot now listens at the one place every hand-made change passes through, so Glass and learned MIDI knobs are caught too.
- **v1.59: BRIBERSAW.** A hypersaw oscillator, [BRIBERSAW](#41-bribersaw): up to nine detuned saws in one oscillator, with SHAPE to square them, SHIFT to sync the whole stack up to three octaves, WIDTH to spread it in stereo and a sub. A BRIBERSAW synth type with 32 presets, its extra settings on pads with Pad Guides, and a rave flyer panel on [Glass](#27-bribeluge-glass), which also gets it in the oscillator picker. *Why:* the Deluge has every classic wave but not the one trance and rave are built on, and stacking unison saws for it costs a voice per saw. I wanted the whole stack in one oscillator, for about the CPU of one. *What it taught me:* the first full build was twice as slow on the Deluge as the test that came before it, though it checked out on the Mac. The code was written to keep three saws at a time in the processor's registers, and on the Mac it did, but the firmware's compiler settings left those loops rolled up, so every saw went out to memory and back, every four samples. Telling the compiler to unroll them fixed most of it. The rest was setup: the Deluge renders a voice a few samples at a time, often under ten, and working out the saws' pitches and gains every time cost as much as the saws themselves. Now that work only happens when a knob moves. The lesson: look at what the compiler actually built, not what I meant it to build.
- **v1.58: BR-OTT.** A second compressor mode that smashes on purpose ([BR-OTT](#40-br-ott)): three bands, each crushed at an infinite ratio on the hits and dragged hard back up between them, with a big makeup and a drive into a soft clip. On every compressor, from a kit row to the song. Threshold is the amount (0 off), Ratio the upward lift, Attack and Release scale its fast times. [Glass](#27-bribeluge-glass) gets a compressor block, and its threshold knob now works across its whole turn. *Why:* the Deluge's compressor is clean and polite, and I wanted one that destroys things. *What it taught me:* the first version sounded weak, because I'd tuned it for sound at full scale, and sounds reach the compressor before their volume, often 10 dB or more hotter. So all it did was turn everything down. The second time I tuned it by ear on the Deluge, live, while the beat played, until it smashed.
- **v1.57.1: A Glass freeze fixed.** Using one of [Glass](#27-bribeluge-glass)'s shortcut buttons while the Deluge's sample browser was open could freeze the Deluge when you left the browser. Glass's shortcuts now only act where SHIFT + a pad does on the Deluge itself: clip views, the keyboard, performance view, the waveform editor and the sound editor. Elsewhere they do nothing, as the pads do. *Why:* it turned up while chasing a report that arpeggiator menu taps miss on OLED Deluges. That one I couldn't reproduce: every menu of grouped settings, the arp included, took every tap on v1.57, on synths, kit rows, whole kits and MIDI clips. If it still happens for you, please open an issue with your firmware version and whether the Deluge's own screen moves when you tap. *Learned:* on the Deluge, SHIFT + a pad in the sample browser does nothing, but Glass sent its shortcuts straight to the sound editor wherever you were. Over the browser that opened the sound editor on top and changed the sound the browser was about to load into, so leaving the browser reached for the wrong one. The crash pads, decoded against the build, pointed straight at the browser's file load.
- **v1.57: LINK.** A track's clips can share one sound ([LINK](#39-link)). Hold AFFECT ENTIRE and press CLIP, and a change in one clip moves every other clip of the track by the same amount, automation included. On a kit it links the kit and all its rows, and any row can be left out (EXCL) or linked on its own. Linking makes the clip you're on win: its sound and automation go to the others. In performance view the filter columns now read [LPFF, LPFR, HPFF and HPFR](#31-scrolling-7seg-text). On OLED Deluges, [Glass](#27-bribeluge-glass)'s menu names grouped pages by their title. *Why:* asked for by vhs on Discord. Building a song out of variations of one clip, a tweak to the sound only landed in the clip you were in, and every other variation had to be chased down and matched by hand. *Learned:* the first test build crashed at boot. The crash pads, decoded against the build, pointed straight at the link code: loading a song sets its tempo, and that tempo change comes through the same path as a knob, with the song standing where a clip would be. The link code took it for a clip. It now only listens to clips of the song that's loaded.

- **v1.56: Louder drums, a delay that holds, and a smiley.** Every [drum engine](#6-drum-synth) (LXR, XIA, the Cyc engines, GIN, ULTRAKIK and TRIBE) plays 12 dB louder, level with a sample row. The [delay](#10-delay-feedback-and-tone) gets a limiter in its loop, so runaway feedback is held 12 dB under full scale instead of hard clipping. A pink [smiley](#38-boot-smiley) forms and blows apart on the pads at boot, and comes back as a screensaver while stopped, on 7-segment Deluges too, which had none. In performance view the 7-segment display [flashes the column's setting name](#31-scrolling-7seg-text) on its first press. [USB multitrack](#37-usb-multitrack-audio) describes its channels so Windows 11's driver can load it. Companion is now called [Glass](#27-bribeluge-glass). *Why:* the drum engines were the quietest thing in every kit (LXR and GIN most of all), the delay hit a brick wall when pushed, and the 7-segment Deluge had nothing to show for being left alone. *Learned:* the drum engines weren't quiet by design. A sample row's voice shifts its audio up three bits on its way out, and the drum engines, written later, never took that step, so every one of them sat exactly 12 dB under. One shift where they all start fixed the lot, and the synth engines, which already matched, don't pass through it.
- **v1.55: USB multitrack audio.** The Deluge is a USB audio interface: the main mix in stereo, or tracks on channels of their own, eight out and four back ([USB multitrack audio](#37-usb-multitrack-audio)). It's the community firmware's USB audio by m-m-adams, ahead of its release, with sticknobills' USB Multitrack Audio 2.0 on top. Each track's routing is two settings that show their values in words, SEND and MAIN, in place of thirteen dot toggles, and Glass shows every track's routing at once and changes it by touch. *Why:* to record the Deluge into a DAW track by track, so it can stay a focused box with the mixing done elsewhere. *Learned:* the first build broke up every few bars while Ableton was recording it. Copying the Deluge's exact output onto two spare USB channels showed the output buffer was fine and the mix itself was blowing up and sticking at full scale. The Deluge's interrupt handler saves only a few of the processor's registers, not the floating-point and NEON ones the audio maths runs in, and the USB audio interrupts move audio with memcpy, which uses them. An interrupt landing mid-render could hand a filter or reverb one wrong value, and that was enough to blow it up. Every USB audio interrupt now saves and restores those registers.
- **v1.54.1: Empty mono clips change octave.** On a [mono sequencer](#4-mono-sequencer) clip with no notes, like a fresh 303, pressing and turning the up/down knob moves the 8 rows an octave again, so you can pick the octave before placing anything. *Why:* you had to place a note before you could move. *Learned:* the community firmware fixed its octave transpose (in v1.3.0, which Bribeluge took in v1.23) so that it does nothing on a clip with no notes, and the mono grid had only ever moved by riding on that transpose. Now an empty mono clip moves its grid itself.
- **v1.54: VOID and the stutter modes.** [VOID](#35-void-reverb), a huge delay-reverb, joins the reverb models, with its room size turned into its time. The stutter gets [modes](#36-stutter-modes): OCTAVES, SHUFFLE and DRONE, the micro-loop engine from Seal Eggs, with four variations each and a mix that goes fully wet. Both are on Glass's sound page under every panel. *Why:* the reverbs stopped at rooms and halls, and the stutter could only repeat. *Learned:* VOID is one of six delay-reverbs in the model it comes from. On the Deluge the other five came out as spread-out echoes more than reverbs, so only VOID stayed. A stutter mode that chopped each beat into repeats of its own start was cut for the same reason: it didn't hold up on the hardware. The micro-loops share the stutter's memory, taken when you press the knob and given back when you let go, so they cost nothing while you aren't holding it.
- **v1.53.1: The 303, 12% cheaper again.** The same sound for less CPU: one [303](#9-303-synth) voice went from about 3.1 to 2.8 microseconds a sample at 2x and from 2.0 to 1.8 at 1x, now under BROOG. *Why:* with 4x gone, the rest of the 303's cost was worth a look. *Learned:* on the Deluge's processor a float comparison hands its result to the integer side through an instruction that waits for everything before it to finish, and GCC was doing that comparison again every time it checked a setting like "is the drive on", 52 times through the loop. Testing those settings on the number's bits instead, NEON's min and max for the clamps, and a NEON reciprocal for the divides in the clipper curves took all 52 out. Checked against v1.53 on the Mac, the output only differs in the last bit of the filter's maths, the same as nudging one coefficient by its smallest step.
- **v1.53: The 303 for two thirds of the CPU.** The [303](#9-303-synth) runs at 2x, with 1x as an option, under **303 > [Oversampling](#oversampling)**. *Why:* one 303 voice was taking about 20% of the Deluge, two and a half times BROOG and three times BRUNO106 or BROPHET. *Learned:* Open303 runs its oscillator, filter, drive and a 12-pole decimator four times for every sample. Measured on the Deluge with the same song playing, one voice costs 4.6 microseconds a sample at 4x, 3.1 at 2x and 2.0 at 1x, and by ear 2x held up against 4x. The 2x decimator is a new 10-pole one built to Open303's own spec. Running the filter slower has a catch: Open303's fitted coefficients go unstable at full resonance above about a sixth of the rate they run at, so the cutoff tops out at 15 kHz at 2x and 7.5 kHz at 1x. Also *fixed:* in the [synth browser](#13-synth-browser), a type with no presets yet, like the 303, kept its blank synth as SYNT and a number instead of the type name.
- **v1.52: BROOG.** A three oscillator monosynth after the Minimoog Model D, [BROOG](#34-broog), from the laws of Idle Foundry's CA-72: an open source model of the instrument derived from its circuit, every board simulated in SPICE and calibrated against a real one. Three oscillators with the Model D's waveforms, ranges and frequency dials, its mixer and noise, oscillator 3 and noise through the mod wheel to the pitch and to the filter at audio rate, and its transistor ladder, which joins every LPF list as **Broog**. Bribe mods on top: sync 2>1, linear FM 3>1, slop, drive and the feedback trick. It starts mono. 22 presets, and a Glass panel in the Model D's walnut look or the later black one with blue backlit scales, with rocker switches. *Why:* the Deluge had poly synths from the Prophet and the Juno, but not the monosynth they all came after. *Learned:* CA-72's own light voice runs its filter at eight times the sample rate with a full Newton solve, far too heavy for the Deluge. Its fitted laws are what carry the sound, so BROOG keeps those and solves the ladder once a sample, starting from the last sample's answer: three saws through it come within half a dB of CA-72's input stage, and it rings in tune to 3.5 kHz.
- **v1.51: Shikaka Piranha.** The [303](#9-303-synth) gets nine more controls after the classic TB-303 mods: accent decay, soft attack, filter tracking, filter FM at audio rate, a clipper after the amp, three accent sweep speeds, the accent sweep on or off, high resonance that self-oscillates, and a wider SHIK range for the cutoff and env mod. They're in the 303's menu, on the OSC2 column's pads (which pulse Bribery pink with [Pad Guides](#12-pad-guides)), and on a redrawn Glass 303 panel, which also gets delay time and feedback. Filter FM is on the CUSTOM 2 gold knob in place of Accent. Every new control starts where the 303 sits, so older songs sound the same. *Why:* the stock 303 is narrow on purpose, and these are the moves that took it from bass line to lead, squeal and noise. *Learned:* doubling the filter's feedback for high resonance made a whistle loud enough to swamp DIRT's input stage and eat the note, and Drive then clipped mostly whistle, so the sound got thinner and quieter. Keeping the normal feedback as it was and putting only the extra through its own limiter lets the whistle settle at a set level on top of the note. Filter FM on the clean 303 and LP18 filters could also run away at high resonance, so they get a limiter whenever it's on.
- **v1.50.1: Glass's menu fixed on OLED Deluges.** On an OLED Deluge every tap on [Glass](#27-bribeluge-glass)'s menu picked the next synth mode, and CHANGE ENGINE opened the menu instead of the engine picker. Now a tap goes to the entry you tapped, the highlighted setting gets its own value column, the engine picker comes up again, and the ENV, LFO, FILTER, VOICE, ARP and REVERB pages list their settings instead of showing empty. 7-segment Deluges work as before. Thanks to nickkater for the report and the test. *Why:* it broke the menu and the engine picker for every OLED owner. *Learned:* on OLED, the community firmware shows a group of settings side by side on one page, and there the select knob changes the highlighted setting instead of moving along the list. Glass played a tap back as select knob turns, which on that page meant changing the value. I test on a 7-segment Deluge, which never shows those pages, so I didn't see it.
- **v1.50: Every setting of the sound, and picture pickers.** Below the panels, [Glass](#27-bribeluge-glass) now lays out every setting of the synth or kit row being played, a hundred and five of them, in blocks on the NAV column: OSC, FILTER, ENV, LFO, VOICE, EXT (envelopes and LFOs 3 and 4), FX, DRIVE, SIDE and MASTER, with lists for every type and mode, and only what the sound has. Choosing an engine, an oscillator type or a crush, saturation or master clip type now gets picture tiles, the engines as their panel renders. See [Every setting of the sound](#every-setting-of-the-sound) and [Picture pickers](#picture-pickers). Also has everything in v1.49. *Why:* the panels show an engine's main controls, but the rest of the sound was still only in the menus, and picking a crush or clip type by its four letter name means trying each one. *Learned:* one table of settings, each with its kind (a knob, a list, a sync, the song's master clip), lets the Deluge send all of them in one message of about 300 bytes, and say which ones apply, so Glass never has to know the rules for each engine.
- **v1.49: More room in the Deluge's fast memory.** A TRIBE kit now takes 79 KB of the Deluge's on-chip RAM, down from 135 KB, and a 16-row sample kit loaded next to it stays in on-chip RAM instead of spilling 87 KB into the slower SDRAM. Three changes, and only the first is one you can hear, on hits that used to overlap: each [drum engine](#6-drum-synth) row plays one voice and retriggers it, the store of drum engine voices starts at 8 and grows only as far as a song needs (it made 48 up front), and every kit row and kit fits a 2 KB block again. *Why:* the more of a song that lives in on-chip RAM, the less the Deluge has to fall back on SDRAM, which is slower for voices and, once full, takes room from loaded samples. *Learned:* measure before guessing. The Deluge now streams its CPU load, time per engine and free memory over USB, and can list every block of memory in use, so I could see what each kit really takes. The Deluge hands out memory in power-of-two blocks: Bribeluge's extra settings had pushed every kit row from 1,864 to 2,384 bytes, just past 2 KB, so each row took a 4 KB block. Moving the settings only some sounds use (303, BRUNO106, the newer crush types and saturation, drum engine settings) out of the row put it back at 2,024. The stream also showed a TRIBE voice costs about 1.5 times a sample voice, which is the next thing to work on. See [Measuring CPU and memory](#measuring-cpu-and-memory).
- **v1.48: The Deluge's menu, whole page, by touch.** With a menu open on the Deluge (a clip's, the song's or SHIFT + SELECT settings), [Glass](#27-bribeluge-glass) shows every open level as a column you can tap: any entry at any level is one tap away, a setting gets its value, steps and named choices as tiles, and the page goes back to what it showed when the menu closes. *Why:* the select knob walks a long menu one entry at a time, and a screen can show the whole tree at once. *Learned:* Glass doesn't need its own copy of the menu: the Deluge sends each level as it is (only what applies to this sound), and a tap is played back as the presses a hand would make (BACK up, turn, SELECT), so everything the Deluge does on the way still happens.
- **v1.47: A panel for every engine.** [Glass](#27-bribeluge-glass) now has a hardware-style panel for ULTRAKIK, XIA, BRIBERING, the 303, DX7 and the Deluge's own SUBTRACTIVE, FM and RINGMOD, next to the drum machines, BRUNO106, BROPHET and WAVE, and the BRUNO106 panel is rebuilt in three rows that fill the width with clearer names. See [Engine panels](#33-engine-panels). *Why:* once the drum machines had panels, every other engine looked unfinished next to them. *Learned:* the same table that drives the drum panels covers the Deluge's own synth too, once it knows a few more kinds of setting (oscillator types, filter modes, unison, DX7 voice bytes), and a preset or variant can be loaded exactly as its menu does it.
- **v1.46: Scrolling 7SEG text flashes the short name first.** On **SCROLL**, a menu name or option now flashes its four letter 7SEG name three times, then scrolls the full name, and names where the full one says nothing more (**LFO1**, **ULAW**, **LP18**) show as they always did. See [Scrolling 7SEG text](#31-scrolling-7seg-text). Also has the v1.45.1 kit name fix. *Why:* a suggestion from Sean.Good.Vibes on the community Discord. With only the full name, ENV1 to ENV4 all start "Envelope", so you wait for the scroll to tell them apart; the community docs show both, short then long. *Learned:* the full name isn't always better. Plenty of OLED names are the 7SEG ones with a space added, and scrolling those just costs time.

- **v1.45.1: Preset kits keep their name.** Choosing a preset kit renames the kit to the preset, so the name no longer goes back to **KIT 0xx** on the next audition or in Glass. LXR and Cycles **Default** keeps the kit's name, and the renamed kit is the song's own until saved. See [Kit presets](#kit-presets). *Why:* the preset's name only flashed up, then the kit's old name came back the moment you played a row. *Learned:* showing a name and giving it are different things: the display only shows what the kit is called, so the kit has to carry the name.
- **v1.45: Row keys you can hear, gold knobs that follow, SHORTCUT.** On the [drum engine panels](#33-engine-panels), holding a row key sounds that row like its audition pad. Touching a control on any Glass panel lights the mod button whose gold knobs turn it, and with **SHORTCUT** lit it opens that control's setting on the Deluge too. The kit picker draws the four drum machines as their panels look, and TRIBE's I is solid pink. *Why:* the panel and the hardware should feel like one instrument: pick a sound, hear it, and have the knobs under your hand already on what you touched. *Learned:* the Deluge already knows where every setting lives (its gold knob pairs and its shortcut pads), so Glass only has to say which control was touched, and the Deluge works out the rest.
- **v1.44: Drum engine panels.** [Glass](#27-bribeluge-glass) shows a panel for each Bribeluge drum engine: TRIBE as an 808 on the left and a 909 on the right with MORPH on the seam, CYC in bone and grey, LXR in black with pink LED rings and a layout per voice, and GIN in machined gunmetal with a scope of its tone and noise. Every knob and button works both ways, the labels follow the voice, and a key per kit row selects the row to edit. See [Drum engine panels](#33-engine-panels). *Why:* the synth engines had panels that felt like the instruments, and the drum engines deserved the same. *Learned:* each engine keeps its settings in one of a few ways (a control slot, a choice, a number), so one table per panel covers all four, and the kit's rows come along in the same message so the keys always match the kit.

- **v1.43: Kit mixer.** In a kit clip, hold **LEVEL/PAN** and press **KEYBOARD**: each row's pads become a bar for its level, left at the bottom of the knob, right at the top. Press a pad to set it, as turning that row's gold knob would. The bars follow the level from the knob, automation, MIDI and Glass. The same again brings the steps back, untouched. Works on every kit. See [Kit mixer](#32-kit-mixer). *Why:* balancing a kit meant holding each row and turning a knob, one row at a time, with nothing showing how the rows sat against each other. *Learned:* the bars only had to be a different picture of the same knob. Setting the level the way the gold knob does brings undo, automation and MIDI follow along with it, and the notes are never in play.

- **v1.42: Scrolling 7SEG text.** A new **Community Features** setting, **7SEG text** (**TEXT**): on **SCROLL**, the 7-segment display shows every menu name and option by its full name instead of four letters, flashing then scrolling when it doesn't fit, the way context menu options already did. On **7SEG**, the default, nothing changes. OLED Deluges don't see the setting. See [Scrolling 7SEG text](#31-scrolling-7seg-text). *Why:* four letter names are a code you have to learn, and the full names were already in the firmware for the OLED. *Learned:* the change is small because every name already exists in two versions: showing the OLED one on the 7SEG is a matter of which list the menu reads from.

- **v1.41: Every Glass knob works both ways.** On [Glass](#27-bribeluge-glass), every knob it shows now turns from the screen, not just the BRUNO106, BROPHET and WAVE panels: the main settings (oscillators, filters, envelopes, voice, effects, LFOs), each drum engine's controls, the 303's knobs and the gold knobs. Drag up or down with a finger or the mouse and the Deluge follows; turn a knob on the Deluge and the screen follows. A tap still opens the setting on the Deluge, and a tap on a switch (BRUNO106 saw, pulse, HPF and chorus, the 303 filter) steps it. Gold knob moves go through the Deluge's own knob, so popups, affect all and parameter locks behave as on the hardware. A gold knob on a patch cable now shows its whole range, -50 to +50; a negative amount used to show as 0. *Why:* the panels showed that two-way control works, and a screen of knobs you can't turn is half a control surface. *Learned:* turning a gold knob from the screen is best done as the turn a hand would make to get there, not by writing the value, so everything the Deluge does around a knob turn still happens.

- **v1.40: Eight-row kits that swap in place.** Every Bribeluge kit (TRIBE, Cycles, LXR, GIN) now has eight rows, so they swap in and out of each other easily: **SHIFT + KIT** to another kit changes it in place, row for row, with the pattern still on its rows. You can add rows under the kick or over the top row, and they stay where they are, with their sounds and notes, when you swap kits or change preset. A Cycles kit gains **CLAP** and **PERC2**, an LXR kit gains **PERC**, and every Cycles and LXR preset has the new rows (copy the preset folders to the card again). A kit's own eight rows keep their order and can't be deleted; rows you added delete as before. Kits in older songs get their missing rows the first time you swap them or change their preset. See [Making a drum synth kit](#making-a-drum-synth-kit). *Why:* a Cycles kit had six rows and an LXR kit seven, so a swap moved things about, and a kit with rows added couldn't be swapped at all. *Learned:* the swap used to build a whole new kit and pour the pattern back in from the bottom. Changing the sounds under the rows, the way the presets already did, is simpler and leaves everything else alone.

- **v1.39.3: Data crush type removed.** The **Data** crush type from v1.37 is gone. Its Bitcrush knob mostly added clicks, not the looping, corrupted sound it was meant to have. **Crush type** now offers Hard, Vintage, u-Law, Jitter, Decay and Classic (see [Crush types](#23-crush-types)). Songs and presets saved with Data load as **Hard**: Decimation sounds the same, and Bitcrush becomes Hard's bit depth. The other types sound exactly as they did. *Why:* a type that isn't worth using is one more stop in a menu you scroll with one knob. *Learned:* Decay came over from Seal Eggs already tuned by ear on hardware, and Data was designed from scratch for this build without that. It showed.

- **v1.39.2: Persistent overlay for Bribesynths and kits.** Hold **SHIFT** and the pink pads on a Bribeluge kit row and the purple pads on a Bribesynth (BRINGS, BROPHET, BRUNO106) now pulse, and they stay whatever the community firmware's **Shortcut Overlay** is set to: Off, Menu Only or Menu + Clip. With the overlay up they pulse at full brightness over its dimmed colours. With it off they fade in and out of the notes underneath. The pulse is the two-beat breath synth tracks have on their section pads in song view (see [Persistent overlay](#persistent-overlay)). *Fixed:* with the overlay on Menu + Clip, the Bribeluge pads didn't show in a clip at all, and in a sound menu they came out dim and mixed with the stock colour. *Why:* the overlay repaints every pad with the stock shortcut colours and dims the lot, which left no way to see where Bribeluge puts its own settings. *Learned:* a colour can't mark a pad on a grid that's already colour coded, as the stock FM pads are purple too. Movement can.

- **v1.39.1: OLED and overlay fixes.** *Fixed:* on a Deluge with the OLED screen, choosing **Bribering sympathetic** as the synth mode froze the Deluge. With Shortcut Overlay set to On - Menu + Clip, pressing **SHIFT** in a clip on a drum engine sound (a TRIBE, Cycles, LXR or GIN row, or a BRIBERING, BROPHET or BRUNO106 synth) froze it too, until a sound menu had been opened. *New:* in the drum synth pad editor, **SCALE** and **CROSS SCREEN** step to the setting on the left and right, as they page through the OLED's menus. Both are lit while the editor is open. *Why:* the OLED's notification bar shortens the title until the value fits beside it, and that name is too long to ever fit, so it never stopped. The overlay asked each shortcut pad about its setting through a part of the sound menu that isn't set up until a menu has been opened. *Learned:* my Deluge has the 7-segment display and the overlay off, so neither showed up here. Thanks to the beta testers who reported them.

- **v1.39: TRIBE.** A new drum engine: an 808 / 909 drum machine with eight voices, each running from the 808 to the 909 on one knob, every other knob centred on the real machine, extras after Hexinverter's Mutant BD9 and Mutant Snare, and eleven kits. Built on v1.38.1. *Why:* one engine for every 808 and 909 sound on the Cycles layout, as close to the real machines as possible, and never heavier than the Cyc engines. *Learned:* the published numbers were off in places. Measured against recordings, the 808 kick sweeps rather than steps and sighs down two semitones as it rings, the 909's TUNE only sets how fast its sweep falls, and both kicks settle at 49 Hz.

- **v1.38.1: WAVE panel fix.** *Fixed:* moves made on Glass's WAVE panel never reached the Deluge. Dragging the table or turning a control showed the new place while your finger was on it, then sprang back to where it was. Every control on the panel was affected, position, sweeps, envelopes, filter and the rest; the BRUNO106 and BROPHET panels were fine. *Why:* the Deluge only applied the tablet's panel moves when a BRUNO106 or BROPHET move was waiting, and the WAVE panel was never added to that check. *Learned:* the tablet holds a moved control for a moment, then shows what the Deluge says, so a move the Deluge ignores looks like a spring back, not like nothing happening.

- **v1.38: Stability.** No new features: this one is about older songs and staying up. It takes in the community's 18 fixes since 1.3.0, among them the freeze when a menu refuses to open, the undo crash in the note editor, crashes around deleted clips and stuck MIDI notes. It's now built as a release candidate, not a developer build, so the extra internal checks that stopped the Deluge with an error code on some older songs are left out, as on the official release. Older songs' delays work as they did: feedback follows the amount, automation included, until you set the feedback, and the delay stays on its single, lighter path. Older songs that use Bitcrush or Decimation always load as Classic. *Fixed:* switching from BRUNO CHORUS to another chorus, flanger, warble or dimension could burst; a modulated sample start offset stuttered on looping samples; deleting a kit clip during an Autofill could crash; Glass rebuilt everything it shows on every screen redraw, which could take longer than an audio buffer, and now does it at most 40 times a second. *Why:* reports of crashes, clicks and older songs sounding different. *Learned:* a developer build halts on checks the official release skips, so some of the crashes were the Deluge stopping itself.

- **v1.37: Master clip, SHIFT, Decay and Data.** Things from my other firmware, brought over. **Master clip** puts a clipper or limiter at the very end of the song (Soft, Tanh, Hard, Tape, Fold or Limit, with drive and a ceiling), with the curves from KALI SMASH's SQUASH section. **SHIFT** is KALI SMASH's three-band frequency shifter as a Mod FX type. Two new crush types: **Decay**, the dying BBD chip from Seal Eggs' BBD character, on a BBD-style clock, and **Data**, new for this build, which corrupts the sound as 16-bit words (removed in v1.39.3). *Why:* the Deluge's output had nothing between a clean mix and a harsh digital clip, and these had already proved themselves on the Kali and the Sealegs. *Learned:* a clipper's filters start from silence, and the processed sound runs a little late, so switching it on mid-song clicked; now the filters are primed with the last samples that went past, every type has the same latency, and on and off crossfade.

- **v1.36: WAVE panel.** With a wavetable synth selected, Glass draws the table as a stack of its frames, with the position knob's frame lit and every playing note moving through it, envelope and LFO sweeps included (see [WAVE panel](#wave-panel)). Drag on it to move the position; a 3D / 2D switch flattens it to one cycle. The oscillators' position, sweep amounts, level and pitch sit beside it, envelope 2, filter, amp envelope, fold, feedback, volume and reverb underneath, both ways like the other panels. The WAVE presets' **CUSTOM 3** is LFO 1's sweep of the position again, not Feedback: with the position on CUSTOM 2, the pair reads as where and how much. *Fixed:* 128 BROPHET programs and 9 DX7 voices played off C (BROPHET where the original's osc A sat on another note, DX7 where the transpose or the carriers did); each now plays C on C, its intervals kept. *Why:* a wavetable is a picture of the sound, so you should be able to see where you are in it. *Learned:* the 3D view was slow on a tablet because it drew all 64 frames, and a blurred glow, every time a note moved; now the stack is drawn once and only the moving lines after it.

- **v1.35: BROPHET panel.** With a BROPHET track selected, Glass shows a knob panel laid out like the Prophet: poly-mod, LFO, both oscillators, mixer, filter, both envelopes, master, then crush, deci, saturation, delay and reverb (see [BROPHET panel](#brophet-panel)), in a P8 or a P5 look. It works both ways, like the BRUNO106 panel. Turning a knob on the Deluge now shows on either panel right away: an open panel is checked on its own every 15 ms, and knob updates no longer wait behind a busy USB buffer for the preset browser when it isn't open. *Fixed:* the 85 BROPHET presets with vibrato had almost none, the same squared pitch cable as the KR-106 presets in v1.34. *Why:* the second engine on the panel pattern, so the next ones are mostly a table. *Learned:* the lag wasn't the tablet: the Deluge held every knob update back 100 ms whenever its send buffer was more than half full, waiting for room for a browser window that wasn't there.

- **v1.34: BRUNO106 panel.** With a BRUNO106 track selected, Glass shows a slider panel laid out like the Juno: LFO, DCO, HPF, VCF, VCA and envelope 1, then envelope 2, the chorus, drive, crush, decimation, saturation, delay and reverb on a second row (see [BRUNO106 panel](#bruno106-panel)). It works both ways: drag a slider and the Deluge moves as if you'd turned its knob, turn a knob and the slider follows. BRUNO CHORUS gets a Rate and a Depth, centred on each mode's own. *Fixed:* the 34 KR-106 presets with DCO vibrato had almost none; copying a BRUNO106 track reset its chorus mode to I. *Why:* a synth this hands-on wants faders, not one menu per setting. *Learned:* the Deluge squares any patch cable that goes to pitch, so small amounts stay small. Converted like a filter cable, KR-106's 4 semitones of vibrato came out at about 0.06 of a semitone; the cable needs the square root of the linear amount. The Deluge also deletes a patch cable when it reaches zero, so the panel remembers PWM's LFO / MAN switch and the envelope's polarity itself while their slider sits at the bottom.

- **v1.33: Synth browser inits and DX7 presets.** SHIFT + SYNTH now always has something on the audition pads: each type plays its init synth through the type list, the categories and the folder, a synth track plays its own patch on its own type, and BACK from the types puts the track back as it was. Your own inits go in `SYNTHS/INIT`. DX7 is now a type like the others, with six categories, 288 presets and a two-operator FM init. The 99 WAVE presets are rebuilt. Glass names each engine knob by its own control. *Fixed:* loading a DX7 voice from a cartridge copied 10 of each operator's 11 scaling settings, so its right-hand keyboard scaling kept the previous voice's; DX7 algorithms 4 and 6 with feedback now use the core that plays their feedback loop after a voice loads. *Why:* audition pads in the first two layers cancelled the picker, and some found it crashed there. *Learned:* the old WAVE presets all sat in the first 40% of their wavetables, where the Distorted tables are close to a sine and the PWM ones are dull, and every pad came from one family of tables. Measuring each table's brightness along its length and starting where it has body fixed them. If you had presets loose in `SYNTHS/DX7`, move them into a category.

- **v1.32: BRIBELUGE GLASS.** A phone or tablet second screen over USB (see [BRIBELUGE GLASS](#27-bribeluge-glass)). Also: ULTRAKIK and XIA on a single row from SHIFT + KIT, kit types in the order Kit, Cycles, LXR, GIN; the 303 as a synth type; affect all on any kit; the DX7 engine always on; synth categories LEAD first; the synth browser picks up where you left a category; 199 more BRUNO106 presets and 26 more LXR kits. *Fixed:* SHIFT + the pulse width pad on a sample oscillator flashed **CANT** before opening Start offset. *Why:* the 7-segment display shows four letters at a time, and a tablet next to it can show everything else. *Learned:* the 7-segment texts are stored once and shared: one **BASS** serves the synth category and Bass Probability, and **FX** is the end of "Kit FX". So Glass only spells a word out when it knows which setting asked for it, never by matching the letters. Menu items read whatever sound the editor last opened, and asking one for its name outside the editor froze the Deluge, so Glass reads settings straight from the sound.

- **v1.31: BRUNO106.** A Juno-style poly engine from Ultramaster KR-106, with its IR3109 filter in every LPF list, the Juno-106's HPF with bass boost on the track, and BRUNO CHORUS as a Mod FX type with its mode menu and an on / off pad. On BROPHET and BRUNO106, Mod rate and Mod depth are now the Deluge's vibrato, as on any synth. *Why:* the Juno sound next to BROPHET in the palette, at no more CPU a voice. *Learned:* KR-106's filter solves every stage's saturation with a Newton step, about 13 divides a sample, and the Deluge's A9 waits on each one: it cost about 2100 ns a voice. Keeping the feedback stage's saturation and running the four stages clean matched the original within 0.1 dB at normal levels and brought it to about 1300, and moving the DCO's phase to integers took out the float compares that stall the A9.

- **v1.30: Pan spread.** Each note of a poly synth takes its own place in the stereo field: alternating, by key, random or ping pong, on the PAN pad's second layer. *Why:* unison spread only spreads one note's copies, and I wanted a chord spread out like the Prophet '08's voices. *Learned:* the Deluge already had a path where each voice pans itself, used only when something is patched to Pan, so spread is that path plus one number per voice set at note-on.

- **v1.29: Knob button LEDs.** Pressing a shortcut pad blinks the button of the gold knob that edits the same setting, the reverse of the gold knob buttons flashing their pads. *Why:* to learn which pads sit on the knobs from either side. *Learned:* the knob layouts already live in one table per sound, so the lookup is twelve comparisons on a press and costs the audio nothing.
- **v1.28: BROPHET.** A two-oscillator poly engine from Pro-54, the open source port of NI's Pro-53, with its filter in every LPF list and all 512 Pro-53 programs in the synth browser. BRINGS and BROPHET now lay out on the OSC1, OSC2 and FM MOD pads by their labels, and glow purple. *Why:* Pro-54's release put a classic poly voice in the open, written for 2002 CPUs. *Learned:* Cmajor starts every variable at zero and C++ doesn't, so the first translation left two of sync's anti-aliasing terms holding junk. The first CPU pass took an 8-note chord from 64% to 59%; a second one, which swapped float compares for NEON tricks in the middle of the oscillator maths, measured slower and was rolled back.
- **v1.27: Crush types, BRINGS and scrolling names.** **Crush type** sets how Bitcrush and Decimation sound: Hard, Vintage, u-Law, Jitter, or Classic for the original. The BRIB synth type is now **BRINGS** (folder `SYNTHS/BRINGS`: rename yours), and 7-segment context menu options longer than four letters blink, then scroll. *Why:* the stock Decimation smoothed between samples, so turning it up sounded like closing a cheap low pass filter, and Bitcrush had only eight steps, a DC offset and volume drops. *Learned:* at half the knob, the stock Decimation had about 20 dB less top end above 6 kHz than a true sample and hold. Airwindows DeRez3 was considered and dropped: its curved rebuild between samples is smoother still.
- **v1.26: Synth browser and Feedback.** SHIFT + SYNTH became a full browser: type, then BASS, LEAD, PAD or MISC, then presets playing as you turn, with 99 wavetable presets on the free BVKER tables and 37 BRIBERING MODE presets, plus a tool to sort your own. New **Feedback** control on every synth. *Why:* the v1.16 picker (Deluge, DLFM, DX7) only loaded one folder's first preset, so finding a sound meant scrolling hundreds of files by name. *Learned:* the first WAVE presets had the filter half closed, which hid what makes each wavetable different, so they're wide open now except where the sweep is the sound (basses, plucks). Their CUSTOM 2 and 3 both moved the wavetable position and felt like one knob, so CUSTOM 3 became Feedback. If your default synth was DX7, pick it again: the setting's list changed.
- **v1.25: BRIBERING MODE.** A resonator synth engine on the DSP of Mutable Instruments Rings: five models, Bow and Poly. *Why:* Rings-style strikes and strings, polyphonic, inside the Deluge's own voices and FX. *Learned:* sympathetic and chord voices with four strings each cut out when four notes played at once, purely from CPU, so Poly trades voices for strings the way the module does: 4 voices of 2 strings by default, or 2 of 4.
- **v1.24: MIDI loop tracks.** LOOP tracks and ECHO. *Why:* a MIDI track sends what it receives straight back out, so looping a synth with local control on played every note twice.
- **v1.23: community firmware 1.3.0.** Rebuilt on the final 1.3.0 release, with its fixes; added MKIT, CV2 lock, Elektron P-locks and track types in song view; a kit row's MIDI out moved up the menu. *Fixed:* mono sequencer clips load whole again: from v1.2 to v1.22.2 loading one lost the rest of the clip and every clip after it (E044). *Learned:* some gear ignores a MIDI note that ends the moment it starts, so one-shot rows hold theirs for 12 ms.
- **v1.22.2: Gate out on one press.** GATE first in a row's menu, CV clips keep off the kit's gates, kick engines send full to the sidechain. *Why:* the gate took a menu dive, and a CV clip could fight a kit row for the same gate.
- **v1.22.1: 303 Drive and Decay.** Drive became an overdrive after the filter, and Decay changes the sound across its whole knob. *Learned:* driving DIRT's own clipper squashed the resonance and jumped in level, and Decay barely changed a 16th-note pattern above half way.
- **v1.22: DIRT and Gate out.** A saturating 303 filter, and kit rows on the gate outputs. *Why:* Open303 leaves the 303's filter saturation out, so high resonance rang clean instead of growling.
- **v1.21: ULTRAKIK.** A kick engine with sixteen presets. *Fixed:* songs with named kits came up CORRUPTED from v1.12, because the kit's name was read as its preset entry. Nothing on the card was damaged.
- **v1.20: Pad names.** A held shortcut pad scrolls its full name on the 7-segment display. *Why:* four-letter codes are hard to learn.
- **v1.19: Default instruments.** New tracks start as a chosen kit or synth; SELECT steps an LXR, Cycles or GIN kit through its presets.
- **v1.18: Cycles engines for less.** Sines from a lookup table, about a third to a quarter of the cost. *Learned:* working out every sine every sample was most of what the Cyc engines cost.
- **v1.17: Lighter on the CPU.** *Learned:* every voice carried the drum synths' memory whether it used it or not, about seven times a stock voice, so the Deluge cut notes on ordinary songs. Now only drum rows carry it, drum tails end at -72 dB, and quiet tails are cut first.
- **v1.16.3: No more freezes** when a busy song with a 303 ran out of CPU. *Learned:* the voice culling read from an empty voice list.
- **v1.16.2:** Pad Guides glow stays on with SHIFT held in a menu, and new synths no longer come up as an unsaved 303.
- **v1.16.1:** Saturation drive can go on a gold knob, be automated and MIDI learned; mono clips always play in scale mode.
- **v1.16: One drum pad layout.** Every engine's settings on MOD1 and MOD2 in one standard layout, Pad Guides, and the first synth instrument picker. *Why:* each engine had its own pad map to remember.
- **v1.15.1:** The mono sequencer grid no longer jumps an octave.
- **v1.15: Affect all.** Plus Custom 1 tune on preset kits, Cyc Kik and Perc Contour.
- **v1.14:** Drum synth settings in the mod matrix and automation view.
- **v1.13: GIN.** A PO-32 style drum voice with sixteen kits built in.
- **v1.12: Kit presets.** Cycles and LXR preset banks, rows added from empty pads, one drum envelope.
- **v1.11:** Cycles-style controls for the 303 and every drum engine; LXR and Cycles kits on SHIFT + KIT.
- **v1.10:** Delay tone, and feedback and tone on the delay pads.
- **v1.9:** Delay feedback on its own control. *Why:* the stock Amount set both how loud the echoes are and how many come back.
- **v1.8:** Cyc drum engines, one drum pad layout, Stumble on for new songs.
- **v1.7.1:** The mono sequencer grid follows octave transposes.
- **v1.7:** 303 synth and mono sequencer slide.
- **v1.6:** Sample start offset, ported from Owlet.
- **v1.5:** Saturation. *Why:* the stock saturation squashed hard at its lowest and got quieter as you turned it up.
- **v1.4:** Drum synth.
- **v1.3:** Endless Record.
- **v1.2:** Mono sequencer for synth, MIDI and CV tracks.
- **v1.1:** Kit pattern mode, Autofill and the swing shortcuts.
- **v1:** The community beta with Stumble swing.

[Back to top](#readme-top)

## Design and credit

Bribeluge stands on other people's work. The Deluge and its firmware were made by Rohan Hill and Synthstrom Audible, who open sourced the firmware. The [Deluge Community Firmware](https://delugecommunity.com/) this build is based on was written by [its contributors](https://github.com/SynthstromAudible/DelugeFirmware/graphs/contributors): volunteers who spent years getting the code to a point where additions like these are possible. Everything in the firmware that isn't described here is theirs.

The additions described here were designed by [thisisbribery](https://github.com/thisisbribery), on these sources:

- **The swing styles** came out of a swing visualiser built to study and sketch shuffle timings ([stolperbeats_v2](https://www.thisisbribery.com/stolperbeats/visualiser/)). DEEP, SQEZ and FOLD are original designs. HOPP follows the well-known MPC and Linn swing ladder (around 54, 58, 62, 66 and 71%), placed on whole ticks the way a 96 PPQN drum machine would.
- **Autofill's five fills** were first designed and played as an experimental mod on my own Stolperbeats module, then ported here.
- **The Mono sequencer** is an original design for writing basslines on the Deluge.
- **Endless Record** reuses the Deluge's own linear recording, started from the RECORD button while playing.
- **Saturation** is an original design: five antialiased curves on a single drive control with no level compensation, so it behaves like an overdriven input stage.
- **The 303 synth's** voice is ported from [Open303](https://github.com/RobinSchmidt/Open303) by Robin Schmidt (MIT licence), in single precision so it runs on the Deluge. Its Deluge integration, controls and the mono sequencer's slide steps were designed for this build, and so is the DIRT filter: Open303's filter with a saturating input stage added. 303 V2 is this build's own code on the same engine, after measurements and circuit figures published by [digix0x](https://github.com/connortreacy/digix0x); none of its code or data is in Bribeluge. Making up some level as the cutoff closes is an idea from op1-workshop's BLOT.
- **Gate out** is an original design for this build, using the Deluge's own gate outputs. A kit row's MIDI out is the community firmware's own; v1.23 moves it up the menu and holds one-shot notes long enough to be seen.
- **MIDI loop tracks** are an original design for this build, on the Deluge's own MIDI tracks and Endless Record.
- **BRIBERING MODE's** resonators, exciters and models are ported from the open source firmware of [Mutable Instruments Rings](https://github.com/pichenettes/eurorack) by Emilie Gillet (MIT licence), with its copyright and licence notice kept in the source. The port runs one Rings voice per Deluge voice at 44.1 kHz, rewritten on NEON for the Deluge's CPU. Its Deluge integration, controls, Bow and Poly were designed for this build.
- **MIDI kits, CV2 lock, Elektron P-locks and the song view track types** are original designs for this build. MKIT rows are the Deluge's own MIDI rows; Elektron P-locks keep locks to their steps using the Deluge's own automation. Elektron is named for the behaviour only; no Elektron code or data is used.
- **The sample start offset** is ported from the open source [Owlet Deluge firmware](https://github.com/owlet-labs/DelugeFirmware) (GPL-3.0). This build adds saving the offset with songs and presets, the 7-segment menus, automation view support and the pulse width pad shortcut, and leaves out Owlet's other sampler features.
- **Affect all** is an original design: a temporary snapshot of a clip, a kit that every drum moves through together, or a whole song that every track moves through together, put back in time.
- **Pad Guides, the standard drum pad layout and the synth browser** are original designs for this build. The browser reuses the Deluge's own preset browsing.
- **Feedback** is an original design for this build, inside the Deluge's own filters.
- **BROPHET's** oscillators, poly mod, mixer and filter are ported from [Pro-54](https://github.com/cmajor-lang/cmajor/tree/main/examples/patches/Pro54) by Cmajor Software (GPL-3.0), which opened up Native Instruments' Pro-53; its copyright and licence notice are kept in the source. The 512 programs come from the preset bank Pro-54 ships, converted for the Deluge. The Deluge integration, controls, drive and the 24 BRIB presets were made for this build.
- **BRUNO106's** DCO, IR3109 filter, HPF with bass boost and BBD chorus are ported from [Ultramaster KR-106](https://github.com/kayrockscreenprinting/ultramaster_kr106) by Karl LaRocca (GPL-3.0); its copyright and licence notice are kept in the source. The filter's stages run without their per-stage saturation, and the chorus leaves out KR-106's modelled noise, clicks and hum. The Deluge integration, controls, BRUNO CHORUS as a Mod FX type and 13 of the presets were made for this build; the other 199 are converted from the preset data KR-106 ships (its factory bank and David Churcher's patch library), under the same GPL-3.0.
- **BROOG's** oscillators, mixer, noise, modulation depths and ladder filter follow the laws of [CA-72](https://github.com/idlefoundry/ca-72) by Idle Foundry Ltd. (GPL-3.0-or-later): the light voice its authors fitted to their circuit model of the Minimoog Model D. The waveform shapes, levels, ranges, frequency dials, mixer law, noise bands, modulation depths and the filter's emphasis, corner, passband, ring level and input stage are CA-72's; the one-sample ladder solve, the Deluge integration, the controls, the Bribe mods (sync, FM 3>1, slop), Glass panel and the 22 presets were made for this build.
- **The 303's 2x decimator (v1.64)** is a polyphase IIR halfband after Laurent de Soras' [hiir](http://ldesoras.free.fr/prod.html#src_hiir) design (WTFPL), its coefficients worked out with hiir's method for this build.
- **Saturation and crush (v1.63)** use the NEON layout (two vectors worked side by side) from [m-m-adams](https://github.com/m-m-adams)' smooth saturation, bitcrush and decimation for the community firmware ([#5448](https://github.com/SynthstromAudible/DelugeFirmware/pull/5448), merged after v1.3.0), itself built on Bribeluge's TAPE saturation, mu-law crush and sample and hold. Bribeluge keeps its own curves, antialiasing and crush types.
- **Performance (v1.62)** ports these community firmware changes by [m-m-adams](https://github.com/m-m-adams), merged after v1.3.0: cold code in SDRAM ([#5387](https://github.com/SynthstromAudible/DelugeFirmware/pull/5387), its linker rules unchanged), skipping FX for silent outputs ([#5247](https://github.com/SynthstromAudible/DelugeFirmware/pull/5247)), culling from the predicted render margin ([#5277](https://github.com/SynthstromAudible/DelugeFirmware/pull/5277), [#5280](https://github.com/SynthstromAudible/DelugeFirmware/pull/5280), [#5347](https://github.com/SynthstromAudible/DelugeFirmware/pull/5347)), GRAIN's countdown ([#5384](https://github.com/SynthstromAudible/DelugeFirmware/pull/5384)), the reverb sleeping once its output is quiet ([#5385](https://github.com/SynthstromAudible/DelugeFirmware/pull/5385)), the vectorised Freeverb, branchless compressor and faster crush ([#5269](https://github.com/SynthstromAudible/DelugeFirmware/pull/5269)), the NEON delay ([#5148](https://github.com/SynthstromAudible/DelugeFirmware/pull/5148)) and the faster kit row lookups from the same work. Bribeluge's own parts of v1.62 are the SDRAM placement of its extra screens, Glass and preset code, the open filter skip, whole-message USB sysex, and the BRUNO106, BROPHET, BROOG and CYCLES rewrites. Each is credited in its commit in the [source](https://github.com/thisisbribery/DelugeFirmware/commits/bribes-v1.62).
- **USB audio** is the community firmware's, written by [m-m-adams](https://github.com/m-m-adams) ([#5055](https://github.com/SynthstromAudible/DelugeFirmware/pull/5055), [#5061](https://github.com/SynthstromAudible/DelugeFirmware/pull/5061), [#5185](https://github.com/SynthstromAudible/DelugeFirmware/pull/5185)) and merged after v1.3.0; this build brings it in ahead of a community release. From v1.77 it's the merged version whole: the multitrack buses ([#5307](https://github.com/SynthstromAudible/DelugeFirmware/pull/5307)), the fully DMA driven transport ([#5468](https://github.com/SynthstromAudible/DelugeFirmware/pull/5468), building on Katherine's DMA audio work), the computer's volume control ([#5337](https://github.com/SynthstromAudible/DelugeFirmware/pull/5337)), the smart monitor setting ([#5324](https://github.com/SynthstromAudible/DelugeFirmware/pull/5324)) and the USB MIDI detach fix ([#5138](https://github.com/SynthstromAudible/DelugeFirmware/pull/5138)), all by m-m-adams, plus the interrupt handler that saves the floating-point registers ([#5052](https://github.com/SynthstromAudible/DelugeFirmware/pull/5052), Sean Ditny). The multitrack mode grew out of [USB Multitrack Audio 2.0](https://github.com/sticknobills/DelugeFirmware/releases/tag/USB-Multitrack-Audio) by [sticknobills](https://github.com/sticknobills), which Bribeluge carried from v1.55 to v1.76. Each keeps its own commits, under their names, in the [source](https://github.com/thisisbribery/DelugeFirmware/commits/bribes-v1.77). Glass's USB block and the loading of older Bribeluge songs were made for this build.
- **Master clip** and **SHIFT** are ported from KALI SMASH, my own firmware for the dsp.coffee Kali, and relicensed under GPL-3.0 for this build: the clip curves from its SQUASH section, run here at twice the sample rate, and the frequency shifter from its MOTION section, rebuilt for 44.1 kHz. Its Hilbert pair is Olli Niemitalo's published allpass design. The limiter, the click-free switching and the Deluge integration were made for this build.
- **VOID** is ported from one mode of David Braun's six-mode delay-reverb model in the [Faust libraries](https://github.com/grame-cncm/faustlibraries) (reverbs.lib, MIT licence), with its licence notice kept in the source, rewritten in C++ to run in blocks on the Deluge's processor. The damping inside the loop, the controls and the Deluge integration were made for this build.
- **The stutter modes'** micro-loop engine is Seal Microloops from Seal Eggs, my own firmware for the Sealegs, relicensed under GPL-3.0 for this build. Running it on the Deluge's stutter knob, its memory and MIX were made for this build.
- **The Decay crush type's** sputters, stutters and sags and its level-riding grit come from the BBD character in Seal Eggs, my own firmware for the Sealegs, relicensed under GPL-3.0 for this build; its BBD clock is an original design for this build.
- **Crush types** are an original design for this build. u-Law uses the segmented μ-law companding of the G.711 telephone standard, the scheme Mutable Instruments Clouds and Beads use for their lo-fi modes.
- **The WAVE presets** were made for this build and play the free [BVKER Custom Wavetables](https://bvker.com/free-serum-wavetables/) pack, which isn't included here: all credit for the wavetables goes to BVKER. The BRINGS presets were made for this build.
- **The DX7 presets** are voices from the DX7 patch collection on [Dave Benson's DX7 page](https://homepages.abdn.ac.uk/d.j.benson/pages/html/dx7.html), converted for the Deluge's DX7 engine. The first are Yamaha's original DX7 ROM cartridges, and the sounds belong to Yamaha and the collection's patch authors. The picker's DX7 init was made for this build.
- **Delay feedback and tone** are small changes to the Deluge's own delay: each echo is scaled twice, once for what you hear and once for what goes back into the delay, and passes through a one-pole DJ filter on its way out of the delay line.
- **The Cycles presets** are my own Model:Cycles kits, made on my own machine and converted for the Cyc engines.
- **The LXR presets** are sixteen kits by **Hrtl**, released free by Erica Synths for the LXR-02 ([Fresh kits and patterns for the LXR-02 from Hrtl!](https://www.ericasynths.lv/news/fresh-kits-and-patterns-lxr-02-hrtl/), [Hrtl on SoundCloud](https://soundcloud.com/hrtl)), ten kits by **EntropiaLabs** from [ELABS RLX](https://github.com/mcamaradev/ELABS-RLX-02-LXR02-CLONE-VST) (GPL-3.0), both converted for the drum synth, and sixteen kits made for this build. Credit for those sounds goes to Hrtl and EntropiaLabs.
- **CHOP's** stretch is ported from [alphaminus](https://github.com/alphaminus)'s [DelugeFirmwareAkaiStyle](https://github.com/alphaminus/DelugeFirmwareAkaiStyle) fork of the community firmware (GPL-3.0), renamed, made per sample and switchable while playing, with its length as a parameter. It needs two community firmware time stretch fixes by [m-m-adams](https://github.com/m-m-adams), merged after v1.3.0 and ported here: [#5273](https://github.com/SynthstromAudible/DelugeFirmware/pull/5273) and [#5292](https://github.com/SynthstromAudible/DelugeFirmware/pull/5292).
- **Performance (v1.80)** builds on the community firmware's own speedups, all by [m-m-adams](https://github.com/m-m-adams) and brought in in full or in part, some of them in earlier versions: the voice queue and start budget ([#5340](https://github.com/SynthstromAudible/DelugeFirmware/pull/5340)), predicting overload before dropping voices ([#5277](https://github.com/SynthstromAudible/DelugeFirmware/pull/5277), [#5280](https://github.com/SynthstromAudible/DelugeFirmware/pull/5280), [#5347](https://github.com/SynthstromAudible/DelugeFirmware/pull/5347)), the ladder filters and cached filter settings ([#5160](https://github.com/SynthstromAudible/DelugeFirmware/pull/5160), [#5248](https://github.com/SynthstromAudible/DelugeFirmware/pull/5248)), the oscillator loop and unison spread ([#5216](https://github.com/SynthstromAudible/DelugeFirmware/pull/5216), [#5375](https://github.com/SynthstromAudible/DelugeFirmware/pull/5375)), skipping effects and reverb while silent ([#5247](https://github.com/SynthstromAudible/DelugeFirmware/pull/5247), [#5385](https://github.com/SynthstromAudible/DelugeFirmware/pull/5385)), delay, Freeverb and effect loops ([#5148](https://github.com/SynthstromAudible/DelugeFirmware/pull/5148), [#5269](https://github.com/SynthstromAudible/DelugeFirmware/pull/5269)), rarely used code moved out of fast memory ([#5387](https://github.com/SynthstromAudible/DelugeFirmware/pull/5387)) and the Render headroom page ([#5384](https://github.com/SynthstromAudible/DelugeFirmware/pull/5384)).
- **Stability (v1.79)** is the community firmware's work, each fix brought in as its own commit, under its author's name where it went in whole: the [1.3.1 release](https://github.com/SynthstromAudible/DelugeFirmware/compare/v1.3.0...v1.3.1), then, merged after it, fixes by [m-m-adams](https://github.com/m-m-adams) ([#5376](https://github.com/SynthstromAudible/DelugeFirmware/pull/5376), [#5377](https://github.com/SynthstromAudible/DelugeFirmware/pull/5377), [#5500](https://github.com/SynthstromAudible/DelugeFirmware/pull/5500), [#5501](https://github.com/SynthstromAudible/DelugeFirmware/pull/5501), [#5508](https://github.com/SynthstromAudible/DelugeFirmware/pull/5508), [#5509](https://github.com/SynthstromAudible/DelugeFirmware/pull/5509), [#5513](https://github.com/SynthstromAudible/DelugeFirmware/pull/5513), [#5514](https://github.com/SynthstromAudible/DelugeFirmware/pull/5514), [#5515](https://github.com/SynthstromAudible/DelugeFirmware/pull/5515), [#5524](https://github.com/SynthstromAudible/DelugeFirmware/pull/5524)), [seangoodvibes](https://github.com/seangoodvibes) ([#5147](https://github.com/SynthstromAudible/DelugeFirmware/pull/5147), [#5426](https://github.com/SynthstromAudible/DelugeFirmware/pull/5426), [#5428](https://github.com/SynthstromAudible/DelugeFirmware/pull/5428), [#5436](https://github.com/SynthstromAudible/DelugeFirmware/pull/5436), [#5439](https://github.com/SynthstromAudible/DelugeFirmware/pull/5439), [#5442](https://github.com/SynthstromAudible/DelugeFirmware/pull/5442), [#5456](https://github.com/SynthstromAudible/DelugeFirmware/pull/5456), [#5484](https://github.com/SynthstromAudible/DelugeFirmware/pull/5484), [#5485](https://github.com/SynthstromAudible/DelugeFirmware/pull/5485), [#5486](https://github.com/SynthstromAudible/DelugeFirmware/pull/5486)), [gismya](https://github.com/gismya) ([#5370](https://github.com/SynthstromAudible/DelugeFirmware/pull/5370), [#5371](https://github.com/SynthstromAudible/DelugeFirmware/pull/5371)) and [m0nkmaster](https://github.com/m0nkmaster) ([#5206](https://github.com/SynthstromAudible/DelugeFirmware/pull/5206)).
- **AUTOSLICE** is an original design for this build, built on the sample start offset ported from the [Owlet Deluge firmware](https://github.com/owlet-labs/DelugeFirmware). It brings in two community firmware kit slicer fixes by [gismya](https://github.com/gismya), merged after v1.3.0, as their own commits under their name: [#5452](https://github.com/SynthstromAudible/DelugeFirmware/pull/5452) and [#5454](https://github.com/SynthstromAudible/DelugeFirmware/pull/5454).
- **BRASH101** is original code for this build. Its oscillator and filter are built on BRUNO106's (from Karl LaRocca's [Ultramaster KR-106](https://github.com/kayrockscreenprinting/ultramaster_kr106), GPL-3.0), with the SH-101's resonance loop worked out from its service manual, and [bk40-home/sh101-vcf](https://github.com/bk40-home/sh101-vcf) read as a reference for it. The SH-101's sub modes and mixer come from its service manual; [joebritt/SH101_Disassembled](https://github.com/joebritt/SH101_Disassembled), [simozzer/Mz101](https://github.com/simozzer/Mz101) and [charCulbert/picoh-101](https://github.com/charCulbert/picoh-101) were read for facts only. No code from them is used.
- **CHIP** is original code for this build, from the chips' published behaviour. COMBO's four combined waveforms are the 8580 tables that [reSID](https://github.com/libsidplayfp/resid) by Dag Lem sampled from a real chip (GPL-2.0-or-later), and the CHIP filter follows reSID's notes on the SID filter without taking its code. No chip ROM is used. The presets and Glass panel were made for this build.
- **BRIBERSAW** is original code for this build: band limited saws (differentiated parabolic waves), after the supersaw of Roland's JP-8000, the Hypersaw of the Access Virus and the Ripsaw and Chainsaw of Acid Rain Technology. No code or data from any of them is used.
- **BR-OTT** is an original design for this build, after the classic over-the-top three band smash that squeezes down and lifts up at once: written fresh, and tuned by ear on a Deluge.
- **The FM-1 satellite** on the Deluge's side was made for this build. BribeFM1, the firmware on the FM-1, is built on [FMini-1](https://github.com/ruppert/fmini-1) by Guilherme Ruppert, itself a fork of [Felucca](https://github.com/hugelton/Felucca) by Leo Kuroshita (GPL-3.0), and runs this firmware's synths on it. Its source and full credits are at [thisisbribery/bribefm1](https://github.com/thisisbribery/bribefm1).
- **BRIBELUGE GLASS** is an original design for this build: a web page on Web MIDI, and SysEx messages the firmware sends next to the community firmware's display mirror.
- **The drum synth's** layout, controls and Deluge integration were designed for this build. Its kick / tom, snare and cymbal / hat voices are a modified version of the drum voices in the open source LXR-02 firmware by Erica Synths (GPL-3.0). DXIA and DIIA were written from scratch, from the manuals and published descriptions of Noise Engineering's BIA and IIA modules, first for the Elektron Model:Cycles and then ported to the Deluge. The Cyc engines are original code, modelled on how the Model:Cycles and Syntakt machines respond, measured knob by knob; no Elektron code or data is used.
- **TRIBE** is original code for this build. Both ends of every voice were fitted, by rendering and measuring, to free recordings of a real TR-808 (Michael Fischer, 1994) and TR-909 (Rob Roy, 1995); the recordings were only measured and nothing of them is included. It was checked against open source models of both machines (9W9, Drum9, iO-808, Niner), with no code from them, and its extras follow the published descriptions of Hexinverter's Mutant BD9, Mutant Bassdrum and Mutant Snare.
- **GIN's** voice is ported from the MIT licensed synthesis core of [GIN by SquareWave Studio](https://github.com/squarewave-studio/op1-mods) and [libpo32 by Eric Lewis](https://github.com/ericlewis/libpo32), with their copyright and licence notices kept in the source. The sixteen GIN kits, the controls and the Deluge integration were made for this build; GIN's own factory kits are not used.
- **The ideas behind the swing, pattern and fill features were inspired by the Stolperbeats Eurorack module by [Making Sound Machines](https://makingsoundmachines.com/stolperbeats/),** which shuffles beats on tuplet grids and stores patterns in banks. None of its firmware, timing tables, factory timings (Trip, Shake, Push and Clave) or factory patterns are used or included here.

[Back to top](#readme-top)

## Not affiliated or endorsed

This is an independent, unofficial project. It is not affiliated with, endorsed by or supported by **Making Sound Machines**, **Synthstrom Audible**, **Erica Synths**, **Hrtl**, **EntropiaLabs**, **Elektron**, **Roland**, **SquareWave Studio**, **Teenage Engineering**, **M-VAVE**, **Sonic Charge**, **Mutable Instruments**, **Native Instruments**, **Noise Engineering**, **Cmajor Software**, **Sequential**, **Karl LaRocca (Ultramaster KR-106)**, **Idle Foundry**, **Moog Music**, **dsp.coffee**, **Michigan Synth Works**, **Hexinverter**, **BVKER**, **Akai Professional**, the **reSID** authors or the makers of the SID, NES, POKEY or AY-3-8910 chips (MOS Technology, Commodore, Nintendo, Atari and General Instrument). Stolperbeats is a product of Making Sound Machines, the Deluge is a product of Synthstrom Audible, the LXR-02 is a product of Erica Synths, the Model:Cycles and Syntakt are products of Elektron, the TB-303, Juno-106, TR-808 and TR-909 are products of Roland, the Mutant drum modules are products of Hexinverter, the OP-1 and PO-32 are products of Teenage Engineering, Rings is a product of Mutable Instruments, Pro-53 is a product of Native Instruments, the Prophet-5 is a product of Sequential, the Minimoog is a product of Moog Music, the Kali is a product of dsp.coffee, and the Sealegs is a product of Michigan Synth Works. All trademarks belong to their owners. No rights to the Erica Synths, LXR or LXR-02 trademarks are granted.

Use it at your own risk, and please don't contact Making Sound Machines, Synthstrom Audible, Erica Synths, Elektron, Roland, SquareWave Studio, Teenage Engineering, Mutable Instruments, Native Instruments, Noise Engineering, Cmajor Software, Sequential, Karl LaRocca, Idle Foundry, Moog Music or BVKER for help with this build.

[Back to top](#readme-top)

## Source code

The Deluge firmware is free software under the GNU General Public License v3, and so is this build.

The complete source of every release is published in three places:

- **The source repo:** [thisisbribery/DelugeFirmware](https://github.com/thisisbribery/DelugeFirmware/tree/bribes), a fork of the community firmware that keeps its full history and contributors. This is the link to share as Bribeluge's source. Branch `bribes` has every change since the first release as separate commits, and each release is tagged (`bribes-v1.32` onwards). Compare it with the community repo: [all Bribes changes against v1.3.1](https://github.com/SynthstromAudible/DelugeFirmware/compare/v1.3.1...thisisbribery:DelugeFirmware:bribes).
- **In this repo:** [`source/DelugeFirmware`](source/DelugeFirmware) is a git submodule pinned to the exact commit each bin was built from. Clone with `git clone --recursive https://github.com/thisisbribery/deluge-bribes-v1.git` to get it all.
- **Download:** the full source tree as a `.tar.gz`, next to the bin on each [release](https://github.com/thisisbribery/deluge-bribes-v1/releases).

The same changes as a single patch on the official firmware:

- **Base:** [SynthstromAudible/DelugeFirmware](https://github.com/SynthstromAudible/DelugeFirmware) at the `v1.3.1` tag (commit `19ac773c8`, community firmware 1.3.1). From v1.23 to v1.78 it was the `v1.3.0` tag. Up to v1.22.2 the base was commit `a616dd8e`, the 1.3 beta.
- **Changes:** [`source/stumble-swing.patch`](source/stumble-swing.patch)

To build it yourself (or check out `v1.3.1` from the official repo and `git apply` the patch):

```bash
git clone -b bribes https://github.com/thisisbribery/DelugeFirmware.git
cd DelugeFirmware
./dbt configure
./dbt build release
```

The firmware is written to `build/Release/deluge.bin`.

### Measuring CPU and memory

For anyone working on the firmware's performance. From v1.49, over USB, the Deluge streams its render load, its slowest render, voices playing and voices cut, free on-chip RAM and SDRAM, the time each engine's voices take, and the time spent in each part of the render (kit rows, kit FX, reverb, song FX and the rest). It can also list every block of memory in use, grouped by size. Nothing is sent or timed unless a computer asks for it.

From v1.62, CPU reports go over USB whole or not at all, so none arrive cut short. v1.62's before and after figures came from three test songs run three times each on v1.61, v1.62 and the community firmware v1.3.0 (with the same CPU stream added): the headline figures are in the [v1.62 changelog](#changelog). v1.63's figures came from the same three songs, run three times each on v1.62 and v1.63. v1.64's came from the same songs plus a fourth with one case per engine, run twice each, with every new piece of code timed against v1.63's on the same build before it was kept. v1.80's are on the [performance page](https://www.thisisbribery.com/bribeluge/performance/), with how each was tested.

[`tools/deluge_bench.py`](tools/deluge_bench.py) reads it on a computer (Python 3 with `mido` and `python-rtmidi`): a live readout, a timed run that starts the song and saves the results, a voice count sweep, memory snapshots and maps per kit with the difference between two, and a before and after comparison of two builds on the same song. The protocol is at the top of the script.

[Back to top](#readme-top)

## Licence

GNU General Public License v3.0. See [LICENSE](LICENSE).

[Back to top](#readme-top)
