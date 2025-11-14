#libraries

import random



# uno program -> single player


 



# Deck layout lists
def CardLayout():
    Green = [
        ("🟩",0),("🟩",1),("🟩",1),("🟩",2),("🟩",2),
        ("🟩",3),("🟩",3),("🟩",4),("🟩",4),("🟩",5),
        ("🟩",5),("🟩",6),("🟩",6),("🟩",7),("🟩",7),
        ("🟩",8),("🟩",8),("🟩",9),("🟩",9)
    ]

    Yellow = [
        ("🟨",0),("🟨",1),("🟨",1),("🟨",2),("🟨",2),
        ("🟨",3),("🟨",3),("🟨",4),("🟨",4),("🟨",5),
        ("🟨",5),("🟨",6),("🟨",6),("🟨",7),("🟨",7),
        ("🟨",8),("🟨",8),("🟨",9),("🟨",9)
    ]

    Blue = [
        ("🟦",0),("🟦",1),("🟦",1),("🟦",2),("🟦",2),
        ("🟦",3),("🟦",3),("🟦",4),("🟦",4),("🟦",5),
        ("🟦",5),("🟦",6),("🟦",6),("🟦",7),("🟦",7),
        ("🟦",8),("🟦",8),("🟦",9),("🟦",9)
    ]

    Red = [
        ("🟥",0),("🟥",1),("🟥",1),("🟥",2),("🟥",2),
        ("🟥",3),("🟥",3),("🟥",4),("🟥",4),("🟥",5),
        ("🟥",5),("🟥",6),("🟥",6),("🟥",7),("🟥",7),
        ("🟥",8),("🟥",8),("🟥",9),("🟥",9)
    ]

    # Combine all colored decks into one UNO deck
    UNOCards = Green + Yellow + Blue + Red
    return UNOCards

deckcards = CardLayout()




def loopgame():
    print("\nOriginal deck: ") 
    print(deckcards)
    print("")
    random.shuffle(deckcards) 
    print("\nAfter the first shuffle : ") 
    print(deckcards) 
    print("")


    playera =[]
    playerb = []

    for i in range(7):
       playera.append(deckcards.pop())
       playerb.append(deckcards.pop())

    print("----------")

    print("")

    print("Player A Cards: ",playera)
    print("")
    print("")
    print("")
    print("Player B Cards (AI): ", playerb)
    print("")
    print("")
    print("")

    print("Cards left: ",len(deckcards))


    number = 0
    while number >= 0:
       number = int(input("Enter a number (negative to quit): "))
       
       if  0 <= number  < len(playera):
         print("Player A selects: ",playera[number])
         print("Player B selects: ",playerb[number])
       else: 
          print("Not valid entry. ")

       if number >= 0:
        print("You entered:", number)
    
       
   

           


#def gamerules():
   
   #if 



def MainMenu():
    print (" Welcome to UNO! Classic. ")
    print(" ")
    gamerulesenter = print("1. Enter game rules")
    print("")
    playenter =print ("2. Play")
    print("")
    creditsenter =print("3. Credits")

    userinput = int(input("Enter a number: "))

    # if statements

    if userinput == 1:
        print("Rules of the game.")
    elif userinput ==2:
        print(loopgame())
        
        
   # initialize functions 

MainMenu()
CardLayout()
loopgame()