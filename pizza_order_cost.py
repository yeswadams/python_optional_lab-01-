order_details: dict[str, str | int] = {
    "size": input("What size of pizza do you want to order? ").lower().strip(),
    "toppings": input("Do you want toppings? ").lower().strip(),
    "distance": int(input("How far do you stay? ").strip())
}
def total_cost(order_details: dict[str, str | int]):
    if order_details["size"] == "small":
        pizza_cost = 8
    elif order_details["size"] == "large":
        pizza_cost = 12
    else:
        return "We don't have that size of Pizza"
    
    if order_details["toppings"] == "Yes":
        pizza_cost += 1
    else: 
        return pizza_cost
    
    if order_details["distance"] <= 5:
        delivery_cost = 5
    else: 
        return pizza_cost
    
    return pizza_cost + delivery_cost

print(total_cost(order_details))