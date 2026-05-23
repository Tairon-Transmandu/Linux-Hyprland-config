#!/usr/bin/env python3
import random
import os

# --- CONFIGURATION ---
# Increased density to ensure it covers even the edges
WIDTH = 220  # More columns to ensure overflow/coverage
HEIGHT = 80  # More rows to ensure vertical coverage
STATE_FILE = "/dev/shm/hyprlock_matrix_state"
CHAR_SET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789$+-*/=%\"'#&_(),.;:?!\\|{}<>[]^~"

def get_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                content = f.read().split()
                if len(content) == WIDTH:
                    return [int(x) for x in content]
        except: pass
    return [random.randint(-HEIGHT, 0) for _ in range(WIDTH)]

def save_state(state):
    with open(STATE_FILE, "w") as f:
        f.write(" ".join(map(str, state)))

def generate_frame():
    state = get_state()
    grid = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]
    
    new_state = []
    for x, y in enumerate(state):
        # Variable drop speed/tail
        tail_len = random.randint(15, 35)
        for i in range(tail_len):
            pos = y - i
            if 0 <= pos < HEIGHT:
                char = random.choice(CHAR_SET)
                grid[pos][x] = char
        
        y += random.choice([1, 1, 2]) # Add some speed variation
        if y - tail_len >= HEIGHT:
            y = random.randint(-20, 0)
        new_state.append(y)
    
    save_state(new_state)
    # Join rows with double spaces or just raw to keep it dense
    return "\n".join("".join(row) for row in grid)

if __name__ == "__main__":
    print(generate_frame())
