from modules import game, admin, scoring

def main():
    print("Welcome to Python Quiz Master")
    username = input("Enter your name: ")

    while True:
        print(f"\nHello {username}, choose an option:")
        print("1. Play Quiz")
        print("2. Add Question (Admin)")
        print("3. View High Scores")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == '1':
            final_score = game.play_quiz()
            if final_score is not None:
                scoring.save_score(username, final_score) # Create this in scoring.py
        elif choice == '2':
            admin.add_new_question() # Create this in admin.py
        elif choice == '3':
            scoring.show_history()   # Create this in scoring.py
        elif choice == '4':
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()