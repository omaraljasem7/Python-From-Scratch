from sales.order import create_order
from sales.billing import create_billing
from sales.delivery import create_delivery

from sales import TAX_RATE


# craete an order
create_order()

# create a delivery
create_delivery()

# create a billing 
create_billing()

print(f"Tax_RATE= {TAX_RATE}")
