# 2D Arcade Snake (Python & Pygame)

A classic 2D Snake arcade game built from scratch in Python using Pygame. Features a finite state machine architecture, discrete grid movement, dynamic coordinate queues for body scaling, pause overlay, and custom game states.

## Key Features
- **State Machine Architecture:** Handles distinct states for `MENU`, `PLAYING`, `PAUSED`, `CONTROLS`, and `GAME_OVER`.
- **Translucent UI Overlay:** Real-time pause screen with interactive button collision detection (`pygame.Rect.collidepoint`).
- **Dynamic Queue Body Tracking:** FIFO list-based position buffer managing length increments and tail pruning per frame tick.
- **Grid Alignment & Bounds Detection:** Self-collision checks and wall boundary constraints calculated across a 40px grid matrix.
- **Controls & Fullscreen:** Dual input scheme (Arrow keys / WASD) with instant fullscreen toggle support (`F`).

## Controls
| Action | Key |
| :--- | :--- |
| **Move Snake** | Arrow Keys / `W`, `A`, `S`, `D` |
| **Pause / Resume** | `P` |
| **Controls Screen** | `C` (from Menu) |
| **Toggle Fullscreen** | `F` |
| **Quit / Return** | `ESC` / `BACKSPACE` |

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<YOUR_USERNAME>/arcade-game.git
   cd arcade-game