import map
import random

# Generated room tracking
Lx = []
Ly = []

def get_square_at(xin, yin):
    for i, (xx, yy) in enumerate(zip(map.x, map.y)):
        if xx == xin and yy == yin:
            return i, map.id[i]
    return None

def create_square(new_x, new_y, new_id, new_genID):
    map.x.append(new_x)
    map.y.append(new_y)
    map.id.append(new_id)
    map.genID.append(new_genID)

def start():
    Lx.append(0)
    Ly.append(0)
    create_square(0, 0, "x", 0)
    create_square(1, 0, "□", 0)
    create_square(-1, 0, "□", 0)
    create_square(0, 1, "C", 7)
    create_square(2, 0, "□", 4)
    create_square(-2, 0, "□", 1)

def create_mon(new_id):
    if new_id != "□" and new_id != "C":
        if new_id == "K":
            create_monster(4+map.runscompleted, 2, 0, 2, "K")
        elif new_id == "S":
            create_monster(2+map.runscompleted, 3, 0, 1, "S")
        elif new_id == "F":
            create_monster(6+map.runscompleted, 4+2*map.runscompleted, 0, 3+map.runscompleted, "F")
        elif new_id == "L":
            create_monster(10+map.runscompleted*2, 3, 1, 4, "L")
        elif new_id == "O":
            create_monster(10+map.runscompleted*2, 8, 2, 6, "O")
        elif new_id == "T":
            if map.lvl < 6:
                create_monster(16+map.runscompleted*2, 6+2*map.runscompleted, 3, 7+map.runscompleted, "T")
            else:
                create_monster(16+map.runscompleted*2, 10+2*map.runscompleted, 4, 12+2*map.runscompleted, "T")
        elif new_id == "G":
            create_monster(10+map.runscompleted*3, 6, 4, 7, "G")
        elif new_id == "Ø":
            create_monster(20+map.runscompleted*2, 10, 2, 12, "Ø")
        elif new_id == "Ŧ":
            create_monster(50+map.runscompleted*10, 12+2*map.runscompleted, 4, 0, "Ŧ")
        elif new_id == "B":
            create_monster(10+map.runscompleted*2, 10, 8, 16, "B")
        elif new_id == "Þ":
            create_monster(26+map.runscompleted*4, 12+2*map.runscompleted, 8, 30+2*map.runscompleted, "Þ")
        elif new_id == "E":
            create_monster(10+map.runscompleted*2, 8, 12, 20, "E")
        elif new_id == "W":
            create_monster(30+map.runscompleted*5, 20, 6, 40, "W")
        elif new_id == "D":
            create_monster(30+map.runscompleted*5, 20, 10, 55, "D")
        elif new_id == "H":
            create_monster(20+map.runscompleted*5, 24, 8, 40, "H")
        elif new_id == "P":
            create_monster(10+map.runscompleted*4, 12+2*map.runscompleted, 15, 25+2*map.runscompleted, "P")
        elif new_id == "Ω":
            create_monster(100+map.runscompleted*20, 30+2*map.runscompleted, 15, 0, "Ω")

def create_monster(new_hp, new_damage, new_defense, new_exp, new_id, placeID=None):
    if placeID is None:
        placeID = len(map.id)-1
    map.Mhp.append(new_hp)
    map.Mdamage.append(new_damage)
    map.Mdefense.append(new_defense)
    map.Mexp.append(new_exp)
    map.Mid.append(new_id)
    map.MplaceID.append(placeID) 

def emptyT(xc, yc):
    create_square(xc, yc, "□", 0)
    create_square(xc, yc+1, "□", 0)
    create_square(xc, yc-1, "□", 0)
    create_square(xc, yc+2, "□", 3)
    create_square(xc, yc-2, "□", 2)
    create_square(xc+1, yc, "□", 0)
    create_square(xc-1, yc, "□", 0)
    create_square(xc+2, yc, "□", 4)
    create_square(xc-2, yc, "□", 1)

