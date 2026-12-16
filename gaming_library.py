def display_menu():

    print("=" * 36)
    print("       Gaming Library Manager")
    print("=" * 36)


    print("1.Add Game")
    print("2.View Library")
    print("3.Search Game")
    print("4.Remove Game")
    print("5.Update Status")
    print("6.Exit")
while True: 
    display_menu()
    
    choice = input("Enter your choice: ").strip().lower()

    if choice in ("1", "add game"):
        print("Add Game Selected")

    elif choice in ("2", "view library"):
        print("View Library Selected")

    elif choice in ("3", "search game"):
        print("Search Game Selected")

    elif choice in ("4", "remove game"):
        print("Remove Game Selected")

    elif choice in ("5", "update status"):
        print("Update Status Selected")

    elif choice in ("6", "exit"):
        print("Exit Selected")
        
        break


    else:
        print("Invalid Choice")