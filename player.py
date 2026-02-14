from hand import Hand
from strategy import Strategy

class Player:
  def __init__(self, id, number_of_hands):
    self.__id = id
    self.__is_playing = True
    self.__hands = []
    for i in range(number_of_hands):
      self.__hands.append(Hand(i))
    self.__strategy = self.pick_strategy()

  def is_alive(self):
    return self.__is_playing
  
  def play(self, other_players):
    # pick player and hand to attack, and how many fingers to add
    target_player, hand_id, number_of_fingers_to_add = self.__strategy.do_strategy(self, other_players)
    hand = target_player.get_hands()[hand_id]
    print(f"Player {self.__id} attacks player {target_player.get_id()}, hand {hand_id}")
    # add finger to the hand
    hand.add_finger(number_of_fingers_to_add)
    # instant revive if possible
    target_player.try_revive()
    # check if the player is still alive
    target_player.checkIfAlive()

  def checkIfAlive(self):
    if not any(hand.is_alive() for hand in self.__hands):
      print(f"Player {self.__id} dies")
      self.__is_playing = False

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

  def try_revive(self):
    dead_hands = [i for i, h in enumerate(self.__hands) if not h.is_alive()]
    alive_hands = [i for i, h in enumerate(self.__hands) if h.is_alive() and h.get_fingers() >= 2]

    if dead_hands and alive_hands:
      self.give_finger_to_dead_hand(dead_hands[0], alive_hands[0])
      return True
    return False


  def get_hands(self):
    return self.__hands
  
  def get_id(self):
    return self.__id