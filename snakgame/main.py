import random
import tkinter as tk

CELL = 20            # size of one grid square in pixels
COLS = 30
ROWS = 25
WIDTH = CELL * COLS
HEIGHT = CELL * ROWS

START_DELAY = 150    # milliseconds between moves on level 1 (lower = faster)
MIN_DELAY = 50       # fastest the game can ever get
LEVEL_SPEEDUP = 15   # ms faster for each new level
FOOD_PER_LEVEL = 5   # food to eat before moving up a level

# Nokia-style LCD colors
BG = "#9bbc0f"
FG = "#0f380f"

DIRECTIONS = {
    "up": (0, -1), "w": (0, -1),
    "down": (0, 1), "s": (0, 1),
    "left": (-1, 0), "a": (-1, 0),
    "right": (1, 0), "d": (1, 0),
}


class SnakeGame:
    def __init__(self, root):
        self.root = root
        root.title("Snake")
        root.resizable(False, False)

        self.label = tk.Label(root, font=("Courier", 14, "bold"), bg=BG, fg=FG)
        self.label.pack(fill=tk.X)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg=BG, highlightthickness=0)
        self.canvas.pack()

        root.bind("<Key>", self.on_key)
        self.job = None
        self.reset()

    # ---------- Game setup ----------

    def reset(self):
        if self.job is not None:
            self.root.after_cancel(self.job)

        mid_x, mid_y = COLS // 2, ROWS // 2
        self.snake = [(mid_x, mid_y), (mid_x - 1, mid_y), (mid_x - 2, mid_y)]  # head first
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.score = 0           # total food eaten
        self.level = 1
        self.running = True
        self.paused = False
        self.food = self.place_food()

        self.update_label()
        self.draw()
        self.schedule()

    def place_food(self):
        while True:
            pos = (random.randrange(COLS), random.randrange(ROWS))
            if pos not in self.snake:
                return pos

    def current_delay(self):
        """Milliseconds between moves for the current level."""
        return max(MIN_DELAY, START_DELAY - (self.level - 1) * LEVEL_SPEEDUP)

    # ---------- Controls ----------

    def on_key(self, event):
        key = event.keysym.lower()

        if key in DIRECTIONS:
            new_dir = DIRECTIONS[key]
            # Ignore a move that would turn the snake straight back into itself
            if (new_dir[0] + self.direction[0], new_dir[1] + self.direction[1]) != (0, 0):
                self.next_direction = new_dir

        elif key == "space" and self.running:
            self.paused = not self.paused
            self.update_label()
            self.draw()

        elif key == "r" and not self.running:
            self.reset()

    # ---------- Game loop ----------

    def schedule(self):
        self.job = self.root.after(self.current_delay(), self.tick)

    def tick(self):
        if self.running and not self.paused:
            self.move()
        self.draw()
        if self.running:
            self.schedule()

    def move(self):
        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction

        # Wrap around the edges: leaving one side brings you in on the opposite side
        new_head = ((head_x + dx) % COLS, (head_y + dy) % ROWS)

        # Hit itself. The tail moves away on a normal step, so it's safe to step into.
        # When eating, the tail stays, so the whole body counts.
        eating = new_head == self.food
        body = self.snake if eating else self.snake[:-1]
        if new_head in body:
            self.game_over()
            return

        self.snake.insert(0, new_head)

        if eating:
            self.score += 1
            self.food = self.place_food()
            new_level = self.score // FOOD_PER_LEVEL + 1
            if new_level != self.level:
                self.level = new_level
            self.update_label()
        else:
            self.snake.pop()

    def game_over(self):
        self.running = False
        self.update_label()

    # ---------- Drawing ----------

    def update_label(self):
        text = f"Level: {self.level}   Score: {self.score}"
        if not self.running:
            text += "   GAME OVER - press R"
        elif self.paused:
            text += "   PAUSED - press Space"
        self.label.config(text=text)

    def draw(self):
        c = self.canvas
        c.delete("all")

        # Snake body
        for x, y in self.snake:
            c.create_rectangle(
                x * CELL + 1, y * CELL + 1,
                (x + 1) * CELL - 1, (y + 1) * CELL - 1,
                fill=FG, outline="",
            )

        # Food, drawn as a small dot
        fx, fy = self.food
        c.create_oval(
            fx * CELL + 5, fy * CELL + 5,
            (fx + 1) * CELL - 5, (fy + 1) * CELL - 5,
            fill=FG, outline="",
        )


if __name__ == "__main__":
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()