# GestureDash · A webcam-controlled stickman runner

<p align="center">
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/main.py"><img alt="Python · 3.11 - 3.12" src="https://img.shields.io/badge/Python-3.11%20--%203.12-3776AB"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/stickman.py"><img alt="Pygame · 2.6.1" src="https://img.shields.io/badge/Pygame-2.6.1-258047"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/gesture_control.py"><img alt="MediaPipe · 0.10.21" src="https://img.shields.io/badge/MediaPipe-0.10.21-007E89"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/gesture_control.py"><img alt="input · webcam" src="https://img.shields.io/badge/input-webcam-8656BE"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash"><img alt="Repository size" src="https://img.shields.io/github/repo-size/Sheldon-Tan/GestureDash"></a>
  <a href="https://github.com/Sheldon-Tan/GestureDash/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/github/license/Sheldon-Tan/GestureDash"></a>
</p>

**English** · [简体中文](README.zh-CN.md)

**Point up to jump. Make a fist to stop.** Can you clear ten obstacles without touching the keyboard? A webcam tracks your hand with MediaPipe while Pygame runs the game.

[Quick start](#quick-start) · [Gestures](#gestures) · [How it works](#how-it-works) · [Troubleshooting](#troubleshooting)

![The stickman jumps over an obstacle with the jump command visible](docs/images/jump.png)

<details>
<summary>Menu, gameplay and local leaderboard</summary>

![Menu and hand controls](docs/images/menu.png)
![Approaching obstacles](docs/images/gameplay.png)
![Local leaderboard](docs/images/leaderboard.png)

</details>

<sub>Screenshots use the game renderer with simulated gesture commands.</sub>

## Quick start

If you played from an older clone, back up `highscores.txt` before pulling and restore it next to `main.py` afterward.

Use a Windows desktop, a webcam and Python 3.12. In PowerShell, run

```powershell
git clone https://github.com/Sheldon-Tan/GestureDash.git
Set-Location GestureDash
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Python 3.11 users can substitute `py -3.11`. Using the virtual environment directly keeps the older MediaPipe Hands API separate from other Python projects.

## Gestures

First, make a fist and check that **Gesture Camera** shows `stop`. Focus the game window, press **Space** or **Enter** to start, then point up a little before the first obstacle reaches you.

| In the mirrored camera view | Command | Result |
| --- | --- | --- |
| Fingers point up | `jump` | Jump from the ground |
| Fingers point right | `forward` | Move right |
| Fingers point left | `backward` | Move left |
| Closed fist | `stop` | Stop moving horizontally |

Direction is measured from wrist to fingers. Moving your whole hand across the screen won’t steer the character. A diagonal gesture may keep the previous command. Make a fist between attempts.

**Esc** ends a run and saves the score. Press **L** in the menu to see the local top ten, then **B** or **Esc** to return. Close the game window to quit. Keyboard controls cover menus only, so you’ll need a camera to play.

## How it works

- [gesture_control.py](gesture_control.py) reads camera 0 in a separate thread. It uses hand landmarks to detect a fist, then compares finger directions. A direction needs more than 70% support and a lead of more than 15 percentage points.
- [main.py](main.py) awards one point per cleared obstacle and saves the top ten scores in `highscores.txt`. This file is created locally on the first save and ignored by Git. Obstacles spawn every two seconds at first. Each point shortens that interval by 20 ms, down to one second at 50 points.
- [settings.py](settings.py) holds the tuning parameters. Reduce `OBSTACLE_SPEED` for more reaction time or adjust `JUMP_VEL` to change the jump.

## Troubleshooting

- **No camera feed** — Close other camera apps and check the camera index in [gesture_control.py](gesture_control.py). Keep one hand fully in frame.
- **Missing `mp.solutions`** — Check that you launched the same virtual environment used above. The code uses MediaPipe 0.10.21. Install only one OpenCV distribution.
- **Camera window closed after Q** — Q stops capture only and the last command may persist. Close the game window and relaunch.

[Report a gesture issue](https://github.com/Sheldon-Tan/GestureDash/issues/new) with your Python version and the command shown in the camera window. A text description is enough.

## License

The original project code is licensed under the [MIT License](LICENSE). MediaPipe, its tracking graph (`hand_landmark_tracking_cpu.binarypb`) and other dependencies retain their original licenses. The avatar and screenshot artwork are excluded.