def central(xc, yc, Mc, M1, M2):
    create_square(xc, yc, Mc, 0)
    create_mon(Mc)
    create_square(xc, yc+1, "□", 0)
    create_square(xc, yc-1, "□", 0)
    create_square(xc, yc+2, "□", 3)
    create_square(xc, yc-2, "□", 2)
    create_square(xc+1, yc, "□", 0)
    create_square(xc-1, yc, "□", 0)
    create_square(xc+2, yc, "□", 4)
    create_square(xc-2, yc, "□", 1)
    create_square(xc-1, yc-1, M1, 0)
    create_mon(M1)
    create_square(xc-1, yc+1, M2, 0)
    create_mon(M2)
    create_square(xc+1, yc-1, M2, 0)
    create_mon(M2)
    create_square(xc+1, yc+1, M1, 0)
    create_mon(M1)

def chest_ally(xc, yc, M, gen):
    if gen == 1 or gen == 4:
        create_square(xc, yc, "□", 0)
        create_square(xc, yc+1, "C", 0)
        create_square(xc+1, yc, M, 0)
        create_mon(M)
        create_square(xc-1, yc, M, 0)
        create_mon(M)
        create_square(xc+2, yc, "□", 4)
        create_square(xc-2, yc, "□", 1)
    if gen == 2 or gen == 3:
        create_square(xc, yc, "□", 0)
        create_square(xc, yc+1, M, 0)
        create_mon(M)
        create_square(xc-1, yc, "C", 0)
        create_square(xc, yc-1, M, 0)
        create_mon(M)
        create_square(xc, yc+2, "□", 3)
        create_square(xc, yc-2, "□", 2)

def chestroom(xc, yc, M1, M2, gen):
    if gen == 1:
        xc2 = xc-5
        if (xc2/5, yc/5) in zip(Lx, Ly):
            able = False
        else:
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
    if gen == 2:
        yc2 = yc-5
        if (xc/5, yc2/5) in zip(Lx, Ly):
            able = False
        else:
            able = True
            Lx.append(xc/5)
            Ly.append(yc2/5)
    if gen == 3:
        yc2 = yc+5
        if (xc/5, yc2/5) in zip(Lx, Ly):
            able = False
        else:
            Lx.append(xc/5)
            Ly.append(yc2/5)
            able = True
            save = yc
            yc = yc2
            yc2 = save
    if gen == 4:
        xc2 = xc+5
        if (xc2/5, yc/5) in zip(Lx, Ly):
            able = False
        else:
            Lx.append(xc2/5)
            Ly.append(yc/5)
            able = True
            save = xc
            xc = xc2
            xc2 = save
    if able == False:
        if M2 != "□" and M2 != "C":
            chest_ally(xc, yc, M2, gen)
        else:
            chest_ally(xc, yc, M1, gen)
        return
    if gen == 1 or gen == 4:
        create_square(xc, yc, M1, 0)
        create_mon(M1)
        create_square(xc, yc-1, M2, 0)
        create_mon(M2)
        create_square(xc, yc+1, M2, 0)
        create_mon(M2)
        create_square(xc-1, yc, "□", 0)
        create_square(xc+1, yc, "□", 0)
        create_square(xc+2, yc, "□", 4)
        create_square(xc-2, yc, "□", 0)
        create_square(xc-1, yc-1, "□", 0)
        create_square(xc-1, yc+1, "□", 0)
        create_square(xc+1, yc-1, "□", 0)
        create_square(xc+1, yc+1, "□", 0)
        create_square(xc-2, yc-1, "C", 0)
        create_square(xc-2, yc+1, "□", 0)
        create_square(xc2, yc, M1, 0)
        create_mon(M1)
        create_square(xc2, yc-1, M2, 0)
        create_mon(M2)
        create_square(xc2, yc+1, M2, 0)
        create_mon(M2)
        create_square(xc2-1, yc, "□", 0)
        create_square(xc2+1, yc, "□", 0)
        create_square(xc2+2, yc, "□", 0)
        create_square(xc2-2, yc, "□", 1)
        create_square(xc2-1, yc-1, "□", 0)
        create_square(xc2-1, yc+1, "□", 0)
        create_square(xc2+1, yc-1, "□", 0)
        create_square(xc2+1, yc+1, "□", 0)
        create_square(xc2+2, yc-1, "C", 0)
        create_square(xc2+2, yc+1, "□", 0)
    elif gen == 2 or gen == 3:
        create_square(xc, yc, M1, 0)
        create_mon(M1)
        create_square(xc-1, yc, M2, 0)
        create_mon(M2)
        create_square(xc+1, yc, M2, 0)
        create_mon(M2)
        create_square(xc, yc-1, "□", 0)
        create_square(xc, yc+1, "□", 0)
        create_square(xc, yc+2, "□", 3)
        create_square(xc, yc-2, "□", 0)
        create_square(xc-1, yc-1, "□", 0)
        create_square(xc-1, yc+1, "□", 0)
        create_square(xc+1, yc-1, "□", 0)
        create_square(xc+1, yc+1, "□", 0)
        create_square(xc-1, yc-2, "C", 0)
        create_square(xc+1, yc-2, "□", 0)
        create_square(xc, yc2, M1, 0)
        create_mon(M1)
        create_square(xc-1, yc2, M2, 0)
        create_mon(M2)
        create_square(xc+1, yc2, M2, 0)
        create_mon(M2)
        create_square(xc, yc2-1, "□", 0)
        create_square(xc, yc2+1, "□", 0)
        create_square(xc, yc2+2, "□", 0)
        create_square(xc, yc2-2, "□", 2)
        create_square(xc-1, yc2-1, "□", 0)
        create_square(xc-1, yc2+1, "□", 0)
        create_square(xc+1, yc2-1, "□", 0)
        create_square(xc+1, yc2+1, "□", 0)
        create_square(xc-1, yc2+2, "C", 0)
        create_square(xc+1, yc2+2, "□", 0)

