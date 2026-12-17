
class Calculator:

    def __init__(self):
        self.expression = ""

    def add_value(self, value):
        self.expression += str(value)

    def clear(self):
        self.expression = ""

    def calculate(self):

        try:
            result = eval(self.expression)

            self.expression = str(result)

            return self.expression

        except ZeroDivisionError:
            self.expression = ""
            return "Cannot divide by zero"

        except Exception:
            self.expression = ""
            return "Invalid Expression"


# Test the calculator
if __name__ == "__main__":

    calc = Calculator()

    calc.add_value("10")
    calc.add_value("+")
    calc.add_value("5")

    print("Expression:", calc.expression)
    print("Answer:", calc.calculate())
