import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

if load_dotenv is not None:
    load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key is not None else None

st.set_page_config(page_title="Escape The Castle", page_icon= "", layout="centered")
st.title("Escape The Castle")

# Initialise Values Once
if "game_started" not in st.session_state:
    st.session_state.game_started = False

# Function - Starting Game
def start_game(name):
    st.session_state.game_started = True
    st.session_state.player_name = name
    st.session_state.health = 5
    st.session_state.max_health = 5
    st.session_state.inventory = []
    st.session_state.rooms = [
        "cell",
        "corridor",
        "crypt",
        "library",
        "guard_room",
        "dungeon",
        "castle_gate"
    ]
    st.session_state.room_number = 0
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.session_state.action_complete = False

# Function - Restarting Game
def restart_game():
    st.session_state.clear()
    st.rerun()

# Function - Getting The Current Room
def get_current_room():
    return st.session_state.rooms[st.session_state.room_number]

# Generate Story
def generate_story(room, action, outcome, fallback):
    """Ask Gemini to narrate an event, as in the final app."""
    if client is None:
        return fallback

    inventory_text = ", ".join(st.session_state.inventory)

    prompt =f"""
You are a storyteller for a dark fantasy adventure game called Escape The Castle.

Player: {st.session_state.player_name}
Room: {room}
Health: {st.session_state.health} / {st.session_state.max_health}
Inventory: {inventory_text}

Action: {action}
Outcome: {outcome}

Describe what happens in 30-50 words.

Use second person.
Use atmospheric dark fantasy language.
Do not change the outcome.
Do not change health or inventory.
Do not introduce new choices.

"""
    try:
        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            generation_config={"thinking_level": "minimal"}
        )
        if interaction.output_text:
            return interaction.output_text
        return fallback
    except Exception as error:
        st.error(f"Gemini error: {error}")
        return fallback

# Reusable Display Functions
def show_room(title, description):
    st.header(title)
    st.write(description)

def show_player_profile():
    st.subheader(f" {st.session_state.player_name}")
    leftCol, rightCol = st.columns(2)
    with leftCol:
        st.write(f"Health: {st.session_state.health} / {st.session_state.max_health}")
    with rightCol:
        st.write(f"Inventory: {', '.join(st.session_state.inventory)}")
    st.caption(
        f"Room {st.session_state.room_number + 1}"
        f" of {len(st.session_state.rooms)}"
    )
    st.divider()

# Function - Set Result
def set_result(result_type, message, value=""):
    st.session_state.result_type = result_type
    st.session_state.result_message = message
    st.session_state.result_value = value
    st.session_state.action_complete = True
    st.rerun()

def show_result():
    kind = st.session_state.result_type
    message = st.session_state.result_message
    if kind == "item":
        st.success(f"NEW ITEM: {st.session_state.result_value}")
        st.write(message)
    elif kind == "success":
        st.success(message)
    else:
        st.info(message)

def show_continue_button(text = "Continue"):
    if st.button(text):
        continue_game()

def add_item(item):
    if item not in st.session_state.inventory:
        st.session_state.inventory.append(item)

# Function - Continue Game
def continue_game():
    st.session_state.room_number +=1
    st.session_state.action_complete = False
    st.session_state.result_type = ""
    st.session_state.result_message = ""
    st.session_state.result_value = ""
    st.rerun()

if not st.session_state.game_started:
    st.write("You wake beneath an ancient castle. Your goal is to escape. ")
# Start screen: use a text input and a button
    st.subheader("Create Your Character:")
    entered_name = st.text_input("What is your name? ")
    if st.button("Start Adventure!"):
        if entered_name.strip():
            st.session_state.name = entered_name.strip()
            start_game(entered_name.strip())
            st.rerun()
        else:
            st.warning("Please enter your name first")

else:
    show_player_profile()
    room = get_current_room()

# Cell scene: convert the terminal choices into buttons.
    if room == "cell":
        show_room("The Cell", "\nYou wake up in a dark and dingy cell.\nYou realise that you need to try to escape.")
        if not st.session_state.action_complete:
            left, middle, right = st.columns(3)
            with left:
                if st.button("🖼 Investigate the window."):
                    outcome = "The window is too small to escape through."
                    story = generate_story("The Cell", "look at the window and see if it is big enough to escape", outcome, "You must try something else.")
                    set_result("success", story)
                    st.rerun()
            with middle:
                if st.button("🛌 Investigate the bed."):
                    outcome = "You have found an Iron Key."
                    story = generate_story("The Cell", "look under the bed", outcome, "You have found an Iron Key.")
                    add_item("Iron Key")
                    set_result("item", "You found an Iron Key!", "Iron Key")
                    st.rerun()
            with right:
                if st.button("🔐 Investigate the door."):
                    outcome = "The door is locked. You need a key."
                    story = generate_story("The Cell", "check the door but it is locked", outcome, "You must find a key.")
                    set_result("success", story)
                    st.rerun()
        
        else:
            show_result()
            show_continue_button()

