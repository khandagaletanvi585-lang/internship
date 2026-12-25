#Given a list of prices, use map() to increase each price by 10%
def price():
    prices=[]
    pricess=int(input("enter the number of price : "))
    for num in range(pricess):
        num=float(input("enter the price : "))
        prices.append(num)
    a=lambda n : n-(n*0.1)
    price_list=list(map(a,prices))
    print(f"original price = {prices}")
    print(f"after increasing 10% price = {price_list}")
price()