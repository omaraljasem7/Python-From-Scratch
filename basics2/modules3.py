# impoort all methods from price 
import pricing as p

tax = p.get_tax(100,0.19)
print(tax)

net_price=p.get_net_price(100,0.19,0.2)
print(net_price)