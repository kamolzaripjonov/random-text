import random

def hangman():
    words = ['python', 'dasturchi', 'kod', 'kompyuter', 'klaviatura']
    word = random.choice(words)
    guessed = ['_'] * len(word)
    tries = 6
    guessed_letters = set()

    print("Hangman o'yiniga xush kelibsiz!")

    while tries > 0 and '_' in guessed:
        print(f"\nSo'z: {' '.join(guessed)}")
        print(f"Qolgan urinshlar: {tries}")
        print(f"Tanish harflar: {', '.join(sorted(guessed_letters))}")

        guess = input("Harflardan birini kiriting: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Iltimos, bitta harf kiriting.")
            continue

        if guess in guessed_letters:
            print("Siz allaqachon shu harfni kiritgansiz.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            for i, ch in enumerate(word):
                if ch == guess:
                    guessed[i] = guess
            print("To'g'ri!")
        else:
            tries -= 1
            print("Noto'g'ri!")

    if '_' not in guessed:
        print(f"Tabriklaymiz! So'z topildi: {word}")
    else:
        print(f"O'yin tugadi! So'z: {word}")

if __name__ == "__main__":
    hangman()

