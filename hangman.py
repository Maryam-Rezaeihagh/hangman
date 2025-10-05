import random

def play_hangman():
    words = ["python", "programmering", "dator", "spel", "hangman", "skola"]
    secret_word = random.choice(words)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("\n🎮 Välkommen till HANGMAN!")
    print("Datorn har valt ett ord med", len(secret_word), "bokstäver.\n")

    while True:
        # Display current word
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print("Ordet:", display_word)

        # Win
        if all(letter in guessed_letters for letter in secret_word):
            print("🎉 Grattis! Du gissade ordet:", secret_word)
            break

        # Lose
        if wrong_guesses >= max_wrong:
            print("💥 Du förlorade! Ordet var:", secret_word)
            break

        # Status
        print("Gissade bokstäver:", " ".join(sorted(guessed_letters)) or "-")
        print(f"Felgissningar: {wrong_guesses} / {max_wrong}\n")

        # Player input
        guess = input("Gissa en bokstav: ").strip().lower()

        # Validate input
        if len(guess) != 1:
            print("👉 Ange exakt EN bokstav (bara en, inte flera). Försök igen.\n")
            continue
        if not guess.isalpha():
            print("👉 Ange en bokstav (a–z). Försök igen.\n")
            continue

        # Already guessed
        if guess in guessed_letters:
            print("⚠️ Du har redan gissat den bokstaven.\n")
            continue

        guessed_letters.append(guess)

        # Check if correct
        if guess in secret_word:
            print("✅ Rätt gissat!\n")
        else:
            print("❌ Fel gissat!\n")
            wrong_guesses += 1

# Main loop (play again)
while True:
    play_hangman()
    again = input("\nVill du spela igen? (j/n): ").strip().lower()
    if again != "j":
        print("Tack för att du spelade! 👋")
        break