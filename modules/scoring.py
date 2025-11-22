import datetime # To add a timestamp

def save_score(username, score):
    """Saves the player's score to history.txt"""
    date_str = str(datetime.date.today())
    entry = f"{username},{score},{date_str}\n"
    
    try:
        with open("history.txt", "a") as f:
            f.write(entry)
        print("Score saved successfully.")
    except Exception as e:
        print("Could not save score.")

def show_history():
    """Reads and displays previous scores."""
    print("\n--- Hall of Fame ---")
    print(f"{'Player':<15} {'Score':<10} {'Date':<12}")
    print("-" * 40)
    
    try:
        with open("history.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    print(f"{parts[0]:<15} {parts[1]:<10} {parts[2]:<12}")
    except FileNotFoundError:
        print("No history found yet.")
    print("-" * 40)