def calculate_tax (price,tax):
    return price*tax

def print_billing_doc():
    tax_rate = 0.1
    products = [
        {'name':'Bank','price':30},
        {'name':'Pen','price':5}
    ]

    print(f'Name\tPrice\tTax')
    for product in products:
        tax = calculate_tax(product['price'],tax_rate)
        print(f"{product['name']}\t {product['price']}\t {tax_rate}")


## This will be executed only if the function is executed from the function 
# will not be executed from other files that imports this file

if __name__ == '__main__':
    print_billing_doc()



