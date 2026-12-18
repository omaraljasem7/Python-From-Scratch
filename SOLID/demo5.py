# Dependency Inversion Principle (DIP)
# No direct Dependeny for direct implemetnation 
# Depenedency should be over an abtract class or interface 

# class FXConverter:
#     def convert(self,from_currency,to_currency,amount):
#         print(f'Converting from {from_currency} To {to_currency}= {amount*1.2}')


# class App:
#     def start(self):
#         converter=FXConverter()
#         converter.convert('EUR','USD',100)


# app = App()
# app.start()


from abc import ABC
from abc import abstractmethod

class CurrencyConverter(ABC):
    @abstractmethod
    def convert(self,from_currency,to_currency,amount):
        pass

class FxConverter(CurrencyConverter):
    def convert(self,from_currency,to_currency,amount):
        print(f'Converting from {from_currency} To {to_currency}= {amount*1.2}')
        return amount*1.15
    
class AlphaConverter(CurrencyConverter):
    def convert(self,from_currency,to_currency,amount):
        print(f'Converting from {from_currency} To {to_currency}= {amount*1.2}')
        return amount*1.2

class App():
    def __init__(self,converter):
        self.converter=converter

    def start(self):
        self.converter.convert('EUR','USD',100)

converter=FxConverter()

app=App(converter)
app.start()

converter= AlphaConverter()

app=App(converter)
app.start()

