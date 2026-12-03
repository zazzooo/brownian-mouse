# Brownian Mouse

**▶ Play it online: <https://zazzooo.github.io/brownian-mouse/>**

A browser instrument inspired by **Music Mouse** (Laurie Spiegel, 1986), where the mouse is replaced by a curve: Brownian motion, Ornstein-Uhlenbeck, the Lorenz attractor, stock prices…

Four instruments play together, each on its own rhythm over the same tempo:

| Panel | What it plays |
|---|---|
| **Integral** | the accumulated curve: moves slowly, plays the bass |
| **Main** | the curve (X/Y) |
| **Derivative** | the velocity of the main cursor |
| **2nd derivative** | the acceleration |

Each panel has its own voices (1–4), rhythm (1/2 to 1/16 triplet), *min jump* (a voice sounds only if its new note is at least N semitones from the last one it played), articulation (legato/staccato), treatment, timbre, octave, volume and a *detune* in semitones outside the scale to create dissonance. There are 15 timbres: piano, FM synth, organ, e-piano, pluck, harp, marimba, bell, warm pad, strings, glass, bass, sub bass, acid and a tuned drum. Mode, pattern, transpose and tempo are shared; the *Articulation (all)* menu and the `L` key set the articulation of all four panels at once.

### Velocity
*Velocity* is how hard each note is played: louder and brighter, or softer and darker. The **Velocity** menu chooses what drives it:
- **3rd dimension** (default): the curve's third component, such as Lorenz *y* or the volatility of the synthetic stock. Curves without one use the acceleration.
- **Curve speed**: how fast the curve is moving.
- **Distance from centre**: loud at the edges, soft in the middle.
- **Flat**: every note at the same strength.

### 3D view
The **3D view** button (or `T`) opens a perspective view of the curve while the music keeps playing. You can drag to rotate it and scroll to zoom. It shows:
- the trail, with a dot wherever a panel played a note, coloured by panel;
- the cursor, which flashes on each note;
- the velocity and acceleration as arrows.

There are three spaces to choose from:
- **Native 3D**: the curve's own three dimensions. Attractors, Brownian motion, Ornstein-Uhlenbeck and Lévy flight in 3D, Lissajous, Weierstrass, the double pendulum, Duffing, and the synthetic stocks with volatility or spread.
- **Phase space**: value, velocity and acceleration, the same quantities the panels play. It works for every curve.
- **Delay embedding**: the value now, τ earlier and 2τ earlier (Takens). It rebuilds the shape of the system from a single series, for example a stock from CSV.

## How to use it

Open the [online link](https://zazzooo.github.io/brownian-mouse/), or open `index.html` locally in a browser (Chrome recommended), and press **Play** or **Space**. Nothing to install: Tone.js and the piano samples are loaded from a CDN.

### Curves
On startup a gallery shows every curve with a live preview: pick the starting one and the app computes its integral, derivative and second derivative in real time. The **Curves…** button reopens the gallery at any time.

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
| `1`–`4` · `Shift`+`1`–`4` · `⌥`+`1`–`4` · `⌃`+`1`–`4` | voices of main · derivative · 2nd derivative · integral |
| `Q` `W` `E` `R` (+ same modifiers) | treatment: chord, arpeggio, line, improvise |
| `Z` `X` `C` `V` | toggle the 2nd derivative, derivative, main and integral panels |
| `A` `S` `D` `F` `G` `H` | mode: chromatic, octatonic, middle eastern, diatonic, pentatonic, quartal |
| `P` · `[` `]` | pattern on/off · change pattern |
| `,` `.` · `↑` `↓` · `T` | transpose · tempo · 3D view |
| `M` · `L` · `0` | parallel/contrary motion · legato/staccato on all panels · reset curve |

### MIDI
With MIDI output (Web MIDI, Chrome): main on channels 1–4, derivative 5–8, 2nd derivative 11–14, integral 16 (all voices). On macOS you can use the IAC driver to send the notes to a DAW.

## Credits
- Original concept: *Music Mouse – An Intelligent Instrument*, Laurie Spiegel (1986).
- Harmonic modes and patterns derived from Tero Parviainen's web reconstruction: <https://teropa.info/musicmouse/>.
- Audio: [Tone.js](https://tonejs.github.io/), Salamander Grand Piano samples.
