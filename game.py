from player import Player

class Game:
  def __init__(self, NUMBER_OF_PLAYERS, NUMBER_OF_ROUNDS, number_of_hands):
    self.__number_of_rounds = NUMBER_OF_ROUNDS
    self.__game_is_running = True
    self.__players = []
    for i in range(NUMBER_OF_PLAYERS):
      self.__players.append(Player(i, number_of_hands))

  def run_game(self):
    number_of_round = 0
    while self.__game_is_running:
       self.do_round()
       number_of_round += 1
       if number_of_round >= self.__number_of_rounds or len(self.get_alive_players()) <= 1:
         self.__game_is_running = False
         print("Game over")
         print(f"Number of rounds: {number_of_round}")
         print(f"Alive players: {[str(player) for player in self.get_alive_players()]}")
         break

  def do_round(self):
    alive_players = self.get_alive_players()
    number_of_alive_players = len(alive_players)
    for i in range(number_of_alive_players):
      active_player = alive_players[i]
      if not active_player.is_alive():
        continue
      other_players = [other for other in alive_players if other != active_player]
      active_player.play(other_players)

  def get_alive_players(self):
    return [player for player in self.__players if player.is_alive()]
  