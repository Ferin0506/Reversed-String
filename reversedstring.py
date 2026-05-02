try:
    class Reverse:
        def __init__(self, s=""):
            self.s = s

        def get_reversed(self):
            return self.s[::-1]
    
    user_word = str(input("Enter anything: "))
    obj = Reverse(user_word)
    print(obj.get_reversed())

except ValueError:
    print("Enter Valid Input")

except TypeError:
    print("Please Enter A String")

except AttributeError:
    print("Invalid Input")