# Corridor scene - use the SAME inventory as in the Cell.
    elif room == "corridor":
        show_room("The Corridor", "You enter a long, narrow corridor. \n You notice an old wooden cabinet.")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("Open the cabinet"):
                    add_item("Rusty Dagger")
                    set_result("item", "You found a Rusty Dagger!", "Rusty Dagger")
            with right:
                if st.button("Leave the Cabinet"):
                    set_result("story", "You decide to leave the cabinet alone!")
        else:
            show_result()
            show_continue_button()

# Library scene
    elif room == "library":
        show_room("📚 The Library", "You step into a dusty, old library with cobwebs hanging everywhere. \n You see a book that doesn't look like any of the others.")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("📖 Take down the book"):
                    add_item("Dusty Book")
                    set_result("item", "You find a big, dusty book!", "Dusty Book")
            with right:
                if st.button("Ignore the book"):
                    set_result("story", "You decide to ignore the book and move on!")
        else:
            show_result()
            show_continue_button()

# Crypt scene
    elif room == "crypt":
        show_room("🦴 The Crypt", "You discover the creepy crypt. \n You see skulls and bones everywhere. \n One skull is particularly heavy.")
        if not st.session_state.action_complete:
            left, right = st.columns(2)
            with left:
                if st.button("💀 Lift the heavy skull"):
                    add_item("Magic Potion")
                    set_result("item", "Inside the skull you find a potion bottle.", "Magic Potion")
            with right:
                if st.button("🏃‍♂️ Run out of the crypt!"):
                        set_result("story", "You feel scared and run as fast as possible - ignoring the skull!")
        else:
            show_result()
            show_continue_button()

# Guard Room scene
    elif room == "guard_room":
            show_room("👮 The Guard Room", "A ghostly knight blocks the doorway. \n No prisoner leaves this castle.")
            if not st.session_state.action_complete:
                left, right = st.columns(2)
                with left:
                    if st.button("💀 Fight the knight!"):
                        outcome = "The player defeats the knight and can continue."
                        story = generate_story("The Guard Room", "fight the ghostly knight", outcome, "You dodge the knight's sword. The armour crashes to the floor")
                        set_result("success", story)
                        st.rerun()
                        # add_item("Magic Potion")
                        # set_result("item", "Inside the skull you find a potion bottle.")
                with right:
                    if st.button("🏃‍♂️ Run past!"):
                        outcome = "The player escapes past the knight without injury."
                        story = generate_story("The Guard Room", "run past the ghostly knight", outcome, "You sprint past the knight and escape through the doorway!")
                        set_result("success", story)
                        st.rerun()
            else:
                show_result()
                show_continue_button()

# ============================================================
#  DUNGEON
# ============================================================
    #⛓️ The Dungeon A bottle of red liquid lies among abandoned belongings.
 
    elif room == "dungeon":
            show_room("The Dungeon", "\nYou arrive at the dark and smelly dungeon.\nThere are chains and torture implements everywhere.")
            if not st.session_state.action_complete:
                left, right = st.columns(2)
                with left:
                    if st.button("🔍 Investigate the implements."):
                        outcome = "The player cuts themselves on the rusty implements."
                        story = generate_story("The Dungeon", "look at the implements and pick them up to see what they are", outcome, "You cut yourself on one of the rusty tools and start bleeding.")
                        st.session_state.health -= 2
                        set_result("success", story)
                        st.rerun()
                with right:
                    if st.button("🕯 Look around and then leave."):
                        outcome = "The player has a look around, but doesn't touch anything, and then leaves."
                        story = generate_story("The Dungeon", "look around but don't feel like touching anything", outcome, "You leave almost as quickly as you came in, ignoring all the tools and implements.")
                        set_result("success", story)
                        st.rerun()
               
            else:
                show_result()
                show_continue_button()
 
   
# ============================================================
# CASTLE GATE
# ============================================================
    #🌙 The Castle Gate
    #You reach the iron gate. Freedom is beyond it.
 
    elif room == "castle_gate":
            show_room("🏰 The Castle Gate", "\nThe Castle Gate is in sight - just ahead!")
            if not st.session_state.action_complete:
                    if st.button("Run towards the gate."):
                        outcome = "The player dashes towards the castle gate and the smell of freedom."
                        story = generate_story("The Castle Gate", "player runs towards the gate", outcome, "Well done! You have successfully Escaped The Castle!")
                        set_result("success", story)
               
            else:
                show_result()
                st.header("🏆 YOU ESCAPED THE CASTLE!")
                st.balloons()
       
            st.divider()
            if st.button("🔄 Play Again"):
                st.balloons()
                restart_game()