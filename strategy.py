import random as rd

class Strategy:
  def __init__(self, strategy_choice_id):
    self.__id = strategy_choice_id 
    self.__selected_strategy = self.get_selected_strategy(strategy_choice_id)

  def get_selected_strategy(self,id):
    return [
      self.random_player_random_hand,
      self.always_next_player_random_hand,
      self.always_last_player_random_hand,
    ][id]
  
  def do_strategy(self, active_player, other_players):
    return self.__selected_strategy(active_player, other_players)
  
  def random_player_random_hand(self, active_player, other_players):
    alive_hands = [hand for hand in active_player.get_hands() if hand.is_alive() and hand.get_fingers() > 0]
    attacker_hand = rd.choice(alive_hands)
    return rd.choice(other_players), rd.randint(0,1), attacker_hand.get_fingers()

  def always_next_player_random_hand(self, active_player, other_players):
    pass

  def always_last_player_random_hand(self, active_player, other_players):
    pass

  def __str__(self):
    return [
      "Random player, random hand",
      "Always next player, random hand",
      "Always last player, random hand",
    ][self.__id]