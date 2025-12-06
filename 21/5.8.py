# Program oblicza całkowity koszt zakupów na podstawie cennika i zawartości koszyka

prices = {'milk': 1.49, 'butter': 2.09, 'juice': 1.19, 'bread': 1.99}

cart = {'juice': 3, 'bread': 1, 'milk': 2}

total_cost = 0

for item in cart:
    price = prices[item]       
    quantity = cart[item]      
    total_cost += price * quantity

print(f"Total cost: {total_cost}")