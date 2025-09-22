shopping_list = []

while True:
    action = input("Do you want to add, remove, view or quit?").lower()

    if action == "add":
        item = input("What do you want to add?")
        shopping_list.append(item)
        print(f"{item} has been added to your list")
        print(f"Updated list: {shopping_list}")

    elif action == "remove":
        remove_item = input("What item would you like removed?")
        if remove_item in shopping_list:
            shopping_list.remove(remove_item)
            print(f"{remove_item} has been removed from your list.")
        else:
            print(f"{remove_item} was not found")

    elif action == "view":
        print("Your list:")
        for i, item in enumerate(shopping_list, start=1):
            print(f"{i}. {item}")

    elif action == "quit":
        print("Goodbye cabron")
        break

    else:
        print("Invalid action, please choose whether to add, remove, view or quit")
