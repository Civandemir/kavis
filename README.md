<p align="right">English | <a href="README.tr.md">Türkçe</a></p>

# Kavis

Kavis writes background music for videos. You pick a mood, draw how the tension should rise and fall, and press Compose. A one-minute piece takes about seven seconds on a 2020 laptop, and it is composed from nothing every time: there is no archive of finished tracks to pull from.

![You draw a curve, press Compose, and the notes appear under it](docs/img/demo.gif)

**[Download for Windows](https://github.com/Civandemir/kavis/releases/latest/download/Kavis-Windows-x64.zip)** · **[Listen to 14 pieces](https://civandemir.github.io/kavis/)** · [Run it on macOS or Linux](#install)

*Kavis* is Turkish for curve.

## Composed by code, not by an AI model

Most tools that make music on request are AI models trained on other people's recordings. Kavis has no model in it. Its composer is a set of music rules written as ordinary Python: which chord may follow which, how a melody phrase answers the one before it, when the drums should thicken. Rolled dice choose between the options that the rules allow.

The sound comes from recordings of real instruments, played one note at a time by people: violins, cellos, French horn, harp, clarinet, organ and 49 other instrument sounds. When Kavis needs a cello on D, it plays a recorded cello.

You can check all of this. The composer is [one readable file](beste.py), and any piece can be saved as MIDI to see each note it wrote.

### What this means on YouTube

YouTube asks creators to [disclose content made with AI tools](https://support.google.com/youtube/answer/14328491), and AI-generated music is one of its examples. A Kavis piece is not AI-generated: code wrote the notes and recorded instruments play them.

YouTube also runs its own detection, and it does not publish how that works. So I can't promise that no track will ever be mislabelled. If it happens to you, you have something to show: the MIDI file with every note, the separate instrument stems, and the settings that rebuild the same piece.

## Can I use the music in my videos?

Yes. The music you make is yours. You can use it in monetised videos, client work, games and podcasts, and you don't have to credit anyone. The instrument recordings are in the public domain (CC0), so nobody is owed a licence fee.

Content ID claims come from matching your audio against a registered recording. A new Kavis piece has no earlier recording to match. I still can't speak for YouTube's systems, so treat this as how it is built and not as a legal guarantee.

## What you can control

![The main window: moods on the left, the curve and the notes in the middle, your pieces on the right](docs/img/main.png)

You can get a usable piece by choosing a mood and pressing one button. Everything below is there for when you want more say.

| Control | What you get |
|---|---|
| 14 moods | Suspense, Mystery, Dark, Horror, Investigation, Sad, Calm, Hopeful, Nostalgia, Epic, Historical, Eastern, Science and space, Playful |
| The curve | Draw the intensity over time. Where it climbs, instruments join, the rhythm gets busier and the playing gets stronger |
| Marked moments | Put a big hit, a silence or a cymbal swell exactly where your cut is |
| Length | 10 seconds to 10 minutes, to the second |
| 39 settings | Tempo, time signature, key, scale, dissonance, chord changes, melody, repetition, pulse, syncopation, reverb, loudness and more |
| 55 instrument sounds | Cross out the ones you never want to hear, or choose who plays the melody |
| 9 roles | Melody, second melody, chords, pattern, bass, drone, texture, pulse and hits can each be forced on, turned off or made louder |

![The Instruments tab, with crossed-out instruments](docs/img/instruments.png)

A few settings exist because of video work:

- Make room for speech pulls back the range where a narrator's voice sits.
- Seamless loop joins the end to the start, so a short piece can run under a long scene.
- Final loudness is set in LUFS, the unit YouTube uses.
- Keep from the selected piece lets you hold on to the chords, melody, rhythm or instruments of a piece you like and change the rest.
- Pin a setting and it stays put when you switch moods.

![The Sound and room tab](docs/img/sound.png)

You can save as MP3, 24-bit WAV, separate stems (one file per role) or MIDI.

## Install

### Windows

1. Download [Kavis-Windows-x64.zip](https://github.com/Civandemir/kavis/releases/latest/download/Kavis-Windows-x64.zip) (185 MB) and extract it anywhere.
2. Open the `Kavis` folder and double-click `Kavis.exe`.

Windows will probably say "Windows protected your PC" the first time, because the program isn't signed with a paid certificate. Choose *More info*, then *Run anyway*. If you would rather not trust a download, run it from source as below. The zip is [built by GitHub](.github/workflows/release.yml) from the code you see here.

### macOS, Linux, or Windows from source

You need Python 3.10 or newer.

```
git clone --depth 1 https://github.com/Civandemir/kavis.git
cd kavis
pip install -r requirements.txt
python kavis.py
```

On some systems the last two commands are `pip3` and `python3`. Kavis opens in its own window if you have Edge or Chrome, and in your default browser otherwise. The automatic tests run on Windows, macOS and Linux, but I have only used it by hand on Windows.

## Privacy

Kavis works offline. There is no account and it sends nothing anywhere; the window talks to a small server on your own computer that other machines can't reach. Your pieces are stored in `%LOCALAPPDATA%\Kavis` on Windows, `~/Library/Application Support/Kavis` on macOS and `~/.local/share/kavis` on Linux. Saved files go to `Music/Kavis`.

## What it can't do

- It doesn't do vocals, pop, hip hop or electronic dance music. The instruments are orchestral and acoustic, and so are the moods.
- It won't write a piece "like" a certain song or composer.
- Some takes are better than others. Ask for four versions at once and keep the one that fits.
- Long pieces need memory while they are being made: about 1 GB for a one-minute piece and 6 GB for a ten-minute one.

## Questions

**Can I get the same piece twice?** Every new piece rolls new dice, so by default you won't. Load a piece's settings and tick all four boxes under "Keep from the selected piece", and Kavis writes the same notes again.

**Was AI used to write the program?** Yes, the source code was written with the help of an AI coding assistant. The finished program contains no AI model and doesn't call one.

**Can I change the save folder?** Create `settings.json` in the data folder listed above and write `{"export_folder": "D:/Music"}` in it.

**Is there a command line?** `python kavis.py --server-only` starts it without a window. `KAVIS_PORT`, `KAVIS_DATA` and `KAVIS_EXPORT` change the port and folders.

## How it works

1. The length is split into bars that end exactly on time, then into sections.
2. Chords are chosen for each section from the scale, with as much tension as the dissonance setting allows.
3. Your curve decides which roles play in each bar and how hard.
4. Each role is written on its own: a melody with phrases that return, a bass line, a pattern, a pulse.
5. The sampler plays each note with the nearest of 1,127 recordings, and doesn't use the same one twice in a row if it has another.
6. The roles are balanced, placed in a simulated room and brought to the loudness you asked for.

The source is commented in Turkish, and so are the names in it. This is where things are:

| File | What it does |
|---|---|
| [`beste.py`](beste.py) | The composer: time, sections, chords, and every role |
| [`calgi.py`](calgi.py) | The sampler and mixer, plus MIDI export |
| [`ayarlar.py`](ayarlar.py) | All moods, settings, instruments and scales |
| [`kavis.py`](kavis.py) | The local server and the window |
| [`dil.py`](dil.py) | Translations |
| [`arayuz/`](arayuz) | The interface |
| [`sesler/`](sesler) | The recordings |
| [`testler/`](testler) | Tests |

It uses numpy, scipy and soundfile, and nothing else.

## Contributing

Bug reports and ideas are welcome in [Issues](https://github.com/Civandemir/kavis/issues), in English or Turkish. If a piece sounds wrong, say which mood and settings you used and attach the MIDI.

Two things are easy to add. A new language is one dictionary in `dil.py`, and `python testler/dil_sina.py` lists what is still missing. A new mood is one entry in `HAVALAR` in `ayarlar.py`: a curve, an instrument list per role and a few settings.

## Licence and thanks

The code is under the [MIT licence](LICENSE). The recordings come from two free libraries by Versilian Studios, [VCSL](https://github.com/sgossner/VCSL) and [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE), both released as CC0. They were trimmed and compressed for Kavis. CC0 doesn't require a credit, but Kavis would not exist without the people who recorded them.
