"""figures = [{"wk":[1,5],"wq":[1,4],"wr1":[1,1],"wr2":[1,8],"wn1":[1,2],"wn2":[1,7],"wb1":[1,3],"wb2":[1,6],
            "wp1":[2,1],"wp2":[2,2],"wp3":[2,3],"wp4":[2,4],"wp5":[2,5],"wp6":[2,6],"wp7":[2,7],"wp8":[2,8]},
           {"bk":[8,5],"bq":[8,4],"br1":[8,1],"br2":[8,8],"bn1":[8,2],"bn2":[8,7],"bb1":[8,3],"bb2":[8,6],
            "bp1":[7,1],"bp2":[7,2],"bp3":[7,3],"bp4":[7,4],"bp5":[7,5],"bp6":[7,6],"bp7":[7,7],"bp8":[7,8]}]"""
class Figure:
    def __init__(self,color,alive, pos):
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

        return dif_move if dif_move else 0



class Bishop(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)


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
                                return dif_move if dif_move else 0
                            else:
                                return dif_move if dif_move else 0
                    dif_move.append(local_move)
            return dif_move if dif_move else 0

        dif_move = []
        if line(figures, dif_move, [1, 1]):
            dif_move = line(figures, dif_move, [1, 1])
        if line(figures, dif_move, [1, -1]):
            dif_move = line(figures, dif_move, [1, -1])
        if line(figures, dif_move, [-1, 1]):
            dif_move = line(figures, dif_move, [-1, 1])
        if line(figures, dif_move, [-1, -1]):
            dif_move = line(figures, dif_move, [-1, -1])

        return dif_move if dif_move else 0


class Rook(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)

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
                                return dif_move if dif_move else 0
                            else:
                                return dif_move if dif_move else 0
                    dif_move.append(local_move)
            return dif_move if dif_move else 0

        dif_move = []
        if line(figures, dif_move, [1, 0]):
            dif_move = line(figures, dif_move, [1, 0])
        if line(figures, dif_move, [-1, 0]):
            dif_move = line(figures, dif_move, [-1, 0])
        if line(figures, dif_move, [0, 1]):
            dif_move = line(figures, dif_move, [0, 1])
        if line(figures, dif_move, [0, -1]):
            dif_move = line(figures, dif_move, [0, -1])

        return dif_move if dif_move else 0



class Queen(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color,alive,pos)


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
                                return dif_move if dif_move else 0
                            else:
                                return dif_move if dif_move else 0
                    dif_move.append(local_move)
            return dif_move if dif_move else 0

        dif_move = []
        if line(figures, dif_move, [1, 1]):
            dif_move = line(figures, dif_move, [1, 1])
        if line(figures, dif_move, [1, -1]):
            dif_move = line(figures, dif_move, [1, -1])
        if line(figures, dif_move, [-1, 1]):
            dif_move = line(figures, dif_move, [-1, 1])
        if line(figures, dif_move, [-1, -1]):
            dif_move = line(figures, dif_move, [-1, -1])
        if line(figures, dif_move, [1, 0]):
            dif_move = line(figures, dif_move, [1, 0])
        if line(figures, dif_move, [-1, 0]):
            dif_move = line(figures, dif_move, [-1, 0])
        if line(figures, dif_move, [0, 1]):
            dif_move = line(figures, dif_move, [0, 1])
        if line(figures, dif_move, [0, -1]):
            dif_move = line(figures, dif_move, [0, -1])

        return dif_move if dif_move else 0

class Pawn(Figure):
    def __init__(self,color,alive,pos):
        super().__init__(color, alive, pos)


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

        return dif_move if dif_move else 0


"""class King(Figure):
    def __init__(self,color,alive,pos,attacks,moves):
        super().__init__(color,alive,pos,attacks)
        self.moves = moves

    def move(self,figures):
        dif_move = []
        bool_1 = 1
        for i in [0,1,-1]:
            for j in [0,1,-1]:
                local_move = self.select(i, j)
                if local_move != 0:
                    dif_move.append(local_move)


        return dif_move if dif_move else 0

"""

n = Knight("white",1,[3,4])
k = Knight("white",1,[4,2])
q = Queen("black",1,[3,2])
b = Bishop("black",1,[4,5])
r = Rook("white",1,[4,4])
p1 = Pawn("black",1,[6,1])
p2 = Pawn("black",1,[7,4])
p3 = Pawn("white",1,[2,1])
p4 = Pawn("white",1,[7,2])

places = []

places.append(k)
places.append(q)
places.append(b)
places.append(r)
places.append(n)
places.append(p1)
places.append(p2)
places.append(p3)
places.append(p4)

pieces = [
    ("Король (K)", "K", k),
    ("Ферзь (Q)", "Q", q),
    ("Слон (B)", "B", b),
    ("Ладья (R)", "R", r),
    ("Конь (N)", "N", n),
    ("Пешка 1 (P)", "P", p1),
    ("Пешка 2 (P)", "P", p2),
    ("Пешка 3 (P)", "P", p3),
    ("Пешка 4 (P)", "P", p4),
]

for title, symbol, fig in pieces:
    moves = fig.move(places)
    moves = moves if isinstance(moves, list) else []
    print(f"=== {title} на позиции {fig.pos} ===")
    for row in range(8, 0, -1):
        line = []
        for col in range(1, 9):
            if [row, col] == fig.pos:
                line.append(symbol)
            elif [row, col] in moves:
                line.append("*")
            else:
                line.append(".")
        print(f"{row} | " + " ".join(line))
    print("  +----------------")
    print("    1 2 3 4 5 6 7 8\n")

for i in places:
    print(i.pos[0], i.pos[1], "  ", i.alive)

a = n.do_move([2,2],places,n.move(places))
bb = b.do_move([7,2],places,b.move(places))
rr = r.do_move([4,8],places,r.move(places))

for title, symbol, fig in pieces:
    moves = fig.move(places)
    moves = moves if isinstance(moves, list) else []
    print(f"=== {title} на позиции {fig.pos} ===")
    for row in range(8, 0, -1):
        line = []
        for col in range(1, 9):
            if [row, col] == fig.pos:
                line.append(symbol)
            elif [row, col] in moves:
                line.append("*")
            else:
                line.append(".")
        print(f"{row} | " + " ".join(line))
    print("  +----------------")
    print("    1 2 3 4 5 6 7 8\n")

for i in places:
    print(i.pos[0], i.pos[1], "  ", i.alive)