def longcave(xc, yc, M1, M2, gen):
    if gen == 1:
        xc2 = xc-5
        if (xc2/5, yc/5) in zip(Lx, Ly):
            able = False
        else:
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
    elif gen == 2:
        yc2 = yc-5
        if (xc/5, yc2/5) in zip(Lx, Ly):
            able = False
        else:
            able = True
            Lx.append(xc/5)
            Ly.append(yc2/5)
    elif gen == 3:
        yc2 = yc+5
        if (xc/5, yc2/5) in zip(Lx, Ly):
            able = False
        else:
            Lx.append(xc/5)
            Ly.append(yc2/5)
            able = True
            save = yc
            yc = yc2
            yc2 = save
    elif gen == 4:
        xc2 = xc+5
        if (xc2/5, yc/5) in zip(Lx, Ly):
            able = False
        else:
            Lx.append(xc2/5)
            Ly.append(yc/5)
            able = True
            save = xc
            xc = xc2
            xc2 = save
    if able == False:
        if M2 != "□" and M2 != "C":
            chest_ally(xc, yc, M2, gen)
        else:
            chest_ally(xc, yc, M1, gen)
        return
    if gen == 1 or gen == 4:
        create_square(xc, yc, M1, 0)
        create_mon(M1)
        create_square(xc, yc-1, M2, 0)
        create_mon(M2)
        create_square(xc, yc+1, M2, 0)
        create_mon(M2)
        create_square(xc-1, yc, "□", 0)
        create_square(xc+1, yc, "□", 0)
        create_square(xc+2, yc, "□", 4)
        create_square(xc-2, yc, "□", 0)
        create_square(xc-1, yc-1, "□", 0)
        create_square(xc-1, yc+1, "□", 0)
        create_square(xc-2, yc-1, "□", 5)
        create_square(xc-2, yc+1, "□", 0)
        create_square(xc-2, yc-2, "C", 6)
        create_square(xc2, yc, M1, 0)
        create_mon(M1)
        create_square(xc2, yc-1, M2, 0)
        create_mon(M2)
        create_square(xc2, yc+1, M2, 0)
        create_mon(M2)
        create_square(xc2-1, yc, "□", 0)
        create_square(xc2+1, yc, "□", 0)
        create_square(xc2+2, yc, "□", 0)
        create_square(xc2-2, yc, "□", 1)
        create_square(xc2+1, yc-1, "□", 0)
        create_square(xc2+1, yc+1, "□", 0)
        create_square(xc2+2, yc-1, "□", 0)
        create_square(xc2+2, yc+1, "□", 0)
    elif gen == 2 or gen == 3:
        create_square(xc, yc, M1, 0)
        create_mon(M1)
        create_square(xc-1, yc, M2, 0)
        create_mon(M2)
        create_square(xc+1, yc, M2, 0)
        create_mon(M2)
        create_square(xc, yc-1, "□", 0)
        create_square(xc, yc+1, "□", 0)
        create_square(xc, yc+2, "□", 3)
        create_square(xc, yc-2, "□", 0)
        create_square(xc-1, yc-1, "□", 0)
        create_square(xc+1, yc-1, "□", 0)
        create_square(xc-1, yc-2, "□", 5)
        create_square(xc+1, yc-2, "□", 0)
        create_square(xc-2, yc-2, "C", 0)
        create_square(xc, yc2, M1, 0)
        create_mon(M1)
        create_square(xc-1, yc2, M2, 0)
        create_mon(M2)
        create_square(xc+1, yc2, M2, 0)
        create_mon(M2)
        create_square(xc, yc2-1, "□", 0)
        create_square(xc, yc2+1, "□", 0)
        create_square(xc, yc2+2, "□", 0)
        create_square(xc, yc2-2, "□", 2)
        create_square(xc-1, yc2+1, "□", 0)
        create_square(xc+1, yc2+1, "□", 0)
        create_square(xc-1, yc2+2, "□", 0)
        create_square(xc+1, yc2+2, "□", 0)

