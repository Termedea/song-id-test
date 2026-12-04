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

Recordings and their transcriptions are not stored in this repository.
