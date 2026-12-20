class Parent:
    def __init__(self, num):
        self.__num = num

    def get_num(self):
        return self.__num


class Child(Parent):
    def __init__(self, val, num):
        self.__value = val

    def get_val(self):
        return self.__value


c = Child(100, 10)

print("Parent Number: ", c.get_val())
