# DigitsOnlyTimer

A minimalist, retro-style countdown timer designed to help you start working efficiently and stay focused. Built with PyQt5, this floating timer blends form and function—ideal for Pomodoro sessions or any time-bound task.

---

## Purpose & Philosophy

**DigitsOnlyTimer** was created with a simple goal:  
> Make it easier to start working.

Instead of overwhelming users with options, this timer launches instantly, stays out of the way, and provides a visual cue to stay on track. Inspired by the Pomodoro Technique, it encourages short bursts of focused work followed by breaks—boosting productivity and reducing burnout.

---

## Features

- Frameless & Transparent  
  No borders, no background—just glowing green digits floating on your screen.

- Retro Digital Aesthetic  
  Uses the `"DS-Digital"` font for a nostalgic LED clock look. (Fallback to monospace if unavailable.)

- Simple Controls  
  - Left-click to start/pause the timer  
  - Drag to reposition  
  - Press `R` to reset  
  - (Optional) Add sound or context menu for more control

- 15-Minute Countdown  
  Ideal for Pomodoro-style work sprints.

---

## Why Pomodoro?

The Pomodoro Technique is a time management method that breaks work into intervals—typically 25 minutes of focused effort followed by a 5-minute break. This timer uses a shorter 15-minute cycle to help users ease into deep work and overcome procrastination.

Benefits of Pomodoro:
- Reduces mental fatigue
- Improves focus and flow
- Encourages regular breaks
- Builds a habit of starting

---

## Tech Stack

- Python 3
- PyQt5
- Custom UI rendering with `QPainter` and `QFont`

  
---
## GIFS

![timer](https://github.com/user-attachments/assets/318e358e-21ac-4548-a8d9-4e6ce2f3b9a2)
![timer2](https://github.com/user-attachments/assets/b508f85e-6359-4158-a27f-1be0b5016f7c)



---

## How to Run

```bash
pip install PyQt5
python digits_only_timer.py






