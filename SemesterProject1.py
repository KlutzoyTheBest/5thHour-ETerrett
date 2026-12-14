#Name:
#Class: 5th Hour
#Assignment: Semester Project 1

import random, time
from os import remove

#Due to weird time travelling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    },
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.

d20player = random.randint(1,20)
d20enemy = random.randint(1,20)
d20 = random.randint(1,20)
atk20 = random.randint
party_turn = False
enemy_turn = False

print("Rolling.")
print()
time.sleep(1)
print("Rolling..")
print()
time.sleep(1)
print("Rolling...")
print()
time.sleep(1)

partyDict["Astarion"].update({"Init" : d20player+3})
enemyDict["Goblin"].update({"Init" : d20enemy})

if partyDict["Astarion"]["Init"] >= enemyDict["Goblin"]["Init"]:
    party_turn = True
else:
    enemy_turn = True

while party_turn:
    print("Astarion is attacking!")
    time.sleep(1)
    d20 = random.randint(1, 20)
    partyDict["Astarion"]["AtkMod"] += d20
    if partyDict["Astarion"]["AtkMod"] == 1:
        print("You missed!")
        print()
    elif partyDict["Astarion"]["AtkMod"] >= enemyDict["Goblin"]["AC"]:
        partyDict["Astarion"]["AtkMod"] -= d20
        while enemyDict["Goblin"]["HP"] > 0 and partyDict["Astarion"]["HP"] > 0:
            if d20 == 20:
                print("You hit for", 40, "Damage!")
                print()
                enemyDict["Goblin"]["HP"] -= partyDict["Astarion"]["Damage"] * 2
                print("Goblin's HP:", enemyDict["Goblin"]["HP"])
                if enemyDict["Goblin"]["HP"] <= 0:
                    print("Goblin felled! You win!")
                    party_turn = False
                    break
                else:
                    print("Goblin attacks now.")
                    d20 = random.randint(1, 20)
                    enemyDict["Goblin"]["AtkMod"] += d20
                    if enemyDict["Goblin"]["AtkMod"] == 1:
                        print("Goblin missed!")
                        print()
                    elif enemyDict["Goblin"]["AtkMod"] >= partyDict["Astarion"]["AC"]:
                        enemyDict["Goblin"]["AtkMod"] -= d20
                        while enemyDict["Goblin"]["HP"] > 0 and partyDict["Astarion"]["HP"] > 0:
                            if d20 == 20:
                                print("Goblin hit for", 40, "Damage!")
                                print()
                                partyDict["Astarion"]["HP"] -= enemyDict["Goblin"]["Damage"] * 2
                                print("Astarion's HP:", partyDict["Astarion"]["HP"])
                                if partyDict["Astarion"]["HP"] <= 0:
                                    print("You have fallen.")
                                    party_turn = False
                                    break
            else:
                print()
                time.sleep(1)
                print("Attack landed!", partyDict["Astarion"]["Damage"], "Damage dealt!")
                print()
                time.sleep(1)
                enemyDict["Goblin"]["HP"] -= partyDict["Astarion"]["Damage"]
                print("Goblin's HP:", enemyDict["Goblin"]["HP"])
                if enemyDict["Goblin"]["HP"] <= 0:
                    print("Goblin felled! You win!")
                    party_turn = False
                    break
                else:
                    print("Goblin attacks now.")
                    d20 = random.randint(1, 20)
                    enemyDict["Goblin"]["AtkMod"] += d20
                    if enemyDict["Goblin"]["AtkMod"] == 1:
                        print("Goblin missed!")
                        print()
                    elif enemyDict["Goblin"]["AtkMod"] >= partyDict["Astarion"]["AC"]:
                        enemyDict["Goblin"]["AtkMod"] -= d20
                        if d20 == 20:
                            print("Goblin hit for", 40, "Damage!")
                            print()
                            partyDict["Astarion"]["HP"] -= enemyDict["Goblin"]["Damage"] * 2
                            print("Astarion's HP:", partyDict["Astarion"]["HP"])
                            if partyDict["Astarion"]["HP"] <= 0:
                                print("You have fallen.")
                                party_turn = False
                                break
                        else:
                            print()
                            time.sleep(1)
                            print("Attack landed!", enemyDict["Goblin"]["Damage"], "Damage dealt!")
                            print()
                            time.sleep(1)
                            enemyDict["Goblin"]["HP"] -= enemyDict["Goblin"]["Damage"]
                            print("Astarion's HP:", partyDict["Astarion"]["HP"])
                            if partyDict["Astarion"]["HP"] <= 0:
                                print("You have fallen.")
                                party_turn = False
