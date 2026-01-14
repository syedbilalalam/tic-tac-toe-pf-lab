from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "tic_tac_toe_secret"

def check_winner(board): # Yay function return kare ga ayak tuple jis mea (winner_ka_name, winner_ki_line_ki_class_name_i.e. "row1")
    win_combos = {
        (0,1,2): "row1", # tuple: string
        (3,4,5): "row2",
        (6,7,8): "row3",
        (0,3,6): "col1",
        (1,4,7): "col2",
        (2,5,8): "col3",
        (0,4,8): "diag1",
        (2,4,6): "diag2"
    }

    for combo, line in win_combos.items():
        a, b, c = combo
        if board[a] == board[b] == board[c] != "":
            return board[a], line

    if "" not in board:
        return "Draw", None

    return None, None

def smart_ai_move(board): # Yay function return kare ga just ai_selected index of the board variable
    # Win
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            if check_winner(board)[0] == "O":
                return i
            board[i] = ""

    # Block
    for i in range(9):
        if board[i] == "":
            board[i] = "X"
            if check_winner(board)[0] == "X":
                board[i] = ""
                return i
            board[i] = ""

    # Center
    if board[4] == "":
        return 4

    # Random
    free = [i for i in range(9) if board[i] == ""]
    return random.choice(free)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/game/<mode>")
def game(mode):
    session["board"] = [""] * 9
    session["turn"] = "X"
    session["mode"] = mode
    return redirect(url_for("play"))

@app.route("/play", methods=["GET", "POST"])
def play():
    board = session.get("board")
    turn = session.get("turn")
    mode = session.get("mode")

    winner, win_line = check_winner(board)

    if request.method == "POST" and not winner:
        index = int(request.form["cell"])
        if board[index] == "":
            board[index] = turn
            turn = "O" if turn == "X" else "X"

            if mode == "ai" and turn == "O" and "" in board:
                ai = smart_ai_move(board)
                board[ai] = "O"
                turn = "X"

            session["board"] = board
            session["turn"] = turn

    winner, win_line = check_winner(board)

    return render_template(
        "index.html",
        board=board,
        winner=winner,
        win_line=win_line,
        mode=mode
    )

@app.route("/reset")
def reset():
    return redirect(url_for("game", mode=session.get("mode")))

if __name__ == "__main__":
    app.run(debug=True)
