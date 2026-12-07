#!/usr/bin/env python3
"""2048 — slide the tiles and combine them to reach 2048 (terminal edition).

Features: 4x4 grid, WASD/arrow-key input, proper merge rules (each tile
merges at most once per move), random 2/4 spawns, score, win/lose detection.
Run:  python3 2048_game.py
"""
import argparse
import random
import sys

SIZE = 4


def new_grid():
    grid = [[0] * SIZE for _ in range(SIZE)]
    spawn(grid)
    spawn(grid)
    return grid


def spawn(grid):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if grid[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        grid[r][c] = 4 if random.random() < 0.1 else 2


def compress(line):
    merged = [v for v in line if v != 0]
    score = 0
    i = 0
    out = []
    while i < len(merged):
        if i + 1 < len(merged) and merged[i] == merged[i + 1]:
            out.append(merged[i] * 2)
            score += merged[i] * 2
            i += 2
        else:
            out.append(merged[i])
            i += 1
    return out + [0] * (SIZE - len(out)), score


def move(grid, direction):
    total = 0
    new = [row[:] for row in grid]
    for i in range(SIZE):
        if direction == "left":
            line, s = compress(new[i])
            new[i] = line
        elif direction == "right":
            line, s = compress(new[i][::-1])
            new[i] = line[::-1]
        elif direction == "up":
            col, s = compress([new[r][i] for r in range(SIZE)])
            for r in range(SIZE):
                new[r][i] = col[r]
        elif direction == "down":
            col, s = compress([new[r][i] for r in range(SIZE)][::-1])
            for r in range(SIZE):
                new[r][i] = col[::-1][r]
        total += s
    return new, total


def render(grid, score):
    print(f"\nScore: {score}")
    print("+" + "------+" * SIZE)
    for row in grid:
        print("|" + "|".join(f"{v:^6}" if v else "      " for v in row) + "|")
        print("+" + "------+" * SIZE)


KEYS = {"w": "up", "a": "left", "s": "down", "d": "right",
        "up": "up", "down": "down", "left": "left", "right": "right"}


def main():
    parser = argparse.ArgumentParser(description="2048 — slide tiles with WASD and combine them to reach 2048.")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    args = parser.parse_args()
    if args.seed is not None:
        random.seed(args.seed)
    grid, score, moves = new_grid(), 0, 0
    print("=== 2048 ===")
    print("Slide with W (up), A (left), S (down), D (right). Combine equal tiles to reach 2048! (q to quit)")
    while True:
        render(grid, score)
        if any(2048 in row for row in grid):
            print("\n🏆 You reached 2048 — you win!")
            return
        if not any(move(grid, d)[0] != grid for d in ("up", "down", "left", "right")):
            print("\n💀 No moves left — game over!")
            return
        try:
            raw = input("Move (W/A/S/D): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGame aborted.")
            return
        if raw in ("q", "quit"):
            print("Thanks for playing!")
            return
        direction = KEYS.get(raw)
        if not direction:
            print("Use W, A, S or D.")
            continue
        new_grid_state, gained = move(grid, direction)
        if new_grid_state == grid:
            print("That move changes nothing — try another direction.")
            continue
        grid, score, moves = new_grid_state, score + gained, moves + 1
        spawn(grid)


if __name__ == "__main__":
    main()
