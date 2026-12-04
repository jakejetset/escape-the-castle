import random

# Welcome the player
playerName = input("Enter your name: ")
print("\nHello, " + playerName + "!")

# Get information from the player
playerAge = input("\nHow old are you? ")  
print("\nYou are " + playerAge + " years old.")

# Set starting values
health = 100
gold = 100
has_key = False
inventory = []

# Display the character profile
def introduction():
    print("\nCharacter Profile:")
    print("Name: " + playerName)
    print("Age: " + playerAge)
    print("Health: " + str(health))
    print("Gold: " + str(gold))
    print("Has Key: " + str(has_key))

# Begin the story
    print("\nYour adventure is about to begin!")

# Scene 1: The Dungeon

def dungeon():
    print("\nYou wake up in a dark dungeon.")
    print("\nYou can see a door, a window, and an old bed.")
    has_key = False

    while has_key == False:
        choice = input("\nInvestigate the door, window, or bed: ").lower()

        if choice == "door":
            print("You walk towards the door.")
            print("\nYou try the handle, but it is locked.")

        elif choice == "window":
            print("\nYou look through the window.")
            print("\nIt is too small to escape through.")

        elif choice == "bed":
            print("\nYou look underneath the bed.")
            print("\nYou find a small iron key")
            inventory.append("Iron Key")
            has_key = True
            print("\nYou pick up the key and put it in your inventory.")

        else:
            print("You decide not to investigate anything")


# Scene 2: The Corridor

def corridor():
    global gold, health

    print("\nYou enter a long, dark corridor.")
    print("\nYou notice an old wooden cabinet.")

    choice = input("Do you open the cabinet? yes/no: ").lower()

    if choice == "yes":
        print("\nYou open the cabinet.")
        print("\nInside you find a Rusty Dagger!")
        inventory.append("Rusty Dagger")
        print("\nYou pick up the dagger")

    else:
        print("\nYou leave the cabinet alone")

    print(f"\nYour inventory: {inventory}")

    if "Rusty Dagger" in inventory:
        print("\nYou have a weapon to defend yourself with.")
    else:
        print("You don't have a weapon yet!")

    creature_list = [
        "Goblin",
        "Ghost",
        "Spider",
        "Dragon",
        "Elf",
        "Snake"
    ]
    creature = random.choice(creature_list)

    print(f"\nYou meet a {creature} in the corridor!")
    action = input("Do you want to fight or run? (fight/run): ").lower()
    if action == "fight":
        if "Rusty Dagger" in inventory:
            print(f"You fight the {creature} with your Rusty Dagger and win!")
            gold += 50
            print("\nYou found 50 gold on the creature!")
        else:
            print(f"\nYou try to fight the {creature} but you have no weapon!")
            health -= 20
            print("\nYou got hurt and lost 20 health points.")
    else:
        print(f"\nYou run away from the {creature} and escape safely.")

def library():
    print("\nYou enter a library filled with old books, scrolls, and dusty shelves.")
    print("\nYou have found a clue to the password! This will help you escape the castle.")
    print("\nYour clue is: The password is the name of a flying creature.")
    guess = input("\nWhat is your guess for the password? ")
    if guess.lower() == "dragon":
        print("\nCorrect! You have guessed the password and can now move on!")
    elif guess.lower() != "dragon":
        print("\nClose! But not quite. Try again.")
        library()
    else: 
        print("\nYou have guessed the password and can now move on!")

def castle_gate():
    print("\nYou arrive at the castle gate.")
    print("\nYou see a guard standing in front of the gate.")
    if "Iron Key" in inventory:
        print("\nYou use the Iron Key to unlock the gate and escape the castle!")
        print("\nCongratulations! You have successfully escaped the castle!")
    else:
        print("\nThe guard stops you and says you need a key to escape.")
        print("\nYou must go back and find the key to escape.")

def play_game():
    introduction()
    dungeon()
    corridor()
    library()
    castle_gate()

play_game()