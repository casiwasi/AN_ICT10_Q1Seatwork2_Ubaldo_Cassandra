from pyscript import display

# String Data Type
restaurant_name="Bistro Sta Chiara"
owner="OBMC"

# Int Data Type
year_since= 2025

# FLoat Data Type
tax_rate= 0.08

# FLoat Data Type
delivery= True
dine_in= True
TakeOut= False

# List Data Type
product_names= ["Croissant","Samosa","Cheese Danish","Jelly Donuts","Madeleines","Mochi","Empanadas","Macaroons","Tarte Tatin","Fruit Tart","Cream Puffs","Apple Pie","Beignets","Steamed Buns","Cinnamon Rolls","Cherry Pie","Cannoli","Palmiers","Mooncakes","Eclairs"]

# Tuple Data Type
business_hours=("11:00AM", "10:00PM")

# Dictionary Data Type
menu= {
    "Croissant": 100,
    "Samosa": 100,
    "Cheese Danish": 100,
    "Jelly Donuts": 100,
    "Madeleines": 100,
    "Mochi": 100,
    "Empanadas": 100,
    "Macaroons": 100,
    "Tarte Tatin": 100,
    "Fruit Tart": 100,
    "Cream Puffs": 100,
    "Apple Pie": 100,
    "Beignets": 100,
    "Steamed Buns": 100,
    "Cinnamon Rolls": 100,
    "Cherry Pie": 100,
    "Cannoli": 100,
    "Palmiers": 100,
    "Mooncakes": 100,
    "Eclairs": 100    
}

# Set Data Type
common_allergens={"gluten", "dairy", "nuts"}

display(restaurant_name, target="name1")
display(f"Owner:{owner}", target="owner")
display(f"Since {year_since}", target="since")
display(f"Menu Pricelist", target="heading1")

display(product_names[0], target="prod1")
display(f"P: {menu ['Croissant']:.2f}", target="price1")

display(product_names[1], target="prod2")
display(f"P: {menu ['Samosa']:.2f}", target= "price2")

display(product_names[2], target="prod3")
display(f"P: {menu ['Cheese Danish']:.2f}", target= "price3")

display(product_names[3], target="prod4")
display(f"P: {menu ['Jelly Donuts']:.2f}", target= "price4")

display(product_names[4], target="prod5")
display(f"P: {menu ['Madeleines']:.2f}", target= "price5")

display(product_names[5], target="prod6")
display(f"P: {menu ['Mochi']:.2f}", target= "price6")

display(product_names[6], target="prod7")
display(f"P: {menu ['Empanadas']:.2f}", target= "price7")

display(product_names[7], target="prod8")
display(f"P: {menu ['Macaroons']:.2f}", target= "price8")

display(product_names[8], target="prod9")
display(f"P: {menu ['Tarte Tatin']:.2f}", target= "price9")

display(product_names[9], target="prod10")
display(f"P: {menu ['Fruit Tart']:.2f}", target= "price10")

display(product_names[10], target="prod11")
display(f"P: {menu ['Cream Puffs']:.2f}", target= "price11")

display(product_names[11], target="prod12")
display(f"P: {menu ['Apple Pie']:.2f}", target= "price12")

display(product_names[12], target="prod13")
display(f"P: {menu ['Beignets']:.2f}", target= "price13")

display(product_names[13], target="prod14")
display(f"P: {menu ['Steamed Buns']:.2f}", target= "price14")

display(product_names[14], target="prod15")
display(f"P: {menu ['Cinnamon Rolls']:.2f}", target= "price15")

display(product_names[15], target="prod16")
display(f"P: {menu ['Cherry Pie']:.2f}", target= "price16")

display(product_names[16], target="prod17")
display(f"P: {menu ['Cannoli']:.2f}", target= "price17")

display(product_names[17], target="prod18")
display(f"P: {menu ['Palmiers']:.2f}", target= "price18")

display(product_names[18], target="prod19")
display(f"P: {menu ['Mooncakes']:.2f}", target= "price19")

display(product_names[19], target="prod20")
display(f"P: {menu ['Eclairs']:.2f}", target= "price20")
