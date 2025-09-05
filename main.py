from pyscript import display


restaurant_name = "Bonchon" # String
owner_name = "Owner: Seo Jin-Duk"     # String     
year_established = 2002 # integer
popular_item_price = "Korean BBQ Chicken" # float
has_delivery = True # boolean

business_hours = ("10:00 AM", "10:00 PM") # tuple
result = ', '.join(business_hours) # string
display(result, target="div5")

tax_rate = 0.07 # float
is_open_on_weekends = True # boolean
number_of_locations = 350 # integer


display(restaurant_name, target="div2")
display(owner_name, target="div3")
display(year_established, target="div3")

