def add_new_question():
    """
    Asks the user for question details and appends to file.
    """
    print("\n--- Admin: Add New Question ---")
    question = input("Enter Question Text: ")
    opt_a = input("Enter Option A: ")
    opt_b = input("Enter Option B: ")
    ans = input("Enter Correct Option (A/B): ").upper()
    
    # Basic Validation
    if ans not in ['A', 'B']:
        print("Error: Answer must be A or B. Question not saved.")
        return

    # Prepare the string format: Question|A|B|Ans
    new_entry = f"\n{question}|{opt_a}|{opt_b}|{ans}"
    
    try:
        # Open in 'a' (Append) mode so we don't delete old questions
        with open("questions.txt", "a") as f:
            f.write(new_entry)
        print("Question added successfully!")
    except Exception as e:
        print(f"Error saving file: {e}")