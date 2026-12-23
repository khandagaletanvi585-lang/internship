#Given a list of prices, use map()
 #to apply a 10% discount to each price.
def price():
    prices=[100,200,20,30,60,190]
    a=lambda n : n-(n*0.1)
    price_list=list(map(a,prices))
    print(f"original price = {prices}")
    print(f"after applying 10% discount = {price_list}")
price()