def play_quiz():
    score = 0
    total_q = 0
    
    try:
        with open("questions.txt", "r") as f:
            questions = f.readlines()
    except FileNotFoundError:
        print("No questions found! Ask Admin to add some.")
        return

    print("\n--- Starting Quiz ---")
    
    for line in questions:
        parts = line.strip().split("|")
        if len(parts) < 4: continue # Skip broken lines
        
        q_text, opt_a, opt_b, correct_ans = parts
        
        print(f"\nQ: {q_text}")
        print(f"A) {opt_a}")
        print(f"B) {opt_b}")
        
        user_ans = input("Your Answer (A/B): ").strip().upper()
        
        if user_ans == correct_ans:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct was {correct_ans}")
        total_q += 1

    print(f"\nGame Over! You scored {score}/{total_q}")
    return score