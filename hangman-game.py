import random

def load_words(level):
    words = {
        "easy": ["apple", "banana", "grapes", "orange", "lemon"],
        "medium": ["python", "laptop", "bottle", "college", "friend"],
        "hard": ["artificial", "intelligence", "university", "television", "javascript"]
    }
    return words[level]

def play_hangman():
    print("\n🎮 Welcome to the Smart Hangman Game!")
    level = input("Choose difficulty (easy / medium / hard): ").lower()
    word = random.choice(load_words(level))
    guessed = ""
    tries = 7
    score = 0

    while tries > 0:
        display = "".join([letter if letter in guessed else "_" for letter in word])
        print("Word:", " ".join(display))
        if "_" not in display:
            print("🎉 Correct! You guessed the word:", word)
            score += 10
            break
        guess = input("Enter a letter: ").lower()
        if guess in guessed:
            print("⚠️ Already tried!")
        else:
            guessed += guess
            if guess not in word:
                tries -= 1
                print("❌ Wrong! Tries left:", tries)

    if tries == 0:
        print("💀 Game Over! The word was:", word)

    with open("player_score.txt", "a") as f:
        f.write(f"Level: {level} | Word: {word} | Score: {score}\n")
    print("Score saved to player_score.txt\n")

def main():
    while True:
        play_hangman()
        again = input("Do you want to play again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing Hangman!")
            break

main()
