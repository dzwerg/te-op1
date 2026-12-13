# DZ VL-1 SYNTH v0.1

Native OP-1 field synth-engine preset approximations inspired by the ten VL-1 waveform types.
**NOT exact Casio VL-1 ROM/chip emulations; NO one-note audio samples.**
The original five switch-selectable voices are 01-05; the five ADSR-only waveform choices are 06-10.

## Build (Windows 11)
1. Unzip this entire folder into `C:\Users\daten\te-op1\DZ-VL1-BANK`.
2. Double-click BUILD-DZ-VL1.cmd (or from PowerShell run: `py -3 .\DZ-VL1-BANK\build-DZ-VL1.py`).
3. Generated, validated AIF files appear under `DZ-VL1-BANK\build\`.

Does NOT connect to or modify your OP-1 field. Will never overwrite existing AIF output.

## Transfer separately, after you have inspected the results
At the PowerShell prompt in `C:\Users\daten\te-op1`, with OP-1 field on MTP:

```
.\mondo.exe op1 mkdir synth/DZVL1
Get-ChildItem .\DZ-VL1-BANK\build\*.aif | ForEach-Object { .\mondo.exe op1 push $_.FullName synth/DZVL1 }
```

Only sends new files; no -f overwrite flag. Your existing 8 synth slots remain untouched.
In the OP-1 Synth Browser, look under your `DZVL1` user folder.

## Mapping

| No | Name | OP-1 Engine | Idea |
|----|------|-------------|------|
| 01 | PIANO | PULSE | ~70%-Pulswelle, kurz ausklingend |
| 02 | FANTASY | PULSE | Rechteckklang, eine Oktave hoeher |
| 03 | VIOLIN | DSYNTH | Mehrfachimpuls-Naeherung, leichtes Vibrato |
| 04 | FLUTE | PULSE | Schlichte Rechteckwelle, weicher als Fantasy |
| 05 | GUITAR1 | PULSE | Zwei-Puls-Naeherung, gezupft |
| 06 | GUITAR2 | DSYNTH | Drei-Puls-Naeherung, gezupft |
| 07 | HORN | PULSE | Schmale Pulswelle, naeselnd |
| 08 | ELECTRO1 | PULSE | Piano-Wellenform mit rechteckiger Pitch-Modulation |
| 09 | ELECTRO2 | PULSE | Fantasy-Wellenform mit rechteckiger Pitch-Modulation |
| 10 | ELECTRO3 | DSYNTH | Violin-Wellenform mit rechteckiger Pitch-Modulation |


## Technical limitations
- All sounds use native OP-1 synth oscillators with monophonic ADSR.
- Pulse shapes and stepped Casio envelopes are approximations, not replays of actual chip tables.
- Electro 1-3: LFO square-wave pitch modulation approximates octave switching; real VL-1 timing and depth differ.
- Preset parameters were chosen as initial sound-design settings, not calibrated against hardware recordings.
- `mondo test` validates file format, not acoustic fidelity. Hardware audition + adjustments are needed.
- The included JSONs follow the alphabetical key ordering documented by jstnfst/te-op1.

Sources:
https://github.com/jstnfst/te-op1
https://syntherjack.net/casio-vl-1-secrets/
https://trickartt.com/notes/wp-content/uploads/2019/03/Casio-VL-TONE-VL-1-Manual.pdf