def bosscave(xc, yc, MBoss, M, gen):
    able = False
    if gen == 1 or gen == 2:
        xc2 = xc-5
        yc2 = yc-5
        if (xc2/5, yc2/5) not in zip(Lx, Ly) and (xc2/5, yc/5) not in zip(Lx, Ly) and (xc/5, yc2/5) not in zip(Lx, Ly):
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
            Lx.append(xc/5)
            Ly.append(yc2/5)
            Lx.append(xc2/5)
            Ly.append(yc2/5)
    elif gen == 3 or gen == 4:
        xc = xc+5
        yc = yc+5
        xc2 = xc-5
        yc2 = yc-5
        if (xc/5, yc/5) not in zip(Lx, Ly) and (xc2/5, yc/5) not in zip(Lx, Ly) and (xc/5, yc2/5) not in zip(Lx, Ly):
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
            Lx.append(xc/5)
            Ly.append(yc2/5)
            Lx.append(xc/5)
            Ly.append(yc/5)
    if able == True:
        create_square(xc, yc, "□", 5)
        create_square(xc, yc+1, "□", 0)
        create_square(xc, yc-1, "□", 0)
        create_square(xc, yc+2, "□", 3)
        create_square(xc, yc-2, "□", 0)
        create_square(xc+1, yc, "□", 0)
        create_square(xc-1, yc, "□", 0)
        create_square(xc+2, yc, "□", 4)
        create_square(xc-2, yc, M, 0)
        create_mon(M)
        create_square(xc-1, yc-1, "□", 0)
        create_square(xc-1, yc+1, "□", 0)
        create_square(xc+1, yc-1, "□", 0)
        create_square(xc+1, yc+1, "□", 0)
        create_square(xc-2, yc-1, "□", 0)
        create_square(xc-2, yc+1, "□", 0)
        create_square(xc-1, yc-2, "□", 0)
        create_square(xc2, yc2, "□", 5)
        create_square(xc2, yc2+1, "□", 0)
        create_square(xc2, yc2-1, "□", 0)
        create_square(xc2, yc2+2, "□", 0)
        create_square(xc2, yc2-2, "□", 2)
        create_square(xc2+1, yc2, "□", 0)
        create_square(xc2-1, yc2, "□", 0)
        create_square(xc2+2, yc2, "□", 0)
        create_square(xc2-2, yc2, "□", 1)
        create_square(xc2-1, yc2-1, "□", 0)
        create_square(xc2+1, yc2-1, "□", 0)
        create_square(xc2+1, yc2+1, "□", 0)
        create_square(xc2+2, yc2+1, "□", 0)
        create_square(xc2+1, yc2+2, "□", 0)
        create_square(xc2+2, yc2+2, "□", 0)
        create_square(xc2+1, yc, M, 0)
        create_mon(M)
        create_square(xc2+2, yc, "□", 0)
        create_square(xc2+2, yc+1, "□", 0)
        create_square(xc2, yc-1, "□", 0)
        create_square(xc2, yc-2, "□", 0)
        create_square(xc2+1, yc-2, M, 0)
        create_mon(M)
        create_square(xc2+2, yc-2, "□", 0)
        create_square(xc2+1, yc-1, "□", 0)
        create_square(xc2+2, yc-1, MBoss, 0)
        create_mon(MBoss)
        create_square(xc, yc2, "□", 5)
        create_square(xc+1, yc2, "□", 0)
        create_square(xc-1, yc2, "□", 0)
        create_square(xc-2, yc2, "□", 0)
        create_square(xc, yc2-1, "□", 0)
        create_square(xc, yc2+1, "□", 0)
        create_square(xc, yc2+2, M, 0)
        create_mon(M)
        create_square(xc-1, yc2-1, "□", 0)
        create_square(xc-1, yc2+1, "□", 0)
        create_square(xc+1, yc2+1, "□", 0)
        create_square(xc+1, yc2-1, "C", 0)
        create_square(xc-2, yc2+1, M, 0)
        create_mon(M)
        create_square(xc+1, yc2+2, "□", 0)
    else:
        if gen == 1 or gen == 2:
            emptyT(xc,yc)
        else:
            emptyT(xc2,yc2)

