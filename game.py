from player import Player

NUMBER_OF_PLAYERS = 4
NUMBER_OF_ROUNDS = 1

class Game:
  def __init__(self):
    self.__game_is_running = True
    self.__players = []
    for i in range(NUMBER_OF_PLAYERS):
      self.__players.append(Player(i))

  def run_game(self):
    for i in range(NUMBER_OF_ROUNDS):
      print(f"Starting round {i+1}")
      self.do_round()

  def do_round(self):
    alive_players = self.get_alive_players()
    number_of_alive_players = len(alive_players)
    for i in range(number_of_alive_players):
      active_player = alive_players[i]
      other_players = [other for other in alive_players if other != active_player]
      active_player.play(other_players)

  def get_alive_players(self):
    return [player for player in self.__players if player.is_alive()]
  
if __name__ == "__main__":
  game = Game()
  game.run_game()