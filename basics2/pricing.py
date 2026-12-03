def get_net_price(price,tax_rate,discount=0):
    discounted_price=price * (1-discount)
    net_price = discounted_price * ( 1+ tax_rate)
    return net_price

def get_tax (price , tax_rate=0):
    return price * tax_rate


#Test of the function 
# tax = get_tax(100,0.19)
# print(tax)

# # Test of the of the price after discount and with a tax 
# net_price = get_net_price(100,0.19,0.2)
# print(net_price)