from rule import check
from copy import deepcopy
from create import create_desk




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

    def check_check(self, figures, dif_move):
        count = 1 if self.color == "white" else 2
        new_dif_move = []
        self_idx = figures.index(self)

        for i in dif_move:
            temp_figures = deepcopy(figures)
            temp_self = temp_figures[self_idx]
            temp_self.do_move(i, temp_figures, dif_move)

            white = create_desk("white", temp_figures)
            black = create_desk("black", temp_figures)
            if check(white, black, count, temp_figures) == 0:
                new_dif_move.append(i)

        return new_dif_move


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
        dif_move = self.check_check(figures,dif_move)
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

        dif_move = self.check_check(figures, dif_move)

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

        dif_move = self.check_check(figures, dif_move)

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

        dif_move = self.check_check(figures, dif_move)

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
                    if i.pos[0] == (self.pos[0] + 2) and i.pos[1] == self.pos[1] or i.pos[0] == (self.pos[0] + 1) and i.pos[1] == (self.pos[1]):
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
                    if i.pos[0] == (self.pos[0] - 2) and i.pos[1] == self.pos[1] or i.pos[0] == (self.pos[0] - 1) and i.pos[1] == self.pos[1]:
                        break
                    else:
                        bool_1 = 1
                if bool_1:
                    dif_move.append([self.pos[0] - 2, self.pos[1]])

        dif_move = self.check_check(figures, dif_move)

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

        dif_move = self.check_check(figures, dif_move)

        return dif_move


    def attack(self,figures):
        dif_move = []
        for i in [0,1,-1]:
            for j in [0,1,-1]:
                if self.select(i, j):
                    dif_move.append(self.select(i, j))
        return dif_move


    def short_swap(self,figures,white,black):
        if self.color == "white":
            if black[0][4] == 0 and black[0][5] == 0 and black[0][6] == 0:
                if self.all_moves == 0:
                    for fig in figures:
                        if fig.pos == [1, 7] or fig.pos == [1, 6]:
                            return 0
                    for fig in figures:
                        if fig.pos == [1, 8]:
                            if fig.all_moves == 0:
                                fig.pos = [1, 6]
                                self.pos = [1, 7]
                                fig.all_moves += 1
                                self.all_moves += 1
                                return 1
        else:
            if white[7][4] == 0 and white[7][5] == 0 and white[7][6] == 0:
                print(1)
                if self.all_moves == 0:
                    for fig in figures:
                        if fig.pos == [8, 7] or fig.pos == [8, 6]:
                            return 0
                    for fig in figures:
                        if fig.pos == [8, 8]:
                            if fig.all_moves == 0:
                                fig.pos = [8, 6]
                                self.pos = [8, 7]
                                fig.all_moves += 1
                                self.all_moves += 1
                                return 1
        return 0

    def long_swap(self, figures, white, black):
        if self.color == "white":
            if black[0][4] == 0 and black[0][3] == 0 and black[0][2] == 0:
                if self.all_moves == 0:
                    for fig in figures:
                        if fig.pos == [1, 4] or fig.pos == [1, 3] or fig.pos == [1, 2]:
                            return 0
                    for fig in figures:
                        if fig.pos == [1, 1]:
                            if fig.all_moves == 0:
                                fig.pos = [1, 4]
                                self.pos = [1, 3]
                                fig.all_moves += 1
                                self.all_moves += 1
                                return 1
        else:
            if white[7][4] == 0 and white[7][3] == 0 and white[7][2] == 0:
                print(1)
                if self.all_moves == 0:
                    for fig in figures:
                        if fig.pos == [8, 4] or fig.pos == [8, 3] or fig.pos == [8, 2]:
                            return 0
                    for fig in figures:
                        if fig.pos == [8, 1]:
                            if fig.all_moves == 0:
                                fig.pos = [8, 4]
                                self.pos = [8, 3]
                                fig.all_moves += 1
                                self.all_moves += 1
                                return 1
        return 0

