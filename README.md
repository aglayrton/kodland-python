# Platform Adventure

2D platformer game in Python using Pygame Zero.

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Pygame Zero](https://img.shields.io/badge/Pygame%20Zero-1.2+-green.svg)

## About

Classic platformer game with:

- Physics with gravity and jumping
- Collision detection
- Patrolling enemies
- Lives and scoring system
- Sprite animation (idle and walking states)
- Sound effects
- Interactive menu

## Objective

- Collect all 5 coins
- Avoid enemies (you have 3 lives)
- Don't fall from platforms

## Controls

- `←` `→` - Move
- `SPACE` - Jump
- `MOUSE` - Menu interaction
- `ESC` - Return to menu

## How to Run

Requirements:
- Python 3.12+
- Pygame Zero

Installation:
```bash
git clone https://github.com/aglayrton/kodland-python.git
cd kodland-python/platformer_game
pip install pgzero
```

Run:
```bash
pgzrun platformer_game.py
```

Or with Python:
```bash
python3 platformer_game.py
```

## Project Structure

```
platformer_game/
├── platformer_game.py    # Main game code
├── create_assets.py      # Asset generator
├── images/               # Sprite images
│   ├── hero_idle.png
│   ├── hero_walk1.png
│   ├── hero_walk2.png
│   ├── enemy_idle.png
│   ├── enemy_walk1.png
│   ├── enemy_walk2.png
│   ├── coin1.png
│   ├── coin2.png
│   └── coin3.png
├── sounds/               # Sound effects
│   ├── jump.wav
│   ├── coin.wav
│   ├── damage.wav
│   ├── victory.wav
│   └── click.wav
└── README.md

```

## Features

- **Menu System**: Start game, instructions, sound toggle, quit
- **Physics Engine**: Gravity, jumping, platform collision
- **Enemy AI**: Automatic patrol between waypoints
- **Sprite Animation**: Real frame-by-frame animation for all characters
- **Sound System**: Jump, coin collect, damage, victory sounds
- **Game States**: Menu, playing, game over, victory, instructions

## Technical Details

**Libraries Used:**
- Pygame Zero (game framework)
- math (calculations)
- random (randomness)
- pygame.Rect (collision detection only)

**Classes:**
- `AnimatedSprite` - Base class for animated sprites
- `Player` - Player character with movement and physics
- `Enemy` - Enemy with patrol AI
- `Coin` - Collectible coin with rotation animation
- `Button` - Interactive menu buttons

**Code Quality:**
- All code in English (PEP8 compliant)
- No pygame library usage (only Rect import as allowed)
- No NumPy dependency
- Real sprite animation implementation
- ~400 lines of clean, well-structured code

## License

MIT

## Author

Aglayrton Juliao
