# InkBall (INFO1113)

A 2D puzzle game built with Java and the Processing library. Coloured balls spawn and bounce around the board, and the player draws ink lines with the mouse to steer each ball into the hole of matching colour before time runs out.

## Features

- Levels loaded from text layouts (`level1.txt`–`level3.txt`) and `config.json`: walls, holes, spawners, timers and spawn intervals
- Ball physics with reflection off walls and player-drawn line segments; right-click clears all drawn lines
- Holes attract nearby balls. Scoring uses per-level increase/decrease modifiers for correct and wrong holes, and balls captured by the wrong hole go back into the spawn queue.
- Level timer, spawn queue and pause, plus level progression and an end-of-game state

## Tech

Java · Processing 3 (`org.processing:core`) · Gradle · JUnit 5 · JaCoCo

## Running

Requires a JDK and Gradle:

```bash
gradle run
gradle test   # runs JUnit tests and generates a JaCoCo coverage report
```

## Structure

- `src/main/java/inkball/App.java`: game loop, level loading, input, scoring
- `src/main/java/inkball/Ball.java`: ball movement and collisions
- `src/main/java/inkball/LineSegment.java`: player-drawn line geometry
- `src/main/resources/inkball/`: sprites
