class Item:
    """
    Represents an item in the inventory.
    """
    def __init__(self, name, description, quantity, location, min_quantity, responsible_person):
        self.name = name
        self.description = description
        self.quantity = quantity
        self.location = location
        self.min_quantity = min_quantity
        self.responsible_person = responsible_person
        # image attribute is omitted for now

inventory = []

def display_items():
    """
    Displays all items in the inventory.
    """
    if not inventory:
        print("Inventory is empty.")
        return

    print("\n--- Inventory ---")
    for i, item in enumerate(inventory):
        low_stock_indicator = " (LOW STOCK)" if item.quantity <= item.min_quantity else ""
        print(f"{i+1}. {item.name}{low_stock_indicator}")
        print(f"   Description: {item.description}")
        print(f"   Quantity: {item.quantity}")
        print(f"   Location: {item.location}")
        print(f"   Min Quantity: {item.min_quantity}")
        print(f"   Responsible: {item.responsible_person}")
    print("-----------------\n")

def add_item():
    """
    Adds a new item to the inventory.
    """
    name = input("Enter item name: ")
    description = input("Enter item description: ")
    quantity = int(input("Enter quantity: "))
    location = input("Enter item location: ")
    min_quantity = int(input("Enter minimum quantity: "))
    responsible_person = input("Enter responsible person: ")

    item = Item(name, description, quantity, location, min_quantity, responsible_person)
    inventory.append(item)
    print(f"Item '{name}' added successfully.")

def edit_item():
    """
    Edits an existing item in the inventory.
    """
    display_items()
    if not inventory:
        return

    try:
        choice = int(input("Enter the number of the item to edit: ")) - 1
        if 0 <= choice < len(inventory):
            item = inventory[choice]
            print(f"Editing item: {item.name}")
            item.name = input(f"Enter new name ({item.name}): ") or item.name
            item.description = input(f"Enter new description ({item.description}): ") or item.description
            item.quantity = int(input(f"Enter new quantity ({item.quantity}): "))
            item.location = input(f"Enter new location ({item.location}): ") or item.location
            item.min_quantity = int(input(f"Enter new minimum quantity ({item.min_quantity}): "))
            item.responsible_person = input(f"Enter new responsible person ({item.responsible_person}): ") or item.responsible_person
            print("Item updated successfully.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def delete_item():
    """
    Deletes an item from the inventory.
    """
    display_items()
    if not inventory:
        return

    try:
        choice = int(input("Enter the number of the item to delete: ")) - 1
        if 0 <= choice < len(inventory):
            item = inventory.pop(choice)
            print(f"Item '{item.name}' deleted successfully.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input. Please enter a number.")


def use_item():
    """
    Uses an item from the inventory, decrementing its quantity.
    """
    display_items()
    if not inventory:
        return

    try:
        choice = int(input("Enter the number of the item to use: ")) - 1
        if 0 <= choice < len(inventory):
            item = inventory[choice]
            used_quantity = int(input(f"How many units of '{item.name}' did you use? "))
            if used_quantity <= item.quantity:
                item.quantity -= used_quantity
                print(f"{used_quantity} units of '{item.name}' used. New quantity: {item.quantity}")
                if item.quantity <= item.min_quantity:
                    print(f"Warning: Low stock for '{item.name}'!")
            else:
                print("Not enough stock.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """
    Main function to run the inventory management application.
    """
    # Sample data for testing
    inventory.append(Item("Laptop", "A portable computer", 10, "Office A", 5, "John Doe"))
    inventory.append(Item("Mouse", "A computer mouse", 20, "Office B", 10, "Jane Smith"))
    inventory.append(Item("Keyboard", "A computer keyboard", 5, "Office A", 5, "John Doe"))

    while True:
        print("\n--- Inventory Management Menu ---")
        print("1. Display all items")
        print("2. Add a new item")
        print("3. Edit an item")
        print("4. Delete an item")
        print("5. Use an item")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_items()
        elif choice == "2":
            add_item()
        elif choice == "3":
            edit_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            use_item()
        elif choice == "6":
            print("Exiting application.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
