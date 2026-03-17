class Calculator():
    # function to add two integers and return output in integer
    def Add(self, first_number, second_number):
        return first_number + second_number

    # function to subtract two integers
    def Subtract(self, a, b):
        return a-b

    # function to divide two integers and the output can be integer or double value
    def Divide(self, a, b):
        if b == 0:
            print("Error! Division by zero!")
        else:
            return a/b

    # Function to multiply two integers
    def Multiply(self, a, b):
        return a*b