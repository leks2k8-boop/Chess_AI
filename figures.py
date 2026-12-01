class Figure:
    def __init__(self,color,alive, pos):
        self.name = ""
        self.color = color
        self.alive = alive
        self.pos = pos
        self.all_moves = 0
        self.if_attack = 0


    def select(self,i,j):
        if i != 0 or j != 0:
            if 1 <= self.pos[0] + i <= 8:
                if 1 <= self.pos[1] + j <= 8:
                    return [self.pos[0] + i, self.pos[1] + j]
        return 0


    def do_move(self,new_pos,figures,dif_move):
        if new_pos not in dif_move:
            print("Невозможный ход")
            return 0
        self.all_moves += 1
        for i in figures:
            if i.pos == new_pos:
                i.pos = [0,0]
                i.alive = False
        for i in dif_move:
            for j in figures:
                if i == j.pos:
                    j.if_attack -= 1
        self.pos = new_pos
        return self.pos



class Knight(Figure):

    def __init__(self,color,alive,pos):
        super().__init__(color, alive, pos)
        self.name = "N"


    def move(self,figures):
        dif_move = []
        bool_1 = 1
        for i in [-2, -1, 1, 2]:
            for j in [-2, -1, 1, 2]:
                if (i+j) % 2 == 1:
                    local_move = self.select(i, j)
                    if local_move != 0:
                        for k in figures:
                            bool_1 = 0
                            if k.pos == local_move:
                                if k.color != self.color:
                                    k.if_attack += 1
                                    bool_1 = 1
                                    break
                                else:
                                    break
                            else:
                                bool_1 = 1
                        if bool_1:
                            dif_move.append(local_move)

        return dif_move


    def attack(self,figures):
        dif_move = []
        for i in [-2, -1, 1, 2]:
            for j in [-2, -1, 1, 2]:
                if (i + j) % 2 == 1:
                    local_move = self.select(i, j)
                    if local_move != 0:
                        dif_move.append(local_move)

        return dif_move




class Bishop(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)
        self.name = "B"


    def move(self,figures):
        def line(figures,dif_move,step):
            for i in range(1, 8):
                local_move = self.select(i*step[0], i*step[1])
                if local_move != 0:
                    for k in figures:
                        if k.pos == local_move:
                            if k.color != self.color:
                                k.if_attack += 1
                                dif_move.append(local_move)
                                return dif_move
                            else:
                                return dif_move
                    dif_move.append(local_move)
            return dif_move

        dif_move = []

        dif_move = line(figures, dif_move, [1, 1])
        dif_move = line(figures, dif_move, [1, -1])
        dif_move = line(figures, dif_move, [-1, 1])
        dif_move = line(figures, dif_move, [-1, -1])

        return dif_move


    def attack(self,figures):
        def line(figures,dif_move,step):
            for i in range(1, 8):
                local_move = self.select(i*step[0], i*step[1])
                if local_move != 0:
                    for k in figures:
                        if k.pos == local_move:
                            dif_move.append(local_move)
                            return dif_move
                    dif_move.append(local_move)
            return dif_move

        dif_move = []

        dif_move = line(figures, dif_move, [1, 1])
        dif_move = line(figures, dif_move, [1, -1])
        dif_move = line(figures, dif_move, [-1, 1])
        dif_move = line(figures, dif_move, [-1, -1])

        return dif_move



class Rook(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)
        self.name = "R"

    def move(self,figures):
        def line(figures, dif_move, step):
            for i in range(1, 8):
                local_move = self.select(i * step[0], i * step[1])
                if local_move != 0:
                    for k in figures:
                        if k.pos == local_move:
                            if k.color != self.color:
                                k.if_attack += 1
                                dif_move.append(local_move)
                                return dif_move
                            else:
                                return dif_move
                    dif_move.append(local_move)
            return dif_move

        dif_move = []

        dif_move = line(figures, dif_move, [1, 0])
        dif_move = line(figures, dif_move, [-1, 0])
        dif_move = line(figures, dif_move, [0, 1])
        dif_move = line(figures, dif_move, [0, -1])

        return dif_move


    def attack(self,figures):
        def line(figures, dif_move, step):
            for i in range(1, 8):
                local_move = self.select(i * step[0], i * step[1])
                if local_move != 0:
                    for k in figures:
                        if k.pos == local_move:
                            dif_move.append(local_move)
                            return dif_move
                    dif_move.append(local_move)
            return dif_move

        dif_move = []

        dif_move = line(figures, dif_move, [1, 0])
        dif_move = line(figures, dif_move, [-1, 0])
        dif_move = line(figures, dif_move, [0, 1])
        dif_move = line(figures, dif_move, [0, -1])

        return dif_move



