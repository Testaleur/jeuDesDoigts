from game import Game
import tkinter as tk

class GameGUI:
    def __init__(self, master, number_of_players=3, number_of_rounds=8, number_of_hands=2):
        self.master = master
        self.master.title("Finger Game Simulator")
        
        self.game = Game(number_of_players, number_of_rounds, number_of_hands)
        self.round_number = 0
        self.turn_index = 0
        self.alive_players = self.game.get_alive_players()
        
        # GUI elements
        self.round_label = tk.Label(master, text=f"Round: {self.round_number+1}", font=("Arial", 16))
        self.round_label.pack(pady=5)
        
        self.players_frame = tk.Frame(master)
        self.players_frame.pack(pady=5)
        
        self.player_labels = []
        for player in self.game._Game__players:  # access private __players
            label = tk.Label(self.players_frame, text=str(player), font=("Courier", 12))
            label.pack()
            self.player_labels.append(label)
        
        self.log_frame = tk.Frame(master)
        self.log_frame.pack(pady=5)
        self.log_text = tk.Text(self.log_frame, height=10, width=50)
        self.log_text.pack()
        
        self.next_button = tk.Button(master, text="Next Turn", command=self.next_turn)
        self.next_button.pack(pady=5)
    
    def update_display(self):
        self.round_label.config(text=f"Round: {self.round_number+1}")
        for i, player in enumerate(self.game._Game__players):
            self.player_labels[i].config(text=str(player))
    
    def log_action(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
    
    def next_turn(self):
        alive_players = self.game.get_alive_players()
        if len(alive_players) <= 1 or self.round_number >= self.game._Game__number_of_rounds:
            self.log_action("Game Over!")
            return
        
        # do a single turn for one player
        active_player = alive_players[self.turn_index]
        other_players = [p for p in alive_players if p != active_player]
        
        # handle revival
        revived = active_player.try_revive()
        if revived:
            self.log_action(f"Player {active_player._Player__id} revives a dead hand")
        
        # handle attack
        if other_players:
            target_player, hand_id, number_of_fingers = active_player._Player__strategy.do_strategy(active_player, other_players)
            if target_player:
                before = target_player.get_hands()[hand_id].get_fingers()
                target_player.get_hands()[hand_id].add_finger(number_of_fingers)
                after = target_player.get_hands()[hand_id].get_fingers()
                self.log_action(f"Player {active_player._Player__id} attacks Player {target_player.get_id()} hand {hand_id} : {before} + {number_of_fingers} → {after}")
                target_player.checkIfAlive()
        
        self.update_display()
        
        # move to next turn
        self.turn_index += 1
        if self.turn_index >= len(self.game.get_alive_players()):
            self.turn_index = 0
            self.round_number += 1
            self.log_action(f"--- End of Round {self.round_number} ---")
            if self.round_number >= self.game._Game__number_of_rounds or len(self.game.get_alive_players()) <= 1:
                self.log_action("GAME OVER")
                self.next_button.config(state=tk.DISABLED)
