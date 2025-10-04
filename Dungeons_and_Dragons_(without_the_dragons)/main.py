#Importing Modules

import csv
import random
import time

global highscore

#Importing Information from CSV and txt File

highscorefile = open("Highscore.txt", "w")
highscorewriter = highscorefile.write("0")
highscorefile.close()
highscore = 0

monsterstats = open("Monsterstats.csv", "r")
monsterreader = csv.reader(monsterstats)
monsterfile = list(monsterreader)

Itemfile = open("Items.csv", "r")
Itemreader = csv.reader(Itemfile)
Itemslist = list(Itemreader)

#print(Itemslist[0][0])
#print(monsterfile[0])

doors = ["door1", "door2", "door3", "door4"]
monster_number = [0, 1, 2, 3]
'''
Door 1 has 1 monster and no chest
Door 2 has no monsters and a chest
Door 3 has two monsters and a chest
Door 4 has 1 monster and a chest
'''

#User choosing doors which are randomly generated


def Journey():

  def door():
    global dorr
    dorr = "0"
    random.shuffle(doors)
    time.sleep(2)
    while dorr == "0":
      doorchosen = input("\nChoose a door: 1 or 2 or 3 or 4\n")
      if doorchosen == "1":
        dorr = doors[0]
    #    print(dorr)
      elif doorchosen == "2":
        dorr = doors[1]
    #    print(dorr)
      elif doorchosen == "3":
        dorr = doors[2]
    #    print(dorr)
      elif doorchosen == "4":
        dorr = doors[3]
    #    print(dorr)
      else:
        print("\nThat is not a door")
    # Had to be moved since it only ran once
    #print("gdfsgfr")
    if dorr == "door1":
      door1()
    elif dorr == "door2":
      door2()
    elif dorr == "door3":
      door3()
    elif dorr == "door4":
      door4()

  def choice():
    global score
    score = score + 1
    choicee = input("Would you like to view your inventory?\n [Yes] [No]\n")
    if choicee == "Yes":
      Inventory = open("Inventory.csv", "r")
      Inventoryreader = csv.reader(Inventory)
      Inventoryrows = list(Inventoryreader)
      for item in Inventoryrows:
        print(item[0])
      choicee2 = input("Would you like to use/equip an item?\n [Yes] [No]\n")
      if choicee2 == "Yes":
        global playerhealth
        Inventory = open("Inventory.csv", "r")
        Inventoryreader = csv.reader(Inventory)
        Inventoryrows = list(Inventoryreader)
        itemz = []
        for item in Inventoryrows:
          itemz.append(item[0])
        print(itemz)
        item_use = input("Which item would you like to use?\n")
        if item_use in itemz:
          noitems = 0
          for item in Inventoryrows:
            #print(item[0])
            if item_use == item[0] and (item_use == "Bomb"
                                        or item_use == "Holy_handgrenade"):
              print("This is not the right time to use that")
            elif item_use == item[0] and (
                item_use == "Potion" or item_use == "Apple"
                or item_use == "Energy_drink" or item_use == "Boots"
                or item_use == "Chestplate" or item_use == "Helmet"
                or item_use == "Leggings"):
              playerhealth = playerhealth + int(item[1])
              print("Your health has increased to ", playerhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            elif item_use == item[0] and (item_use == "Shortsword" or item_use
                                          == "Axe" or item_use == "Longsword"
                                          or item_use == "Spear"
                                          or item_use == "Whip"):
              global damage
              damage = item[1]
              print("You will now do", damage, "damage")
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            noitems = noitems + 1
        else:
          print("That is not a valid item")
      Inventory.close()
      door()
    elif choicee == "No":
      door()
    else:
      print("That is not a valid choice")
      choice()
#Code for door 1 if user chooses it

  def chest():
    global chestitems
    choicemade = False
    print("You found a ", chestitems[0][0], " inside the chest")
    choiceee = input("Would you like to pick the " + chestitems[0][0] +
                     "?\n [Yes] [No]\n")
    if choiceee == "Yes":
      Inventoryr = open("Inventory.csv", "r")
      sum(1 for _ in Inventoryr)
      Inventoryr.close()
      Inventory = open("Inventory.csv", "a")
      Inventorywriter = csv.writer(Inventory)
      Inventorywriter.writerow(chestitems[0])
      Inventory.close()
      Inventoryr = open("Inventory.csv", "r")
      Inventoryreader = csv.reader(Inventoryr)
      list(Inventoryreader)
      #print(Inventoryrows[0][0])
      Inventoryr.close()
      choicemade = True
    elif choiceee == "No":
      choicemade = True
    else:
      print("That is not a valid choice")
      chest()
    if choicemade is True:
      choice()

  def door1():
    global fightdone
    fightdone = False
    #print(1)
    global monsterhealth
    global monster_damage
    random.shuffle(monster_number)
    monster = monsterfile[int(monster_number[0])]
    monsterhealth = monster[1]
    monster_damage = monster[2]
    print(monster)

    #    print(monsterhealth)
    #    print(monster_damage)
    #    print(dorr)

    def fightback():
      global playerhealth
      global monsterhealth
      global damage
      global Inventoryitems
      global fightdone
      action = input("Choose your action:\nFight : Item : DIE\n")
      if action == 'Fight':
        monsterhealth = int(monsterhealth) - int(damage)
        print("You did ", damage, "damage\nThe monster now has ",
              monsterhealth, "health")
      elif action == 'Item':
        #print("rfgdsfgdfgg")
        Inventory = open("Inventory.csv", "r")
        Inventoryreader = csv.reader(Inventory)
        Inventoryrows = list(Inventoryreader)
        itemz = []
        for item in Inventoryrows:
          itemz.append(item[0])
        print(itemz)
        item_use = input("Which item would you like to use?\n")
        if item_use in itemz and (item_use != "Helmet"
                                  or item_use != "Leggings"
                                  or item_use != "Chestplate"
                                  or item_use != "Boots"):
          noitems = 0
          for item in Inventoryrows:
            #print(item[0])
            if item_use == item[0] and (item_use == "Bomb"
                                        or item_use == "Holy_handgrenade"):
              monsterhealth = int(monsterhealth) - int(item[1])
              print("You did ", int(item[1]), " damage")
              print("The monster's health is now ", monsterhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            elif item_use == item[0] and (item_use == "Potion"
                                          or item_use == "Apple"
                                          or item_use == "Energy_drink"):
              playerhealth = playerhealth + int(item[1])
              print("Your health has increased to ", playerhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            noitems = noitems + 1
        else:
          print("That is not a valid item")
          fightback()
      elif action == 'DIE':
        playerhealth = 0
        monsterhealth = 0
      else:
        print("That is not a valid action")
        fightback()

    def fight():

      global fightdone
      while fightdone is False:
        global monsterhealth
        global playerhealth

        if int(monsterhealth) <= 0 and playerhealth > 0:
          fightdone = True
          print("You have defeated the monster " + monster[0])
          choice()
        elif playerhealth > 0:
          playerhealth = int(playerhealth) - int(monster_damage)
          print("The ", monster[0], "did ", monster_damage, "damage")
          print("Your health is now ", playerhealth)

        if playerhealth <= 0:
          fightdone = True
          print("YOU DIED\n")
          if score > highscore:
            print("Congratulations! You bet your previous high score!")
            highscorefile = open("Highscore.txt", "w")
            highscorefile.write(str(score))
            highscorefile.close()
          else:
            print(
                "You did not beat your highscore this time, better luck next time"
            )
          MainMenu()

        else:
          fightback()

    fight()

#Code for door 2 if user chooses it

  def door2():
    #print(2)
    #print(dorr)
    global chestitems
    chestitems = Itemslist[0:15]
    random.shuffle(chestitems)

    chest()
#Code for door 3 if user chooses it

  def door3():
    global fightdone
    fightdone = False
    global monsterhealth
    global monster_damage
    random.shuffle(monster_number)
    monster = monsterfile[int(monster_number[0])]
    monsterhealth = monster[1]
    monster_damage = monster[2]
    print("You have encountered two monsters, the first one is a ", monster)
    random.shuffle(monster_number)
    print("and the second one is a ", monsterfile[int(monster_number[0])])

    #    print(monsterhealth)
    #    print(monster_damage)
    #    print(dorr)

    def fightback():
      global playerhealth
      global monsterhealth
      global damage
      global Inventoryitems
      global fightdone
      action = input("Choose your action:\nFight : Item : DIE\n")
      if action == 'Fight':
        monsterhealth = int(monsterhealth) - int(damage)
        print("You did ", damage, "damage\nThe monster now has ",
              monsterhealth, "health")
      elif action == 'Item':
        #print("rfgdsfgdfgg")
        Inventory = open("Inventory.csv", "r")
        Inventoryreader = csv.reader(Inventory)
        Inventoryrows = list(Inventoryreader)
        itemz = []
        for item in Inventoryrows:
          itemz.append(item[0])
        print(itemz)
        item_use = input("Which item would you like to use?\n")
        if item_use in itemz and (item_use != "Helmet"
                                  or item_use != "Leggings"
                                  or item_use != "Chestplate"
                                  or item_use != "Boots"):
          noitems = 0
          for item in Inventoryrows:
            #print(item[0])
            if item_use == item[0] and (item_use == "Bomb"
                                        or item_use == "Holy_handgrenade"):
              monsterhealth = int(monsterhealth) - int(item[1])
              print("You did ", int(item[1]), " damage")
              print("The monster's health is now ", monsterhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            elif item_use == item[0] and (item_use == "Potion"
                                          or item_use == "Apple"
                                          or item_use == "Energy_drink"):
              playerhealth = playerhealth + int(item[1])
              print("Your health has increased to ", playerhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            noitems = noitems + 1
        else:
          print("That is not a valid item")
          fightback()
      elif action == 'DIE':
        playerhealth = 0
        monsterhealth = 0
      else:
        print("That is not a valid action")
        fightback()

    def fight():

      global fightdone
      while fightdone is False:
        global monsterhealth
        global playerhealth

        if int(monsterhealth) <= 0 and playerhealth > 0:
          fightdone = True
          print("You have defeated the monster " + monster[0])
          break
        elif playerhealth > 0:
          playerhealth = int(playerhealth) - int(monster_damage)
          print("The ", monster[0], "did ", monster_damage, "damage")
          print("Your health is now ", playerhealth)

        if playerhealth <= 0:
          fightdone = True
          print("YOU DIED\n")
          if score > highscore:
            print("Congratulations! You bet your previous high score!")
            highscorefile = open("Highscore.txt", "w")
            highscorefile.write(str(score))
            highscorefile.close()
          else:
            print(
                "You did not beat your highscore this time, better luck next time"
            )
          MainMenu()

        else:
          fightback()

    fight()

    monster = monsterfile[int(monster_number[0])]
    monsterhealth = monster[1]
    monster_damage = monster[2]
    fightdone = False

    fight()

    global chestitems
    chestitems = Itemslist[0:15]
    random.shuffle(chestitems)

    chest()
#Code for door 4 if user chooses it

  def door4():
    global fightdone
    fightdone = False
    #print(1)
    global monsterhealth
    global monster_damage
    random.shuffle(monster_number)
    monster = monsterfile[int(monster_number[0])]
    monsterhealth = monster[1]
    monster_damage = monster[2]
    print(monster)

    #    print(monsterhealth)
    #    print(monster_damage)
    #    print(dorr)

    def fightback():
      global playerhealth
      global monsterhealth
      global damage
      global Inventoryitems
      global fightdone
      action = input("Choose your action:\nFight : Item : DIE\n")
      if action == 'Fight':
        monsterhealth = int(monsterhealth) - int(damage)
        print("You did ", damage, "damage\nThe monster now has ",
              monsterhealth, "health")
      elif action == 'Item':
        #print("rfgdsfgdfgg")
        Inventory = open("Inventory.csv", "r")
        Inventoryreader = csv.reader(Inventory)
        Inventoryrows = list(Inventoryreader)
        itemz = []
        for item in Inventoryrows:
          itemz.append(item[0])
        print(itemz)
        item_use = input("Which item would you like to use?\n")
        if item_use in itemz and (item_use != "Helmet"
                                  or item_use != "Leggings"
                                  or item_use != "Chestplate"
                                  or item_use != "Boots"):
          noitems = 0
          for item in Inventoryrows:
            #print(item[0])
            if item_use == item[0] and (item_use == "Bomb"
                                        or item_use == "Holy_handgrenade"):
              monsterhealth = int(monsterhealth) - int(item[1])
              print("You did ", int(item[1]), " damage")
              print("The monster's health is now ", monsterhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            elif item_use == item[0] and (item_use == "Potion"
                                          or item_use == "Apple"
                                          or item_use == "Energy_drink"):
              playerhealth = playerhealth + int(item[1])
              print("Your health has increased to ", playerhealth)
              with open("Inventory.csv", "r") as Inventoryrowz:
                newreader = csv.reader(Inventoryrowz)
                lines = list(newreader)
                del lines[noitems]
              with open("Inventory.csv", "w") as Inventoryrows2:
                Inventoryrowwriter = csv.writer(Inventoryrows2)
                Inventoryrowwriter.writerows(lines)
            noitems = noitems + 1
        else:
          print("That is not a valid item")
          fightback()
      elif action == 'DIE':
        playerhealth = 0
        monsterhealth = 0
      else:
        print("That is not a valid action")
        fightback()

    def fight():

      global fightdone
      while fightdone is False:
        global monsterhealth
        global playerhealth

        if int(monsterhealth) <= 0 and playerhealth > 0:
          fightdone = True
          print("You have defeated the monster " + monster[0])
          break
        elif playerhealth > 0:
          playerhealth = int(playerhealth) - int(monster_damage)
          print("The ", monster[0], "did ", monster_damage, "damage")
          print("Your health is now ", playerhealth)

        if playerhealth <= 0:
          fightdone = True
          print("YOU DIED\n")
          if score > highscore:
            print("Congratulations! You bet your previous high score!")
            highscorefile = open("Highscore.txt", "w")
            highscorefile.write(str(score))
            highscorefile.close()
          else:
            print(
                "You did not beat your highscore this time, better luck next time"
            )
          MainMenu()

        else:
          fightback()

    fight()

    global chestitems
    chestitems = Itemslist[0:15]
    random.shuffle(chestitems)

    chest()

  door()


#Title screen


def MainMenu():
  global score
  deletion = open("Inventory.csv", "w")
  writedeletion = csv.writer(deletion)
  writedeletion.writerow(["" for x in range(200)])

  global highscore
  highscorefile = open("Highscore.txt", "r")
  highscorereader = highscorefile.read()
  highscore = int(highscorereader)
  print("\nThe current highscore is:", highscorereader, "Rooms\n\n")
  highscore = int(highscorereader)
  #print(highscore)

  score = 0

  global Inventory
  Inventory = {}
  global damage
  damage = 10
  global playerhealth
  playerhealth = 0
  global diffmulti

  print("Welcome to Dungeons & Dragons")

  def strike(text):
    result = ''
    for c in text:
      result = result + c + '\u0336'
    return result

  result = strike("  without the dragons")

  print(result)

  time.sleep(3)

  #Difficulty Choosing

  list = ["easy", "medium", "hardcore", "insanity"]

  # using list comprehension
  # to assign variables from list element
  var1, var2, var3, var4 = [list[x] for x in (0, 1, 2, 3)]

  difficultychosen = False

  while difficultychosen is False:
    difficulty = input("\nChoose a difficulty. The options are: " + str(list) +
                       "\n")
    #Variables based on Difficulty

    if difficulty == var1:
      print("The difficulty is: " + difficulty + ". Enjoy the game!")
      difficultychosen = True
      playerhealth = 300
      print("The player health is set to " + str(playerhealth))
    elif difficulty == var2:
      print("The difficulty is: " + difficulty + ". Enjoy the game!")
      difficultychosen = True
      playerhealth = 200
      print("The player health is set to " + str(playerhealth))
    elif difficulty == var3:
      print("The difficulty is: " + difficulty + ". Enjoy the game!")
      difficultychosen = True
      playerhealth = 150
      print("The player health is set to " + str(playerhealth))
    elif difficulty == var4:
      print("The difficulty is: " + difficulty + ". Enjoy the game!")
      difficultychosen = True
      playerhealth = 100
      print("The player health is set to " + str(playerhealth))
    else:
      print("That is not a difficulty. Select a difficulty")
  Journey()


MainMenu()
