def create_fig():
    from figures import King, Queen, Bishop, Knight, Rook, Pawn
    fig = {
        "wk": King("white", 1, [1, 5]),
        "wq": Queen("white", 1, [1, 4]),
        "wr1": Rook("white", 1, [1, 1]),
        "wr2": Rook("white", 1, [1, 8]),
        "wn1": Knight("white", 1, [1, 2]),
        "wn2": Knight("white", 1, [1, 7]),
        "wb1": Bishop("white", 1, [1, 3]),
        "wb2": Bishop("white", 1, [1, 6]),

        "wp1": Pawn("white", 1, [2, 1]),
        "wp2": Pawn("white", 1, [2, 2]),
        "wp3": Pawn("white", 1, [2, 3]),
        "wp4": Pawn("white", 1, [2, 4]),
        "wp5": Pawn("white", 1, [2, 5]),
        "wp6": Pawn("white", 1, [2, 6]),
        "wp7": Pawn("white", 1, [2, 7]),
        "wp8": Pawn("white", 1, [2, 8]),

        "bk": King("black", 1, [8, 5]),
        "bq": Queen("black", 1, [8, 4]),
        "br1": Rook("black", 1, [8, 1]),
        "br2": Rook("black", 1, [8, 8]),
        "bn1": Knight("black", 1, [8, 2]),
        "bn2": Knight("black", 1, [8, 7]),
        "bb1": Bishop("black", 1, [8, 3]),
        "bb2": Bishop("black", 1, [8, 6]),

        "bp1": Pawn("black", 1, [7, 1]),
        "bp2": Pawn("black", 1, [7, 2]),
        "bp3": Pawn("black", 1, [7, 3]),
        "bp4": Pawn("black", 1, [7, 4]),
        "bp5": Pawn("black", 1, [7, 5]),
        "bp6": Pawn("black", 1, [7, 6]),
        "bp7": Pawn("black", 1, [7, 7]),
        "bp8": Pawn("black", 1, [7, 8]),
    }
    return fig

def create_desk(color,figures):
    tensor = [[0 for _ in range(8)] for _ in range(8)]
    for i in figures:
        if i.color == color and i.alive :
            dif_move = i.attack(figures)
            for j in dif_move:
                tensor[j[0]-1][j[1]-1] += 1

    return tensor


def create_output(figures):

    white_bg = "\033[48;5;180m"  # Обычный белый (светло-серый) фон
    bright_white_bg = "\033[48;5;94m"  # Ярко-белый фон
    white_piece = "\033[1;97m"  # Ярко-белый жирный текст
    black_piece = "\033[1;30m"  # Чёрный жирный текст
    reset = "\033[0m"

    line = [[" " for _ in range(8)] for _ in range(8)]
    for fig in figures:
        for row in range(8, 0, -1):
            for col in range(1, 9):
                if [row, col] == fig.pos:
                    line[row - 1][col - 1] = fig.name
    for row in range(8, 0, -1):
        print(row, "| ", end="")
        for col in range(1, 9):
            bool_1 = 0
            piece = line[row - 1][col - 1]
            for fig in figures:
                if fig.pos == [row, col]:
                    bool_1 = 1
                    if fig.color == "white":
                        if (col + row) % 2 == 0:
                            print(f"{bright_white_bg}{white_piece}{piece} {reset}", end="")
                        else:
                            print(f"{white_bg}{white_piece}{piece} {reset}", end="")
                    else:
                        if (col + row) % 2 == 0:
                            print(f"{bright_white_bg}{black_piece}{piece} {reset}", end="")
                        else:
                            print(f"{white_bg}{black_piece}{piece} {reset}", end="")
            if bool_1 != 1:
                if (col + row) % 2 == 0:
                    print(f"{bright_white_bg}{piece} {reset}", end="")
                else:
                    print(f"{white_bg}{piece} {reset}", end="")
        print("")

    print("  +----------------")
    print("    A B C D E F G H\n")


def create_line(figures):
    line = [["0" for _ in range(8)] for _ in range(8)]
    for fig in figures:
        for row in range(8, 0, -1):
            for col in range(1, 9):
                if [row, col] == fig.pos:
                    line[row - 1][col - 1] = fig.name
    return line