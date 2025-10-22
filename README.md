# Turtle Crossing Game

A simple arcade-style game built with Python and the turtle graphics library, where the player controls a turtle and attempts to cross a busy road without getting hit by moving cars.

## 🧩 Project Overview

In this game, you play as a turtle trying to cross from the bottom of the screen to the top while “cars” move horizontally across the screen from one side to the other.
With each successful crossing, the difficulty increases (more cars, faster speed).
The goal is to reach the top safely multiple times and get a high score.

## 🎮 Features

* Player-controlled turtle character that moves in discrete steps (forward, left, right, backward).
* Randomly generated “cars” that travel across the screen at varying speeds and directions.
* Collision detection: if the turtle hits a car, the game ends.
* Level progression: each time you reach the top the “road” resets and the game speed increases (harder).
* Scoreboard: displays the current level/score and the game over state.
* Modular code structure: separate modules for player, car manager, scoreboard and main game logic (`player.py`, `car_manager.py`, `scoreboard.py`, `main.py`).

## 📁 File Structure

```
├── main.py             # Entry point: sets up screen, game loop  
├── player.py           # Player/turtle logic  
├── car_manager.py      # Creation and movement of cars  
├── scoreboard.py       # Score/level display and game over logic  
├── .idea/              # (Optional) project config directory if using an IDE  
└── README.md           # This write-up  
```

## ⚙️ How to Run

1. Ensure you have Python installed (version 3.x).
2. Install any required dependencies (if any; for turtle graphics this is usually included with standard library).
3. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/turtle-crossing-game.git
   cd turtle-crossing-game
   ```
4. Run the game:

   ```bash
   python main.py
   ```
5. Use the arrow keys (or specified keys) to move the turtle and try to cross the road.

## 🛠️ How It Works (Brief Architecture)

* `main.py` sets up the game screen and begins the game loop that continuously updates the screen and checks for events.
* `player.py`: defines a `Player` class for the turtle — movement methods (up, down, left, right), and a method to detect when it has reached the finish line (top of screen).
* `car_manager.py`: defines a `CarManager` class. It creates cars at random intervals and positions, moves them across the screen, and increases their speed as levels increase.
* `scoreboard.py`: defines a `Scoreboard` class that displays the current level. When the player collides with a car, the scoreboard displays “Game Over”.
* The main loop in `main.py` orchestrates: listening to key presses, moving the player, creating and moving cars, detecting collisions, updating scoreboard, and resetting when level is passed.

## ✅ Why You Should Try It

* It’s a fun, interactive way to practice Python and basic game logic with turtle graphics.
* Great for beginners: modular code, easy to follow, and you can extend it (add lives, sounds, different levels, obstacles, etc.).
* Lightweight: no heavy dependencies, runs on standard Python installation.

## 🔧 Potential Enhancements

* Add lives instead of “one hit = game over”.
* Add more lanes/roads or obstacles (e.g., logs, rivers).
* Add sound effects when hit or when level passed.
* Add a high-score system persisting between sessions.
* Add more graphics or use images instead of simple shapes.
* Add varying directions of car movement (left-to-right and right-to-left).
* Add themes, animations, power-ups.
