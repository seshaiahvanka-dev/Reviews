from abc import ABC,abstractmethod


class Hotel(ABC):
    def __init__(self, room_no, type,price,is_available):

        self.room_no = room_no
        self.type = type
        self.price = price
        self.is_available = is_available

    @abstractmethod
    def book_room(self,room_no):
            pass

    @abstractmethod
    def checkout_room(self,room_no):
            pass

    @abstractmethod
    def get_avail_rooms(self):
            pass

class StandardRoom(Hotel):
    def __init__(self,room_no,type,price,is_available):
        super().__init__(room_no,type,price,is_available)
    
    def book_room(self,room_no):
        print(room_no,"was booked")

    def checkout_room(self,room_no):
        print(room_no,"was Checked out")

    def get_avail_rooms(self):
        print('There is no availability of rooms')

class DeluxRoom(Hotel):
    def __init__(self,room_no,type,price,is_available):
        super().__init__(room_no,type,price,is_available)

    def book_room(self,room_no):
            print(room_no,"was booked")

    def checkout_room(self,room_no):
        print(room_no,"was Checked out")

    def get_avail_rooms(self):
        print('There is availability of rooms')

s = StandardRoom(105,'Standard',1500,'Yes')

d = DeluxRoom(201,'Delux',2000,'No')

s.book_room(501)
s.checkout_room(605)
s.get_avail_rooms()
d.book_room(302)
d.checkout_room(204)
d.get_avail_rooms()


