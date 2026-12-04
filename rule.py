def check(white, black,count,figures):
    for i in figures:
        if count % 2 == 1:
            if i.name == "K" and i.color == "white":
                if black[i.pos[0]-1][i.pos[1]-1] != 0:
                    return 1
                else:
                    return 0
        else:
            if i.name == "K" and i.color == "black":
                if white[i.pos[0]-1][i.pos[1]-1] != 0:
                    return 1
                else:
                    return 0
    return None


def fifty(input_str,figures,number,count_alive):
    count = 0
    if input_str[0] == "P":
        number = 0
    for i in figures:
        if i.alive == 0:
            count += 1
    if count != count_alive:
        number = 0
    number+=1
    return number,count_alive


def third_return(pos_list):
    length = len(pos_list)
    if length >= 5:
        for i in range(0,length,2):
            for j in range(i+1,length,2):
                for k in range(j+1,length,2):
                    if i == j == k:
                        return 1
    if length >= 6:
        for i in range(1,length,2):
            for j in range(i+1,length,2):
                for k in range(j+1,length,2):
                    if i == j == k:
                        return 1
    return 0

