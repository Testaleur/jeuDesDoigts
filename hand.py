class Hand:
  def __init__(self, id):
    self.__id = id
    self.__number_of_fingers_up = 1
    self.__alive = True
      
  def get_fingers(self):
    return self.__number_of_fingers_up
  
  def add_finger(self, number_of_fingers_to_add):
    self.__number_of_fingers_up += number_of_fingers_to_add
    self.check_if_alive()
  
  def take_off_finger(self):
    self.__number_of_fingers_up -= 1

  def is_alive(self):
    return self.__alive
  
  def check_if_alive(self):
    if self.__alive and self.__number_of_fingers_up >= 4:
      self.kill()

  def kill(self):
    print(f"Hand dies")
    self.__alive = False

  def revive(self):
    print(f"Hand revives")
    self.__alive = True
    self.__number_of_fingers_up = 1

  def __str__(self):
    if(self.__alive):
      return str(self.__number_of_fingers_up)
    else :
      return "Dead hand"