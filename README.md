# Brownian Mouse

**▶ Play it online: <https://zazzooo.github.io/brownian-mouse/>**

A browser instrument inspired by **Music Mouse** (Laurie Spiegel, 1986), where the mouse is replaced by a curve: Brownian motion, Ornstein-Uhlenbeck, the Lorenz attractor, stock prices…

Three instruments play together at the same tempo:

| Panel | What it plays |
|---|---|
| **Main** | the curve (X/Y) |
| **Derivative** | the velocity of the main cursor |
| **2nd derivative** | the acceleration |

Each panel has its own voices (1–4), articulation (legato/staccato), treatment, timbre, octave, volume and a *detune* in semitones outside the scale to create dissonance. Mode, pattern, transpose and tempo are shared; the *Articulation (all)* menu and the `L` key set the articulation of all three panels at once.

## How to use it

Open the [online link](https://zazzooo.github.io/brownian-mouse/), or open `index.html` locally in a browser (Chrome recommended), and press **Play** or **Space**. Nothing to install: Tone.js and the piano samples are loaded from a CDN.

### Curves
On startup a gallery shows every curve with a live preview: pick the starting one and the app computes its derivative and second derivative in real time. The **Curves…** button reopens the gallery at any time.

- **Random processes**: Ornstein-Uhlenbeck, Brownian motion, Lévy flight, synthetic stock (GBM), two correlated synthetic stocks
- **Chaotic attractors**: Lorenz, Rössler, Aizawa, Thomas, Halvorsen, Chua's circuit
- **Oscillators**: double pendulum, forced Duffing, Van der Pol, Lissajous
- **Maps and fractals**: Hénon map, logistic map, Clifford attractor, Weierstrass function
- **Your data**: a stock from a CSV (`Close` column, e.g. a Yahoo Finance or stooq.com export) or two CSVs aligned by date, one per axis

The earlier version, without the gallery, is kept under the `v1.0` tag.

### Keyboard
| Keys | Action |
|---|---|
| `Space` | play / stop |
| `1`–`4` · `Shift`+`1`–`4` · `⌥`+`1`–`4` | voices of main · derivative · 2nd derivative |
| `Q` `W` `E` `R` (+ same modifiers) | treatment: chord, arpeggio, line, improvise |
| `Z` `X` `C` | toggle the three panels on / off |
| `A` `S` `D` `F` `G` `H` | mode: chromatic, octatonic, middle eastern, diatonic, pentatonic, quartal |
| `P` · `[` `]` | pattern on/off · change pattern |
| `,` `.` · `↑` `↓` | transpose · tempo |
| `M` · `L` · `0` | parallel/contrary motion · legato/staccato on all panels · reset curve |

### MIDI
With MIDI output (Web MIDI, Chrome): main on channels 1–4, derivative 5–8, 2nd derivative 11–14. On macOS you can use the IAC driver to send the notes to a DAW.

## Credits
- Original concept: *Music Mouse – An Intelligent Instrument*, Laurie Spiegel (1986).
- Harmonic modes and patterns derived from Tero Parviainen's web reconstruction: <https://teropa.info/musicmouse/>.
- Audio: [Tone.js](https://tonejs.github.io/), Salamander Grand Piano samples.