class Queen(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)
        self.name = "Q"


    def move(self,figures):
        def line(figures, dif_move, step):
            for i in range(1, 8):
                local_move = self.select(i * step[0], i * step[1])
                if local_move != 0:
                    for k in figures:
                        if k.pos == local_move:
                            if k.color != self.color:
                                k.if_attack += 1
                                dif_move.append(local_move)
                                return dif_move
                            else:
                                return dif_move
                    dif_move.append(local_move)
            return dif_move

        dif_move = []

        dif_move = line(figures, dif_move, [1, 1])
        dif_move = line(figures, dif_move, [1, -1])
        dif_move = line(figures, dif_move, [-1, 1])
        dif_move = line(figures, dif_move, [-1, -1])
        dif_move = line(figures, dif_move, [1, 0])
        dif_move = line(figures, dif_move, [-1, 0])
        dif_move = line(figures, dif_move, [0, 1])
        dif_move = line(figures, dif_move, [0, -1])

        return dif_move


    def attack(self,figures):
        def line(figures, dif_move, step):
            for i in range(1, 8):
                local_move = self.select(i * step[0], i * step[1])
                if local_move != 0:
                    for k in figures:
                        if k.pos == local_move:
                            k.if_attack += 1
                            dif_move.append(local_move)
                            return dif_move
                    dif_move.append(local_move)
            return dif_move

        dif_move = []

        dif_move = line(figures, dif_move, [1, 1])
        dif_move = line(figures, dif_move, [1, -1])
        dif_move = line(figures, dif_move, [-1, 1])
        dif_move = line(figures, dif_move, [-1, -1])
        dif_move = line(figures, dif_move, [1, 0])
        dif_move = line(figures, dif_move, [-1, 0])
        dif_move = line(figures, dif_move, [0, 1])
        dif_move = line(figures, dif_move, [0, -1])

        return dif_move

class Pawn(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color, alive, pos)
        self.name = "P"


    def move(self,figures):
        dif_move = []
        bool_1 = 1
        if self.color  == "white":
            for i in figures:
                bool_1 = 0
                if i.pos[0] == (self.pos[0]+1) and i.pos[1] == (self.pos[1]+1):
                    if i.color != self.color:
                        dif_move.append([self.pos[0] + 1, self.pos[1]+1])
                if i.pos[0] == (self.pos[0]+1) and i.pos[1] == (self.pos[1]-1):
                    if i.color != self.color:
                        dif_move.append([self.pos[0] + 1, self.pos[1]-1])
                if i.pos[0] == (self.pos[0]+1) and i.pos[1] == self.pos[1]:
                    break
                else:
                    bool_1 = 1
            if bool_1:
                dif_move.append([self.pos[0]+1, self.pos[1]])
            if self.pos[0] == 2:
                for i in figures:
                    bool_1 = 0
                    if i.pos[0] == (self.pos[0] + 2) and i.pos[1] == self.pos[1]:
                        break
                    else:
                        bool_1 = 1
                if bool_1:
                    dif_move.append([self.pos[0] + 2, self.pos[1]])
        if self.color == "black":
            for i in figures:
                bool_1 = 0
                if i.pos[0] == (self.pos[0]-1) and i.pos[1] == (self.pos[1]+1):
                    if i.color != self.color:
                        dif_move.append([self.pos[0] - 1, self.pos[1]+1])
                if i.pos[0] == (self.pos[0]-1) and i.pos[1] == (self.pos[1]-1):
                    if i.color != self.color:
                        dif_move.append([self.pos[0] - 1, self.pos[1]-1])
                if i.pos[0] == (self.pos[0]-1) and i.pos[1] == self.pos[1]:
                    break
                else:
                    bool_1 = 1
            if bool_1:
                dif_move.append([self.pos[0]-1, self.pos[1]])
            if self.pos[0] == 7:
                for i in figures:
                    bool_1 = 0
                    if i.pos[0] == (self.pos[0] - 2) and i.pos[1] == self.pos[1]:
                        break
                    else:
                        bool_1 = 1
                if bool_1:
                    dif_move.append([self.pos[0] - 2, self.pos[1]])

        return dif_move


    def attack(self,figures):
        dif_move = []
        if self.color == "white":
            if self.select(1, 1):
                dif_move.append(self.select(1, 1))
            if self.select(1, -1):
                dif_move.append(self.select(1, -1))
        if self.color == "black":
            if self.select(-1, -1):
                dif_move.append(self.select(-1, -1))
            if self.select(-1, 1):
                dif_move.append(self.select(-1, 1))

        return dif_move



