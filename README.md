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

### Voicing
Voice 1 is the melody, driven by Y. Voices 2–4 are a chord driven by X: the bass and two voices above it. The **Voicing** menu of each panel picks that chord:

| Voicing | Voices 2 · 3 · 4 |
|---|---|
| Close triad | root · 3rd · 5th |
| Open triad | root · 5th · 10th |
| Power | root · 5th · octave |
| Sus4 | root · 4th · 5th |
| Quartal | root · 4th · 7th |
| Add9 cluster | root · 2nd · 3rd |
| Add9 open | root · 5th · 9th |
| **Auto** | follows the curve's 3rd dimension: close when calm, through open, sus4 and quartal, to add9 when agitated |
| Mode default | the original Music Mouse intervals of each mode |

In 7-note modes the intervals are counted in scale degrees, so the chord takes the colour of each degree: in C major, B gives B–D–F. In the other modes the nearest note is used, and an ambiguous third is taken as major. Every panel starts on *Mode default*, as in the original. A guide at the bottom of the page lists every voicing with examples in C major. `B` cycles the main panel's voicing; `Shift`/`⌥`/`⌃`+`B` cycle the other panels.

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

### Saving your settings
**Save settings** downloads every setting as a `.json` file: the curve, the tickers and period, harmony, key changes, sound and the four panels (voices, rhythm, voicing, timbre…). **Load settings** restores it. CSV files are not stored: load them again after the settings.

### Curves
On startup a gallery shows every curve with a live preview: pick the starting one and the app computes its integral, derivative and second derivative in real time. The **Curves…** button reopens the gallery at any time.

- **Random processes**: Ornstein-Uhlenbeck, Brownian motion, Lévy flight, synthetic stock (GBM), two correlated synthetic stocks
- **Chaotic attractors**: Lorenz, Rössler, Aizawa, Thomas, Halvorsen, Chua's circuit
- **Oscillators**: double pendulum, forced Duffing, Van der Pol, Lissajous
- **Maps and fractals**: Hénon map, logistic map, Clifford attractor, Weierstrass function
- **Your data**: a stock from a CSV (`Close` column, e.g. a Yahoo Finance or stooq.com export) or two CSVs aligned by date, one per axis

The earlier version, without the gallery, is kept under the `v1.0` tag.

### Market data from Yahoo Finance (local only)
The **Market data (Yahoo)** group plays real price histories: S&P 500, Nasdaq Composite, Nasdaq 100, S&P 500 vs Nasdaq, or any US ticker (AAPL, NVDA, TSLA, SPY…). You choose the period, from 5 days at 1 minute to the full monthly history. Trading volume is the third dimension, so active sessions play louder. Indices with no intraday volume use volatility instead. The series is interpolated between data points. The **Playback** menu chooses what happens when the data runs out: start again from the beginning (default), play it backwards and forwards (no jump, but the second half is time running backwards), or stop. In the 3D view it becomes a landscape: time from left to right, price up and volume in depth, with a curtain down to the floor. It is green while the price rises and red while it falls; for two tickers, green means the first one is doing better.

#### Key changes from market regimes
With a market curve the key follows the market. A Markov switching model (a Gaussian hidden Markov model fitted to the returns, as in Hamilton's model) splits the series into 2–5 regimes, each with its own average move and volatility, and ranks them from the most bullish to the most bearish. When the playhead enters a new regime the key changes at the start of the next bar, and a key lasts at least two bars. The **Key changes** menu (or `K`) chooses how:

| Regime | Same tonic (parallel modes) | Related keys (circle of fifths) |
|---|---|---|
| Strong rally | C Lydian | G major |
| Rise | C major | C major |
| Sideways | C Dorian | F major |
| Decline | C minor | A minor |
| Sell-off | C Phrygian | D minor |

*Same tonic* keeps the home note and changes the scale; *related keys* keeps the notes of neighbouring keys and moves the home note. The **Regimes** menu sets how many regimes the model looks for: 2 = rise/decline, 3 = rise/sideways/decline, 4 = strong rally/rise/decline/sell-off, 5 = all. A coloured bar shows the regimes over the whole series, with the price and the playhead. While key changes are on they replace the Mode menu. The **Regime demo** curve is a synthetic stock that goes through all five regimes in order (rise, strong rally, sideways, decline, sell-off, rise), so you can hear what each change sounds like; it works without the server, also online.

Yahoo sends no CORS headers, so the browser cannot download the data by itself. A small local server does it:

```sh
python3 server.py        # then open http://127.0.0.1:8765
```

It serves the app and forwards the requests to Yahoo. It needs nothing beyond Python 3 and listens only on your machine. On the online GitHub Pages site this group shows how to start the server instead. Yahoo's chart API is unofficial: fine for personal use, but it may change or limit requests without notice.

### Keyboard
| Keys | Action |
|---|---|
| `Space` | play / stop |
| `1`–`4` · `Shift`+`1`–`4` · `⌥`+`1`–`4` · `⌃`+`1`–`4` | voices of main · derivative · 2nd derivative · integral |
| `Q` `W` `E` `R` (+ same modifiers) | treatment: chord, arpeggio, line, improvise |
| `B` (+ same modifiers) | next voicing |
| `Z` `X` `C` `V` | toggle the 2nd derivative, derivative, main and integral panels |
| `A` `S` `D` `F` `G` `H` | mode: chromatic, octatonic, middle eastern, diatonic, pentatonic, quartal |
| `P` · `[` `]` | pattern on/off · change pattern |
| `,` `.` · `↑` `↓` · `T` · `K` | transpose · tempo · 3D view · key changes |
| `M` · `L` · `0` | parallel/contrary motion · legato/staccato on all panels · reset curve |

### MIDI
With MIDI output (Web MIDI, Chrome): main on channels 1–4, derivative 5–8, 2nd derivative 11–14, integral 16 (all voices). On macOS you can use the IAC driver to send the notes to a DAW.

## Credits
- Original concept: *Music Mouse – An Intelligent Instrument*, Laurie Spiegel (1986).
- Harmonic modes and patterns derived from Tero Parviainen's web reconstruction: <https://teropa.info/musicmouse/>.
- Audio: [Tone.js](https://tonejs.github.io/), Salamander Grand Piano samples.
