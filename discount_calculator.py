# CALCULATING DISCOUNT WITHOUT USER INPUTS

def calcuate_discount(price , discount_percent):
    discount_value = discount_percent / 100
    if discount_percent >= 20:
        return price - (price * discount_value)
    
    else:
        return price
    
print(calcuate_discount(120000,20))


# CALCULATING THE DISCOUNT USING USER INPUTS


def calcuate_discount():
    price = float(input('Enter the price\n'))
    discount_percent = float(input('What is the discount percent?\n'))
    discount_value = discount_percent / 100
    if discount_percent >= 20:
        return price - (price * discount_value)
    
    else:
        return price
    
print(calcuate_discount())
