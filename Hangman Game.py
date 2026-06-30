import random

def play_hangman():
    # 5 predefined words (no external files or APIs)
    words = ["python", "hardware", "cybersecurity", "architecture", "analytics"]
    word_to_guess = random.choice(words)
    
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = 6
    
    print("Welcome to Terminal Hangman!")
    print(f"You have {max_attempts} incorrect guesses allowed.")
    
    while incorrect_guesses < max_attempts:
        # Build the current word display (e.g., p y _ _ o n)
        current_display = ""
        for letter in word_to_guess:
            if letter in guessed_letters:
                current_display += letter + " "
            else:
                current_display += "_ "
                
        print(f"\nWord: {current_display.strip()}")
        
        # Check if the player has won
        if "_" not in current_display:
            print("\nCongratulations! You guessed the word correctly!")
            break
            
        # Get user input
        guess = input("Guess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue
            
        guessed_letters.append(guess)
        
        # Check if guess is correct
        if guess in word_to_guess:
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print(f"Incorrect! You have {max_attempts - incorrect_guesses} guesses left.")
            
    # Check if the player lost
    if incorrect_guesses == max_attempts:
        print(f"\nGame Over! You've run out of guesses. The word was: '{word_to_guess}'")

if __name__ == "__main__":
    play_hangman()
