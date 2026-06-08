from abc import ABC, abstractmethod

from abc import ABC


class Absclass(ABC):

    def print(self,x):
        print("Passed value: ", x)

    @abstractmethod
    def display(self):
      print("We are inside Absclass task")

class test_class(Absclass):
    def display(self):
        print("We are inside test_class task")

test_obj = test_class()
test_obj.display()
test_obj.print(100)