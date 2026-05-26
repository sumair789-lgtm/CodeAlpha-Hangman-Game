import random

def hangman():
    words = ["python", "coding", "github", "intern", "script"]
    word = random.choice(words)
    guessed = []
    attempts = 6
    
    print("🎮 Welcome to Hangman!")
    print(f"The word has {len(word)} letters.\n")
    
    while attempts > 0:
        # Display current word state
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "
        
        print(f"Word: {display}")
        print(f"Guessed letters: {', '.join(guessed) if guessed else 'None'}")
        print(f"Incorrect guesses left: {attempts}")
        
        # Check win condition
        if all(letter in guessed for letter in word):
            print(f"\n🎉 You WIN! The word was '{word}'!")
            return
        
        # Get player input
        guess = input("\nEnter a letter: ").lower().strip()
        
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single letter.\n")
            continue
        
        if guess in guessed:
            print("⚠️  You already guessed that letter!\n")
            continue
        
        guessed.append(guess)
        
        if guess in word:
            print(f"✅ '{guess}' is in the word!\n")
        else:
            attempts -= 1
            print(f"❌ '{guess}' is NOT in the word!\n")
    
    print(f"💀 Game Over! The word was '{word}'.")

hangman()