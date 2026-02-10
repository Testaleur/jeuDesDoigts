from hand import Hand
from strategy import Strategy

NUMBER_OF_HANDS = 2

class Player:
  def __init__(self, id):
    self.__id = id
    self.__is_playing = True
    self.__hands = []
    for i in range(NUMBER_OF_HANDS):
      self.__hands.append(Hand(i))
    self.__strategy = self.pick_strategy()

  def is_alive(self):
    return self.__is_playing
  
  def play(self, other_players):
    target, hand_id = self.__strategy(self, other_players)
    hand = target.get_hands()[hand_id]
    hand.add_finger()
    print(f"Player {self.__id} attacks player {self.__id}, hand {hand_id}") # to do

  def pick_strategy(self):
    return Strategy(0)
  
  def __str__(self):
    return f"Player {self.__id} - [{str(self.__hands[0])}, {str(self.__hands[1])}]"
  
  def add_finger_to_hand(self, selected_hand_id):
    self.__hands[selected_hand_id].add_finger()

  def give_finger_to_dead_hand(self, id_dead_hand, id_other_hand):
    dead_hand = self.__hands[id_dead_hand]
    other_hand = self.__hands[id_other_hand]
    if other_hand.get_fingers()>=1:
      other_hand.take_off_finger()
      dead_hand.revive()

  def get_hands(self):
    return self.__hands
  
  def get_id(self):
    return self.__id