def wormboss(xc, yc, M, gen):
    if gen == 1:
        xc2 = xc-5
        yc2 = yc-5
        if (xc2/5, yc/5) not in zip(Lx, Ly) and (xc2/5, yc2/5) not in zip(Lx, Ly) and (xc/5, yc2/5) not in zip(Lx, Ly):
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
            Lx.append(xc2/5)
            Ly.append(yc2/5)
            Lx.append(xc/5)
            Ly.append(yc2/5)
        else:
            able = False
    elif gen == 2:
        xc2 = xc+5
        yc2 = yc-5
        if (xc2/5, yc/5) not in zip(Lx, Ly) and (xc2/5, yc2/5) not in zip(Lx, Ly) and (xc/5, yc2/5) not in zip(Lx, Ly):
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
            Lx.append(xc2/5)
            Ly.append(yc2/5)
            Lx.append(xc/5)
            Ly.append(yc2/5)
            save = xc2
            xc2 = xc
            xc = save
        else:
            able = False
    elif gen == 3:
        xc2 = xc-5
        yc2 = yc+5
        if (xc2/5, yc/5) not in zip(Lx, Ly) and (xc2/5, yc2/5) not in zip(Lx, Ly) and (xc/5, yc2/5) not in zip(Lx, Ly):
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
            Lx.append(xc2/5)
            Ly.append(yc2/5)
            Lx.append(xc/5)
            Ly.append(yc2/5)
            save = yc2
            yc2 = yc
            yc = save
        else:
            able = False
    elif gen == 4:
        xc2 = xc+5
        yc2 = yc+5
        if (xc2/5, yc/5) not in zip(Lx, Ly) and (xc2/5, yc2/5) not in zip(Lx, Ly) and (xc/5, yc2/5) not in zip(Lx, Ly):
            able = True
            Lx.append(xc2/5)
            Ly.append(yc/5)
            Lx.append(xc2/5)
            Ly.append(yc2/5)
            Lx.append(xc/5)
            Ly.append(yc2/5)
            save = yc2
            yc2 = yc
            yc = save
            save = xc2
            xc2 = xc
            xc = save
        else:
            able = False
    if able == True:
        create_square(xc, yc, "□", 5)
        create_square(xc, yc+1, "□", 0)
        create_square(xc+1, yc, "□", 0)
        create_square(xc+1, yc+1, "□", 8)
        create_square(xc+2, yc, "□", 0)
        create_square(xc-1, yc, M, 0)
        create_mon(M)
        create_square(xc-2, yc, "□", 5)
        create_square(xc+1, yc-1, "□", 0)
        create_square(xc, yc-1, "□", 0)
        create_square(xc, yc-2, "□", 0)
        create_square(xc-1, yc-1, "□", 0)
        create_square(xc-1, yc-2, "□", 0)
        create_square(xc-2, yc-1, "□", 0)
        create_square(xc-2, yc-2, "◉", 0)
        map.wormplaceID[2] = len(map.id)-1
        create_square(xc2, yc2, "□", 5)
        create_square(xc2, yc2-1, "□", 0)
        create_square(xc2-1, yc2, "□", 0)
        create_square(xc2-1, yc2-1, "□", 0)
        create_square(xc2-2, yc2, "□", 0)
        create_square(xc2+1, yc2, M, 0)
        create_mon(M)
        create_square(xc2+2, yc2, "□", 0)
        create_square(xc2-1, yc2+1, "□", 0)
        create_square(xc2, yc2+1, "□", 0)
        create_square(xc2, yc2+2, "□", 5)
        create_square(xc2+1, yc2+1, "□", 0)
        create_square(xc2+1, yc2+2, "□", 0)
        create_square(xc2+2, yc2+1, "□", 0)
        create_square(xc2+2, yc2+2, "◉", 0)
        map.wormplaceID[0] = len(map.id)-1
        create_square(xc2, yc, "□", 5)
        create_square(xc2-1, yc, "□", 0)
        create_square(xc2, yc+1, "□", 0)
        create_square(xc2-1, yc+1, "□", 0)
        create_square(xc2, yc+2, "□", 0)
        create_square(xc2, yc-1, M, 0)
        create_mon(M)
        create_square(xc2, yc-2, "□", 0)
        create_square(xc2+1, yc+1, "□", 0)
        create_square(xc2+1, yc, "□", 0)
        create_square(xc2+2, yc, "□", 0)
        create_square(xc2+1, yc-1, "□", 0)
        create_square(xc2+2, yc-1, "□", 0)
        create_square(xc2+1, yc-2, "□", 0)
        create_square(xc2+2, yc-2, "□", 5)
        create_square(xc, yc2, "□", 5)
        create_square(xc+1, yc2, "□", 0)
        create_square(xc, yc2-1, "□", 0)
        create_square(xc+1, yc2-1, "□", 0)
        create_square(xc, yc2-2, "□", 0)
        create_square(xc, yc2+1, M, 0)
        create_mon(M)
        create_square(xc, yc2+2, "□", 0)
        create_square(xc-1, yc2-1, "□", 0)
        create_square(xc-1, yc2, "□", 0)
        create_square(xc-2, yc2, "□", 0)
        create_square(xc-1, yc2+1, "□", 5)
        create_square(xc-2, yc2+1, "□", 0)
        create_square(xc-1, yc2+2, "□", 0)
        create_square(xc-2, yc2+2, "◉", 0)
        map.wormplaceID[1] = len(map.id)-1
    else:
        central(xc, yc, "E", M, "□")

