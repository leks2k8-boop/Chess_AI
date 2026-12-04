from create import *
from rule import *
from figures import *

d_figures = create_fig() #создает все фигуры и создает словарь (название: фигура)
char_in_int = {"A":1,"B":2,"C":3,"D":4,"E":5,"F":6,"G":7,"H":8,"a":1,"b":2,"c":3,"d":4,"e":5,"f":6,"g":7,"h":8}
fig_names = ["K","Q","R","B","N","P"]
pos_list = [create_line(d_figures.values())]
count = 1
step = ""
number = 0
count_alive = 0
all_moves = []

while step != "stop game":
    bool_1 = 1
    figures = list(d_figures.values()) #создает список фигур
    white_tensor = create_desk("white", figures) #какие поля бьют белые фигуры
    black_tensor = create_desk("black", figures) #какие поля бьют черные фигуры
    create_output(figures) # выводит доску
    backup_d_figures = deepcopy(d_figures) # создаем вариант для отката
    count_2 = 0 # для счета кол-ва фигур, которые могут пойти на одну позицию


    if count % 2 == 1:
        color = "white"
    else:
        color = "black"

    all_moves = []
    for i in figures:
        if i.color == color and i.alive:
            print(f"{i.name} {color}:", end = "|")
            for j in i.move(figures):
                print(j[0],j[1], end = "|")
            print()
            all_moves.extend(i.move(figures))

    if not all_moves:
        if check(white_tensor, black_tensor, count, figures):
            print(f"Checkmate, {color} loss")
        else:
            print("Stalemate, draw!")
        break

    backup_d_figures = deepcopy(d_figures)  # создаем вариант для отката

    step = input(f"Please, write your move for ({color}): ")


    if len(step) < 2 or len(step) > 5:
        print("Invalid input, please write again")
        continue
    elif step == "0-0" or step == "0-0-0":
        local_var_3 = 0
        if step == "0-0":
            for fig in figures:
                if fig.name == "K":
                    if fig.color == color:
                        if fig.short_swap(figures,white_tensor,black_tensor) == 0:
                            print("Unreal move")
                            local_var_3 = 1
                            break
            if local_var_3 == 1:
                print("Unreal move")
                local_var_3 = 0
                continue
        else:
            for fig in figures:
                if fig.name == "K":
                    if fig.color == color:
                        if fig.long_swap(figures, white_tensor, black_tensor) == 0:
                            print("Unreal move")
                            local_var_3 = 1
                            break
            if local_var_3 == 1:
                print("Unreal move")
                local_var_3 = 0
                continue

    elif len(step) == 2:
        name = "P"
        local_var_1 = ""
        if step[1] not in char_in_int:
            if step[0] in char_in_int.keys() and 1 <=  int(step[1]) <= 8:
                new_pos = [int(step[1]),char_in_int[step[0]]]
                for fig in figures:
                    if fig.name == "P" and fig.color == color:
                        local_var_1 = fig.move(figures)
                        if new_pos in local_var_1:
                            fig.do_move(new_pos,figures,local_var_1)


        else:
            if step[0] in char_in_int.keys() and step[1] in char_in_int.keys():
                new_pos = [char_in_int[step[1]],char_in_int[step[0]]]
                for fig in figures:
                    if fig.name == "P" and fig.color == color and fig.pos[1] == new_pos[1]:
                        if color == "white":
                            if [fig.pos[0]+1,new_pos[0]] in fig.move(figures):
                                fig.do_move([fig.pos[0]+1,new_pos[0]],figures,fig.move(figures))
                        if color == "black":
                            if [fig.pos[0]-1,new_pos[0]] in fig.move(figures):
                                fig.do_move([fig.pos[0]-1,new_pos[0]],figures,fig.move(figures))
    elif len(step) == 3:
        name = step[0]
        local_var_1 = ""
        local_var_2 = ""
        if step[1] in char_in_int.keys() and 1 <= int(step[2]) <= 8:
            new_pos = [int(step[2]), char_in_int[step[1]]]
            for fig in figures:
                if fig.name == name.upper() and fig.color == color:
                    if new_pos in fig.move(figures):
                        local_var_1 = fig.move(figures)
                        local_var_2 = fig
                        count_2 += 1
            if count_2 == 1:
                local_var_2.do_move(new_pos, figures, local_var_1)
            elif count_2 == 0:
                print("Unreal move")
                continue
            else:
                print("Use more information")
                continue

    elif len(step) == 4:
        name = step[0]
        local_var_1 = ""
        local_var_2 = ""
        if step[2] in char_in_int.keys() and 1 <= int(step[3]) <= 8:
            new_pos = [int(step[3]), char_in_int[step[2]]]
            for fig in figures:
                if fig.name == name.upper() and fig.color == color:
                    local_var_1 = fig.move(figures)
                    if new_pos in local_var_1:
                        if fig.pos[1] == char_in_int[step[1]]:
                            local_var_2 = fig
                            count_2 += 1
            if count_2 == 1:
                local_var_2.do_move(new_pos, figures, local_var_1)
            elif count_2 == 0:
                print("Unreal move")
                continue
            else:
                print("Use more information")
                continue

    else:
        new_pos = [int(step[4]), char_in_int[step[3]]]
        old_pos = [int(step[2]), char_in_int[step[1]]]
        for fig in figures:
            if fig.pos == old_pos:
                fig.do_move(new_pos, figures, fig.move(figures))



    number, count_alive = fifty(step,figures,number,count_alive)
    if number >= 50:
        print("draw")
        break


    count += 1
