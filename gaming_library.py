games = []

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
        game_name = input("Enter game name:" ).strip()
        games.append(game_name)
        print(f"{game_name} added successfully!")








    elif choice in ("2", "view library"):
        for game_name in games:
            print(game_name)

        if not games:
            print("List is empty!")








    elif choice in ("3", "search game"):
        search_game = input("Please enter the game you are looking for: ").strip()

        if search_game.lower() in [game_name.lower() for game_name in games]:
            print(f"{search_game} is in your library!")
        else:
            print("Game is not in the list!")







    elif choice in ("4", "remove game"):
        remove_game = input("Please enter the game you wish to remove: ").strip()
        
        lower_games = [game_name.lower() for game_name in games]

        if remove_game.lower() in lower_games:

            confirm = input("Are you sure? (yes/no): ").strip().lower()

            if confirm =="yes":
                index = lower_games.index(remove_game.lower())
                removed_games = games.pop(index)
                print(f"{removed_games} has been removed from the library!")

            else:
                print("Removal was cancelled")
        else:
            print("Game not found")




    elif choice in ("5", "update status"):
        print("Update Status Selected")







    elif choice in ("6", "exit"):
        print("Exit Selected")
        
        break


    else:
        print("Invalid Choice")