def shop(xc, yc):
    create_square(xc, yc, "$", 0)
    create_square(xc, yc+1, "□", 0)
    create_square(xc, yc-1, "□", 0)
    create_square(xc, yc+2, "□", 3)
    create_square(xc, yc-2, "□", 2)
    create_square(xc+1, yc, "□", 0)
    create_square(xc-1, yc, "□", 0)
    create_square(xc+2, yc, "□", 4)
    create_square(xc-2, yc, "□", 1)

def miniboss():
    map.beëlzebub_summoned == True
    map.genID[map.id.index("x")] = 0
    xnow = map.x[map.id.index("x")]
    ynow = map.y[map.id.index("x")]
    xc = xnow+2
    yc = ynow-3
    if (xc/5, yc/5) in zip(Lx, Ly):
        return
    create_square(xc, yc+1, "□", 0)
    create_square(xc, yc-1, "□", 0)
    create_square(xc, yc, "□", 5)
    create_square(xc-1, yc-1, "□", 0)
    create_square(xc+1, yc+1, "□", 0)
    create_square(xc+1, yc-1, "ɓ", 0)
    create_monster(50+10*map.runscompleted, 18+2*map.runscompleted, 8, 80, "ɓ")
    create_square(xc-1, yc+1, "□", 0)
    create_square(xc-1, yc+2, "□", 0)
    create_square(xc-2, yc+2, "□", 0)
    
