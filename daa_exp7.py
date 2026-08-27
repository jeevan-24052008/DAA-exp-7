import tkinter as tk
from tkinter import messagebox


def is_safe(board, row, column):
    """Check whether a queen can be placed at a position."""
    for previous_row in range(row):
        previous_column = board[previous_row]
        if previous_column == column:
            return False
        if abs(previous_row - row) == abs(previous_column - column):
            return False
    return True


def solve_n_queens(size):
    """Find all N-Queens solutions using backtracking."""
    board = [-1] * size
    solutions = []
    backtracks = 0

    def backtrack(row):
        nonlocal backtracks
        if row == size:
            solutions.append(board[:])
            return

        for column in range(size):
            if is_safe(board, row, column):
                board[row] = column
                backtrack(row + 1)
                board[row] = -1
                backtracks += 1

    backtrack(0)
    return solutions, backtracks


def draw_board(solution):
    board_canvas.delete("all")
    size = len(solution)
    canvas_size = 400
    cell_size = canvas_size / size

    for row in range(size):
        for column in range(size):
            color = "#f0d9b5" if (row + column) % 2 == 0 else "#b58863"
            left = column * cell_size
            top = row * cell_size
            board_canvas.create_rectangle(left, top, left + cell_size, top + cell_size, fill=color, outline=color)
            if solution[row] == column:
                board_canvas.create_text(
                    left + cell_size / 2,
                    top + cell_size / 2,
                    text="Q",
                    font=("Arial", max(14, int(cell_size * 0.55)), "bold"),
                    fill="#222222",
                )


def solve_and_display():
    try:
        size = int(size_entry.get())
        if not 1 <= size <= 10:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid input", "Enter a whole number from 1 to 10.")
        return

    solutions, backtracks = solve_n_queens(size)
    if not solutions:
        board_canvas.delete("all")
        result_label.config(text=f"{size}-Queens has no solution. Backtracks: {backtracks}")
        return

    draw_board(solutions[0])
    result_label.config(
        text=(f"{size}-Queens solutions: {len(solutions)}\n"
              f"Backtracks: {backtracks}\n"
              "Showing the first solution.")
    )


root = tk.Tk()
root.title("N-Queens Solver")
root.geometry("530x560")
root.resizable(False, False)

tk.Label(root, text="N-Queens Solver", font=("Arial", 18, "bold")).pack(pady=(18, 10))

input_frame = tk.Frame(root)
input_frame.pack()
tk.Label(input_frame, text="Number of queens (1–10):").pack(side="left")
size_entry = tk.Entry(input_frame, width=8)
size_entry.pack(side="left", padx=7)
size_entry.insert(0, "4")

tk.Button(root, text="Solve", command=solve_and_display, width=15).pack(pady=12)

result_label = tk.Label(root, text="Click Solve to find a solution.", justify="center", font=("Arial", 10))
result_label.pack(pady=(0, 10))

board_canvas = tk.Canvas(root, width=400, height=400, highlightthickness=1, highlightbackground="#666666")
board_canvas.pack()

root.mainloop()
