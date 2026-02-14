import tkinter as tk
from gameUI import GameGUI

NUMBER_OF_PLAYERS = 3
NUMBER_OF_ROUNDS = 10
NUMBER_OF_HANDS = 2

# Launch the GUI
if __name__ == "__main__":
    root = tk.Tk()
    gui = GameGUI(root, NUMBER_OF_PLAYERS, NUMBER_OF_ROUNDS, NUMBER_OF_HANDS)
    root.mainloop()