def gen(gen):
    map.genID[map.id.index("x")] = 0
    xnow = map.x[map.id.index("x")]
    ynow = map.y[map.id.index("x")]
    room = random.randint(1,6)
    if gen == 1:
        xcentre = xnow-3
        ycentre = ynow
        if (xcentre/5, ycentre/5) in zip(Lx, Ly):
            return
        Lx.append(xcentre/5)
        Ly.append(ycentre/5)
    elif gen == 4:
        xcentre = xnow+3
        ycentre = ynow
        if (xcentre/5, ycentre/5) in zip(Lx, Ly):
            return
        Lx.append(xcentre/5)
        Ly.append(ycentre/5)
    elif gen == 2:
        xcentre = xnow
        ycentre = ynow-3
        if (xcentre/5, ycentre/5) in zip(Lx, Ly):
            return
        Lx.append(xcentre/5)
        Ly.append(ycentre/5)
    elif gen == 3:
        xcentre = xnow
        ycentre = ynow+3
        if (xcentre/5, ycentre/5) in zip(Lx, Ly):
            return
        Lx.append(xcentre/5)
        Ly.append(ycentre/5)
    elif gen == 5:
        for dx, dy in ((1, 0), (-1, 0), (0, -1), (0, 1)):
            res = get_square_at(xnow + dx, ynow + dy)
            if res is None:
                continue
            place, newid = res
            if newid == "□":
                if map.lvl <= 6:
                    create_monster(2+map.runscompleted,6, map.lvl, 1, "S", place)
                    map.id[place] = "S"
                elif map.lvl == 7 or map.lvl == 8:
                    create_monster(10+map.runscompleted*2, 8, 12, 20, "E", place)
                    map.id[place] = "E"
                else:
                    create_monster(10+map.runscompleted*4, 12, 15, 25, "P", place)
                    map.id[place] = "P"
        return
    if map.lvl == 1:
        if room == 1:
            emptyT(xcentre,ycentre)
        elif room == 2:
            chest_ally(xcentre, ycentre, "K", gen)
        elif room == 3:
            central(xcentre, ycentre, "□", "S", "S")
        elif room == 4:
            central(xcentre, ycentre, "□", "□", "K")
        elif room == 5:
            if map.runscompleted < 2:
                chest_ally(xcentre, ycentre, "□", gen)
            else:
                chestroom(xcentre, ycentre, "K", "K", gen)
        elif room == 6:
            central(xcentre, ycentre, "C", "S", "K")
    elif map.lvl == 2:
        if room == 1:
            chestroom(xcentre, ycentre, "□", "F", gen)
        elif room == 2:
            emptyT(xcentre,ycentre)
        elif room == 3:
            central(xcentre, ycentre, "C", "K", "L")
        elif room == 4:
            if map.runscompleted < 2:
                central(xcentre, ycentre, "L", "□", "□")
            else:
                longcave(xcentre, ycentre, "F", "S", gen)
        elif room == 5:
            chest_ally(xcentre, ycentre, "L", gen)
        elif room == 6:
            if map.runscompleted < 3:
                central(xcentre, ycentre, "F", "□", "□")
            else:
                shop(xcentre, ycentre)
    elif map.lvl == 3:
        if room == 1:
            chestroom(xcentre, ycentre, "F", "F", gen)
        if room == 2:
            central(xcentre, ycentre, "T", "□", "□")
        if room == 3:
            if map.runscompleted < 3:
                central(xcentre, ycentre, "□", "O", "□")
            else:
                shop(xcentre, ycentre)
        if room == 4:
            emptyT(xcentre, ycentre)
        if room == 5:
            if map.runscompleted < 2:
                chest_ally(xcentre, ycentre, "T", gen)
            else:
                longcave(xcentre, ycentre, "T", "□", gen)
        if room == 6:
            central(xcentre, ycentre, "□", "O", "O")
    elif map.lvl == 4:
        if room == 1:
            emptyT(xcentre, ycentre)
        if room == 2:
            chest_ally(xcentre, ycentre, "G", gen)
        if room == 3:
            chestroom(xcentre, ycentre, "□", "G", gen)
        if room == 4:
            central(xcentre, ycentre, "Ø", "O", "□")
        if room == 5:
            central(xcentre, ycentre, "□", "T", "□")
        if room == 6:
            if map.runscompleted < 3:
                central(xcentre, ycentre, "O", "O", "O")
            else:
                shop(xcentre, ycentre)
    elif map.lvl == 5:
        bosscave(xcentre, ycentre, "Ŧ", "T", gen)
    elif map.lvl == 6:
        if room == 1:
            emptyT(xcentre, ycentre)
        if room == 2:
            if map.runscompleted < 2:
                chest_ally(xcentre, ycentre, "T", gen)
            else:
                longcave(xcentre, ycentre, "T", "□", gen)
        if room == 3:
            chestroom(xcentre, ycentre, "Þ", "□", gen)
        if room == 4:
            if map.runscompleted < 3:
                central(xcentre, ycentre, "B", "□", "□")
            else:
                shop(xcentre, ycentre)
        if room == 5:
            central(xcentre, ycentre, "B", "B", "□")
        if room == 6:
            bosscave(xcentre, ycentre, "Þ", "T", gen)
    elif map.lvl == 7:
        if room == 1:
            if map.runscompleted < 3:
                emptyT(xcentre, ycentre)
            else:
                shop(xcentre, ycentre)
        if room == 2:
            chest_ally(xcentre, ycentre, "W", gen)
        if room == 3:
            if map.runscompleted < 2:
                chestroom(xcentre, ycentre, "Þ", "T", gen)
            else:
                longcave(xcentre, ycentre, "Þ", "T", gen)
        if room == 4:
            central(xcentre, ycentre, "E", "W", "□")
        if room == 5:
            central(xcentre, ycentre, "B", "B", "B")
        if room == 6:
            bosscave(xcentre, ycentre, "W", "Þ", gen)
    elif map.lvl == 8:
        wormboss(xcentre, ycentre, "W", gen)
    elif map.lvl == 9:
        if room == 1:
            if map.runscompleted < 3:
                emptyT(xcentre, ycentre)
            else:
                shop(xcentre, ycentre)
        if room == 2:
            chest_ally(xcentre, ycentre, "D", gen)
        if room == 3:
            chestroom(xcentre, ycentre, "D", "H", gen) 
        if room == 4:
            central(xcentre, ycentre, "P", "D", "□")
        if room == 5:
            longcave(xcentre, ycentre, "H", "P", gen)
        if room == 6:
            bosscave(xcentre, ycentre, "D", "H", gen)
    elif map.lvl == 10:
        bosscave(xcentre, ycentre, "Ω", "D", gen)