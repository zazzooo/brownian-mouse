# Brownian Mouse

**▶ Suonala online: <https://zazzooo.github.io/brownian-mouse/>**

Uno strumento musicale nel browser ispirato a **Music Mouse** (Laurie Spiegel, 1986), in cui il mouse viene sostituito da una curva: moto browniano, Ornstein-Uhlenbeck, attrattore di Lorenz, titoli di borsa…

Tre strumenti suonano insieme sullo stesso tempo:

| Pannello | Cosa suona |
|---|---|
| **Principale** | la curva (X/Y) |
| **Derivata** | la velocità del cursore principale |
| **Derivata 2ª** | l'accelerazione |

Ogni pannello ha le sue voci (1–4), trattamento, timbro, ottava, volume e uno *spostamento* in semitoni fuori scala per creare dissonanza. Scala, pattern, trasposizione e tempo sono comuni.

## Come si usa

Apri il [link online](https://zazzooo.github.io/brownian-mouse/), oppure apri `index.html` in locale in un browser (Chrome consigliato), e premi **Play** o **Space**. Non serve installare niente: Tone.js e i campioni di pianoforte vengono caricati da CDN. L'interfaccia è in inglese.

### Sorgenti
- Ornstein-Uhlenbeck, moto browniano, titolo sintetico (GBM), Lorenz, Lissajous
- **Titolo da CSV**: un file con colonna `Close` (es. export storico di Yahoo Finance o stooq.com)
- **Due titoli (X/Y)**: due CSV allineati per data, oppure due titoli sintetici con correlazione regolabile

### Tastiera
| Tasti | Azione |
|---|---|
| `Spazio` | play / stop |
| `1`–`4` · `Shift`+`1`–`4` · `⌥`+`1`–`4` | voci di principale · derivata · derivata 2ª |
| `Q` `W` `E` `R` (+ stessi modificatori) | trattamento: accordo, arpeggio, linea, improvvisa |
| `Z` `X` `C` | accende / spegne i tre pannelli |
| `A` `S` `D` `F` `G` `H` | modo: cromatico, ottatonico, mediorientale, diatonico, pentatonico, quartale |
| `P` · `[` `]` | pattern on/off · cambia pattern |
| `,` `.` · `↑` `↓` | trasposizione · tempo |
| `M` · `L` · `0` | moto parallelo/contrario · legato/staccato · reset curva |

### MIDI
Con uscita MIDI (Web MIDI, Chrome): principale sui canali 1-4, derivata 5-8, derivata 2ª 11-14. Su macOS si può usare il driver IAC per mandare le note a una DAW.

## Crediti
- Concetto originale: *Music Mouse – An Intelligent Instrument*, Laurie Spiegel (1986).
- Modi armonici e pattern ricavati dalla ricostruzione web di Tero Parviainen: <https://teropa.info/musicmouse/>.
- Audio: [Tone.js](https://tonejs.github.io/), campioni di pianoforte Salamander Grand Piano.
