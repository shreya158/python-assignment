


def add_item(menu, item):
    if item not in menu:
        menu.append(item)
    return menu

def remove_item(menu, item):
    try:
        menu.remove(item)
        return menu, f"Removed '{item}'"
    except ValueError:
        return menu, f"'{item}' not found in menu"

def check_item(menu, item):
    return f"{item} is available" if item in menu else f"{item} is not available"

if __name__ == "__main__":
    initial_menu = ["Pizza", "Burger", "Pasta", "Salad"]
    add_item_name = "Tacos"
    remove_item_name = "Salad"
    check_item_name = "Pizza"

    menu = initial_menu.copy()
    menu = add_item(menu, add_item_name)
    menu, remove_msg = remove_item(menu, remove_item_name)
    availability = check_item(menu, check_item_name)

    print("Updated menu:", menu)
    print("Remove message:", remove_msg)
    print("Availability:", availability)
    
