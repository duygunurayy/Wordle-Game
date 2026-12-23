import random
print("Merhaba! Wordle projem başlıyor.")
print("WORDLE OYUNUNA HOŞ GELDİN / WELCOME TO WORDLE")
print("1-Türkçe")
print("2-English")
language_choice=input("Oynak istediğiniz dili seçiniz / Select the language you want to play in(1/2)")
if language_choice=="1":
    print("Türkçe oyuna hoş geldin")
    with open("data/turkish_words.txt", "r", encoding="utf-8") as file:
        word_list = file.read().splitlines()
elif language_choice=="2":
    print("Welcome to the english game")
    with open("data/english_words.txt", "r", encoding="utf-8") as file:
        word_list = file.read().splitlines()
    print("The secret word has been selected.")
else:
    print("Geçersiz seçim yaptınız / Invalid choice.")
    word_list=[]
def check_guess(secret_word,guess):
    result=["gray"]*5
    remaining=list(secret_word)
    for i in range(5):
        if guess[i]==secret_word[i]:
            result[i]="green"
            remaining.remove(guess[i])
    for i in range(5):  
        if result[i]!="green"and guess[i] in remaining:
            result[i]="yellow"
            remaining.remove(guess[i])
    return result
def display_result(guess, result):

    colors = {
        "green": "\033[42m",
        "yellow": "\033[43m",
        "gray": "\033[100m"
    }

    reset = "\033[0m"

    for i in range(5):

        color = colors[result[i]]

        print(f"{color} {guess[i]} {reset}", end=" ")

    print()
if len(word_list)>0:
    secret_word=random.choice(word_list)
if len(word_list)>0:
    attempts=0
    max_attempts=6
    won=False
    while attempts < max_attempts:
        if language_choice=="1":
            guess=input("Tahmininizi griniz (5 harf): ").upper()
        else:
            guess=input("Enter your guess (5 letters): ").upper()
        if len(guess)!=5 :
            if language_choice=="1":
                print("Lütfen 5 harfli bir kelime giriniz. ")
            else:
                print("Please enter a 5 letter word.")
            continue
        if not guess.isalpha():
            if language_choice == "1":
                print("Lütfen sadece harf kullanınız.")
            else:
                print("Please use letters only.")
            continue
        attempts=attempts+1
        result=check_guess(secret_word,guess)
        display_result(guess, result)
        if guess==secret_word:
            if language_choice=="1":
                print("Tebrikler! Kelimeyi buldunuz.")
            else:
                print("Conguratulations! You gussed the word. ")
            won=True
            break
        if language_choice=="1":
            print("Kalan tahmin hakkınız:", max_attempts - attempts)
        else:
            print("Remaining attempts:", max_attempts - attempts)
    if won==False:
        if language_choice=="1":
            print("Oyun bitti/Doğru kelime: ",secret_word)
        else:
            print("Game over! The correct word was:", secret_word)
