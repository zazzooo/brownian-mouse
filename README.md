# Brownian Mouse

**▶ Suonala online: <https://zazzooo.github.io/brownian-mouse/>**

Uno strumento musicale nel browser ispirato a **Music Mouse** (Laurie Spiegel, 1986), in cui il mouse viene sostituito da una curva: moto browniano, Ornstein-Uhlenbeck, attrattore di Lorenz, titoli di borsa…

Tre strumenti suonano insieme sullo stesso tempo:

| Pannello | Cosa suona |
|---|---|
| **Principale** | la curva (X/Y) |
| **Derivata** | la velocità del cursore principale |
| **Derivata 2ª** | l'accelerazione |

Ogni pannello ha le sue voci (1–4), articolazione (legato/staccato), trattamento, timbro, ottava, volume e uno *spostamento* in semitoni fuori scala per creare dissonanza. Scala, pattern, trasposizione e tempo sono comuni; il menu *Articulation (all)* e il tasto `L` impostano l'articolazione di tutti e tre i pannelli insieme.

## Come si usa

Apri il [link online](https://zazzooo.github.io/brownian-mouse/), oppure apri `index.html` in locale in un browser (Chrome consigliato), e premi **Play** o **Space**. Non serve installare niente: Tone.js e i campioni di pianoforte vengono caricati da CDN. L'interfaccia è in inglese.

### Curve
All'apertura una galleria mostra tutte le curve con un'anteprima: scegli quella di partenza e l'app calcola dal vivo derivata e derivata seconda. Il pulsante **Curves…** riapre la galleria in qualsiasi momento.

- **Processi casuali**: Ornstein-Uhlenbeck, moto browniano, volo di Lévy, titolo sintetico (GBM), due titoli sintetici correlati
- **Attrattori caotici**: Lorenz, Rössler, Aizawa, Thomas, Halvorsen, circuito di Chua
- **Oscillatori**: doppio pendolo, Duffing forzato, Van der Pol, Lissajous
- **Mappe e frattali**: mappa di Hénon, mappa logistica, attrattore di Clifford, funzione di Weierstrass
- **I tuoi dati**: un titolo da CSV (colonna `Close`, es. export di Yahoo Finance o stooq.com) oppure due CSV allineati per data, uno per asse

La versione precedente, senza galleria, è salvata nel tag `v1.0`.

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
| `M` · `L` · `0` | moto parallelo/contrario · legato/staccato su tutti i pannelli · reset curva |

### MIDI
Con uscita MIDI (Web MIDI, Chrome): principale sui canali 1-4, derivata 5-8, derivata 2ª 11-14. Su macOS si può usare il driver IAC per mandare le note a una DAW.

## Crediti
- Concetto originale: *Music Mouse – An Intelligent Instrument*, Laurie Spiegel (1986).
- Modi armonici e pattern ricavati dalla ricostruzione web di Tero Parviainen: <https://teropa.info/musicmouse/>.
- Audio: [Tone.js](https://tonejs.github.io/), campioni di pianoforte Salamander Grand Piano.