else:
    while enemy_turn:
        print("Goblin attacks!")
        time.sleep(1)
        d20 = random.randint(1, 20)
        enemyDict["Goblin"]["AtkMod"] += d20
        if enemyDict["Goblin"]["AtkMod"] == 1:
            print("Goblin missed!")
            print()
        elif enemyDict["Goblin"]["AtkMod"] >= partyDict["Astarion"]["AC"]:
            enemyDict["Goblin"]["AtkMod"] -= d20
            while enemyDict["Goblin"]["HP"] > 0 and partyDict["Astarion"]["HP"] > 0:
                if d20 == 20:
                    print("Goblin hit for", 40, "Damage!")
                    print()
                    partyDict["Astarion"]["HP"] -= enemyDict["Goblin"]["Damage"] * 2
                    print("Astarion's HP:", partyDict["Astarion"]["HP"])
                    if partyDict["Astarion"]["HP"] <= 0:
                        print("You have fallen.")
                        enemy_turn = False
                        break
                    else:
                        print("Astarion is attacking!")
                        time.sleep(1)
                        d20 = random.randint(1, 20)
                        partyDict["Astarion"]["AtkMod"] += d20
                        if partyDict["Astarion"]["AtkMod"] == 1:
                            print("You missed!")
                            print()
                        elif partyDict["Astarion"]["AtkMod"] >= enemyDict["Goblin"]["AC"]:
                            partyDict["Astarion"]["AtkMod"] -= d20
                            while enemyDict["Goblin"]["HP"] > 0 and partyDict["Astarion"]["HP"] > 0:
                                if d20 == 20:
                                    print("You hit for", 40, "Damage!")
                                    print()
                                    enemyDict["Goblin"]["HP"] -= partyDict["Astarion"]["Damage"] * 2
                                    print("Goblin's HP:", enemyDict["Goblin"]["HP"])
                                    if enemyDict["Goblin"]["HP"] <= 0:
                                        print("Goblin felled! You win!")
                                        enemy_turn = False
                                        break
                else:
                    print()
                    time.sleep(1)
                    print("Attack landed!", enemyDict["Goblin"]["Damage"], "Damage dealt!")
                    print()
                    time.sleep(1)
                    partyDict["Astarion"]["HP"] -= enemyDict["Goblin"]["Damage"]
                    print("Astarion's HP:", partyDict["Astarion"]["HP"])
                    if partyDict["Astarion"]["HP"] <= 0:
                        print("You have fallen.")
                        enemy_turn = False
                    else:
                        print("Astarion is attacking!")
                        time.sleep(1)
                        d20 = random.randint(1, 20)
                        partyDict["Astarion"]["AtkMod"] += d20
                        if partyDict["Astarion"]["AtkMod"] == 1:
                            print("You missed!")
                            print()
                        elif partyDict["Astarion"]["AtkMod"] >= enemyDict["Goblin"]["AC"]:
                            partyDict["Astarion"]["AtkMod"] -= d20
                            while enemyDict["Goblin"]["HP"] > 0 and partyDict["Astarion"]["HP"] > 0:
                                if d20 == 20:
                                    print("You hit for", 40, "Damage!")
                                    print()
                                    enemyDict["Goblin"]["HP"] -= partyDict["Astarion"]["Damage"] * 2
                                    print("Goblin's HP:", enemyDict["Goblin"]["HP"])
                                    if enemyDict["Goblin"]["HP"] <= 0:
                                        print("Goblin felled! You win!")
                                        enemy_turn = False
                                        break
                                else:
                                    print()
                                    time.sleep(1)
                                    print("Attack landed!", partyDict["Astarion"]["Damage"], "Damage dealt!")
                                    print()
                                    time.sleep(1)
                                    enemyDict["Goblin"]["HP"] -= partyDict["Astarion"]["Damage"]
                                    print("Goblin's HP:", enemyDict["Goblin"]["HP"])
                                    if enemyDict["Goblin"]["HP"] <= 0:
                                        print("Goblin felled! You win!")
                                        enemy_turn = False
                                        break