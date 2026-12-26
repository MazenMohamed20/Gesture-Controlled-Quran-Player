<p align="center">
  <img src="https://raw.githubusercontent.com/MazenMohamed20/MazenMohamed20/main/assets/28-repo-gesture-quran.png" alt="gesture-quran" width="100%">
</p>

# Gesture-Controlled Quran Player

Play and pause Quran recitation with an open hand and a closed fist, detected with MediaPipe hand landmarks.

This is a working prototype of one idea: hands-free control of audio. It currently reads gestures from a **video file**, not a live webcam.

## What it does

- Detects up to two hands per frame with the MediaPipe Hand Landmarker (21 landmarks per hand) and draws the skeleton on screen.
- Classifies the first detected hand from finger positions. A finger counts as extended when its tip is above its middle joint. Four extended fingers is an open hand, four folded is a fist.
- Open hand starts the audio, or resumes it if paused. Closed hand pauses. Anything else waits.
- Plays through `pygame` and tracks state, so resuming continues from where it paused instead of restarting.
- Shows the gesture and the audio state on the video window. Press `q` to quit.

The playback speed and the MediaPipe confidence thresholds (0.65 detection, 0.65 presence, 0.70 tracking) are constants at the top of `app/main.py`.

## How it works

```
video frame -> OpenCV (BGR to RGB) -> MediaPipe Hand Landmarker -> 21 landmarks
            -> open / fist / unknown -> pygame play / pause / resume
```

## Stack

Python, OpenCV, MediaPipe (Tasks API), pygame.

## Repository layout

```
app/main.py                          the whole application
requirements.txt                     the three packages it needs
assets/hand_landmarker.task          MediaPipe hand model
assets/audio/001 الفاتحة.mp3          Surah Al-Fatiha recitation
```

## Run it locally

```bash
git clone https://github.com/MazenMohamed20/Gesture-Controlled-Quran-Player.git
cd Gesture-Controlled-Quran-Player
pip install -r requirements.txt
```

`app/main.py` opens `assets/videos/test.mp4`. That video is not in the repository, so add your own clip of a hand opening and closing at that path (or change `video_path` in the script). Then:

```bash
python app/main.py
```

## Status

| | |
| --- | --- |
| Hand detection and tracking | working |
| Open hand to play or resume, fist to pause | working |
| Live webcam input | not implemented (video file only) |
| Choosing or changing surah by gesture | not implemented; a single recitation is bundled |
| Accuracy measurements | none; detection depends on lighting, angle and distance |

## Limitations

- The open and closed rule is geometric and only looks at four fingers, so a hand turned sideways or upside down can be misread.
- The three packages are listed in `requirements.txt` without pinned versions, so a future major release of MediaPipe or pygame could change behaviour.

## Where it could go

Webcam input, more gestures (next and previous surah, volume), and a choice of recitations.

## Author

Mazen Mohamed Fayez, [@MazenMohamed20](https://github.com/MazenMohamed20)


