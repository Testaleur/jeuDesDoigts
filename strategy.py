class Strategy:
  def __init__(self, strategy_choice_id):
    self.__id = strategy_choice_id 
    self.selected_strategy = self.get_selected_strategy(strategy_choice_id)

  def get_selected_strategy(self,id):
    return [
      self.random_player_random_hand,
      self.always_next_player_random_hand,
      self.always_last_player_random_hand,
    ][id]
  
  def random_player_random_hand(self, active_player, other_players):
    pass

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