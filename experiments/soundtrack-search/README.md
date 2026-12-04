# Soundtrack search experiment

Can a melody played by ear be found inside a real recording?

1. `transcribe.py track.wav notes.json` turns a recording into notes (Spotify's basic-pitch model).
2. `match.py` searches the notes for a melody in any key, at a range of tempos, with loose rhythm,
   up to two missing notes in a row, and accompaniment in between.
3. `nulltest.py` / `robust.py` compare against wrong and random melodies, and against takes with mistakes.

Setup (Python 3.11): `pip install "basic-pitch[onnx]" "numpy<2" "setuptools<70"`, plus ffmpeg to convert MP3 to WAV.

## First result (Xenoblade Chronicles 2, "The Abandoned City", one track)

| Melody | Score |
|---|---|
| The real 23-note take | 23 / 23 (100%), found at 0:13–0:33, one octave up |
| Best of 100 random 23-note melodies | 58% |
| Take with 2 wrong notes | 86% |
| Take with 4 wrong notes | 72% |
| Take with sloppy rhythm (0.7x–1.4x per note) | 86–93% |
| Take with 2 notes left out | 100% |

## Second take, played naturally (22 notes, one note fewer, an octave higher)

| Melody | Score |
|---|---|
| The natural take | 22 / 22 (100%), same place in the track |
| Random 22-note melodies with the same rhythm | typical 24%, best 49% |

## Picking the right track out of 28

27 decoy tracks were rendered from free sheet music (music21's library: Bach chorales, Mozart, Haydn,
Beethoven, Joplin, Monteverdi and others) with a piano sound (`make_decoys.py`), then transcribed
like the real track (`transcribe_many.py`). `rank.py` / `rank2.py` rank all 28 tracks for each take.

First matcher (`match.py`): real music is full of stepwise lines, so decoys scored 85-93%.
The right track ranked #1 in 4 of 5 tests, but with 2 wrong notes it tied with two decoys.

Stricter matcher (`match2.py`): notes that are the highest sounding note count fully, others half,
and the rhythm fit is scored instead of just allowed.

| Test | The Abandoned City | Best decoy |
|---|---|---|
| Careful take | 71% (#1) | 55% |
| Natural take | 78% (#1) | 45% |
| Natural take, 2 wrong notes | 64% (#1) | 39% |
| Natural take, 3 wrong notes | 61% (#1) | 39% |
| First 12 notes only | 82% (#1) | 57% |

Caveat: the decoys are clean renderings of classical music, not real recordings from the same game,
so tracks by the same composer would be harder to tell apart.

## Real tracks from the same soundtrack (37 tracks in total)

Nine more Xenoblade Chronicles 2 tracks, mostly calm piano pieces, were added as decoys. Four of them are
tracks an AI had suggested as candidates: Desolation, Where We Used To Be, Walking with You and
Elysium in the Dream. The others are The Decision, The Power of Jin, Eryth Sea (Definitive Edition ver.),
A Place in the Sun and Off-Seer. `rank3.py` ranks all 37 tracks with the stricter matcher.

| Test | The Abandoned City | Best other track | Best other Xenoblade track |
|---|---|---|---|
| Careful take | 71% (#1) | 55% (Mozart) | 35% |
| Natural take | 78% (#1) | 45% (Mozart) | 32% |
| Natural take, 2 wrong notes | 64% (#1) | 39% | 28% |
| Natural take, 3 wrong notes | 61% (#1) | 39% | 21% |
| First 12 notes only | 82% (#1) | 57% (Haydn) | 47% |

The real tracks from the same game turned out to be easier to rule out than the rendered classical decoys.

## Running the note conversion in a browser

`browser/bp.js` runs Spotify's browser version of the same model (`@spotify/basic-pitch`, model under 1 MB,
bundled with esbuild); `browser/run.js` times it in headless Chromium.

- Result: 1804 notes for The Abandoned City (Python version: 1799). The natural take scores 78%, the same as
  with the Python version, so the browser version is good enough for the search.
- Speed on this cloud machine, which has no graphics card: about 185 s for a 216 s track (WebGL in software),
  268 s on the plain CPU. That is roughly real time, too slow for a whole soundtrack.
  A PC with a graphics card should be much faster, but that has not been measured yet.

Recordings and their transcriptions are not stored in this repository.
