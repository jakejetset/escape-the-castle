# Welcome the player
playerName = input("Enter your name: ")
print("Hello, " + playerName + "!")

# Get information from the player
playerAge = input("How old are you? ")  
print("You are " + playerAge + " years old.")

# Set starting values
health = 100
gold = 100
has_key = False
inventory = []

# Display the character profile
print("\nCharacter Profile:")
print("Name: " + playerName)
print("Age: " + playerAge)
print("Health: " + str(health))
print("Gold: " + str(gold))
print("Has Key: " + str(has_key))

# Begin the story
print("Your adventure is about to begin!")

# Scene 1: The Dungeon

def dungeon():
    print("You wake up in a dark dungeon.")
    print("You can see a door, a window, and an old bed.")
    has_key = False

    while has_key == False:
        choice = input("Investigate the door, window, or bed: ").lower()

        if choice == "door":
            print("You walk towards the door.")
            print("You try the handle, but it is locked.")

        elif choice == "window":
            print("You look through the window.")
            print("It is too small to escape through.")

        elif choice == "bed":
            print("You look underneath the bed.")
            print("You find a small iron key")
            inventory.append("Iron Key")
            has_key = True
            print("You pick up the key and put it in your inventory.")

        else:
            print("You decide not to investigate anything")

dungeon()


# Scene 2: The Corridor

print("You enter a long, dark corridor.")
print("You notice an old wooden cabinet.")

choice = input("Do you open the cabinet? yes/no: ").lower()

if choice == "yes":
    print("You open the cabine.")
    print("Inside you find a Rusty Dagger!")
    inventory.append("Rusty Dagger")
    print("You pick up the dagger")

else:
    print("You leave the cabinet alone")

print(f"\nYour inventory: {inventory}")

if "Rusty Dagger" in inventory:
    print("You have a weapon to defend yourself with.")
else:
    print("You don't have a weapon yet!")
