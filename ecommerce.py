def calculate_total(cart_items):
    
    if not cart_items:
        return 0.0

    total = sum(cart_items.values())
    if len(cart_items) > 5:
        total *= 0.9  

    return total

if __name__ == "__main__":
    cart_items = {'Laptop': 50000, 'Headphones': 2000, 'Mouse': 500, 'Keyboard': 1500}
    total = calculate_total(cart_items)
    print(f"Total Price: {int(total) if total.is_integer() else round(total, 2)}")
    