class King(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)
        self.name = "K"

    def move(self,figures):
        dif_move = []
        bool_1 = 1
        for i in [0,1,-1]:
            for j in [0,1,-1]:
                local_move = self.select(i, j)
                if local_move:
                    for k in figures:
                        bool_1 = 0
                        if k.pos == local_move:
                            if k.color != self.color:
                                k.if_attack += 1
                                bool_1 = 1
                                break
                            else:
                                break
                        else:
                            bool_1 = 1
                    if bool_1:
                        dif_move.append(local_move)

        return dif_move


    def attack(self,figures):
        dif_move = []
        for i in [0,1,-1]:
            for j in [0,1,-1]:
                if self.select(i, j):
                    dif_move.append(self.select(i, j))
        return dif_move


def create_fig():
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
        if i.color == color:
            dif_move = i.attack(figures)
            for j in dif_move:
                tensor[j[0]-1][j[1]-1] += 1

    return tensor





places = create_fig()


white_tensor = create_desk("white",places.values())
for row in range(8, 0, -1):
    print(f"{row} | ", end="")
    for col in range(1, 9):
        print(white_tensor[row-1][col-1],end = " ")
    print()
print("  +----------------")
print("    1 2 3 4 5 6 7 8\n")

black_tensor = create_desk("black",places.values())
for row in range(8, 0, -1):
    print(f"{row} | ", end="")
    for col in range(1, 9):
        print(black_tensor[row-1][col-1],end = " ")
    print()
print("  +----------------")
print("    1 2 3 4 5 6 7 8\n")


line = [["." for _ in range(8)] for _ in range(8)]
for fig in places.values():
    for row in range(8, 0, -1):
        for col in range(1, 9):
            if [row, col] == fig.pos:
                line[row-1][col-1] = (fig.name)
for row in range(8, 0, -1):
    print(f"{row} | " + " ".join(line[row-1]))
print("  +----------------")
print("    1 2 3 4 5 6 7 8\n")



#places["wn1"].do_move([3,3],places.values(),places["wn1"].move(places.values()))

"""line = [["." for _ in range(8)] for _ in range(8)]
for fig in places.values():
    for row in range(8, 0, -1):
        for col in range(1, 9):
            if [row, col] == fig.pos:
                line[row-1][col-1] = (fig.name)
for row in range(8, 0, -1):
    print(f"{row} | " + " ".join(line[row-1]))
print("  +----------------")
print("    1 2 3 4 5 6 7 8\n")


white_tensor = create_desk("white", places.values())
for row in range(8, 0, -1):
    print(f"{row} | ", end="")
    for col in range(1, 9):
        print(white_tensor[row - 1][col - 1], end=" ")
    print()
print("  +----------------")
print("    1 2 3 4 5 6 7 8\n")"""


color = ""
figg = ""
aaaa = []
bbbb = []


str = ""
count = 1
while str != "0":
    count_2 = 0
    aaaa = []
    bbbb = []
    str = input("Enter your move (Fig,old_str,old_col,new_str,new_col) or less: ")
    if count % 2 == 1:
        color = "white"
    else:
        color = "black"
    figg = str[0]
    if len(str) == 3:
        bbbb.append(int(str[1]))
        bbbb.append(int(str[2]))
        for i in places.values():
            if i.color == color:
                if i.name == figg:
                    if bbbb in i.move(places.values()):
                        count_2 += 1
                        hhhh = i
        i = hhhh
        if count_2 == 1:
            i.do_move(bbbb,places.values(),i.move(places.values()))
            print(places.values())
            white_tensor = create_desk("white", places.values())
            for row in range(8, 0, -1):
                print(f"{row} | ", end="")
                for col in range(1, 9):
                    print(white_tensor[row - 1][col - 1], end=" ")
                print()
            print("  +----------------")
            print("    1 2 3 4 5 6 7 8\n")

            black_tensor = create_desk("black", places.values())
            for row in range(8, 0, -1):
                print(f"{row} | ", end="")
                for col in range(1, 9):
                    print(black_tensor[row - 1][col - 1], end=" ")
                print()
            print("  +----------------")
            print("    1 2 3 4 5 6 7 8\n")

            line = [["." for _ in range(8)] for _ in range(8)]
            for fig in places.values():
                for row in range(8, 0, -1):
                    for col in range(1, 9):
                        if [row, col] == fig.pos:
                            line[row - 1][col - 1] = (fig.name)
            for row in range(8, 0, -1):
                print(f"{row} | " + " ".join(line[row - 1]))
            print("  +----------------")
            print("    1 2 3 4 5 6 7 8\n")
        else:
            print("retry")



    if len(str) == 4:
        aaaa.append(int(str[1]))
        bbbb.append(int(str[2]))
        bbbb.append(int(str[3]))



    str = ""
    count = count + 1
