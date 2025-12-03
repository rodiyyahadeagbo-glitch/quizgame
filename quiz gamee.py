
questions = ("What is the unit of electric current: ",
             "What is the atomic number of Carbon: ",
             "What is the function of white blood cells: ",
            "Choose the grammatically correct sentence: ",
            "What is the pH of a neutral substance: ",
            "Which is the longest river in the world: ",
            "What is demand: ",
            "Who was the first president of Nigeria: ",
            "World war II ended: ",
            "Who wrote things fall part: ")


options = (("A. volt", "B. Ampere", "C. Watt", "D. Ohm"),
           ("A. 6", "B. 12", "C. 8", "D. 4"),
           ("A. Carry oxygen", "B. Fight infections", "C. Cot blood", "D. Store Nutrients"),
           ("A. He don't know nothing", "B. He doesn't know anything", "C. He not know nothing", "D. He don't know anything"),
           ("A. 0", "B. 7", "C. 14", "D. 3"),
           ("A. Amazon", "B. Nile", "C. Mississippi", "D. Yangtze"),
           ("A. The total money in the market", "B. The quantity of a good consumers are willing to buy at a given price", "C. The money producers want", "D. The number of sellers"),
           ("A. Nnamdi Azikiwe", "B. Tafawa Balewa", "C. Obafemi Awolowo", "D. Yakubu Gowon"),
           ("A. 1939", "B. 1942", "C. 1945", "D. 1950"),
           ("A. Wole Soyinka", "B. Chinua Achebe", "C. Chimamanda Ngozi Adichie", "D. Nyugi wa Thiong'o"))

guesses = []
answer = ("B", "A", "B", "B", "B", "C", "B", "A", "C", "B")
score = 0
question_num = 0

for question in questions:
    print("-------------------------------------------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
        
    if guess == answer[question_num]:
        score += 1
        print("Correct!")

    else:
         print('Incorrect!')
         print(f"{answer[question_num]} is the correct answer!")


    question_num += 1

print("============================")
print("           RESULTS          ")
print("============================")

for answer in answer:
    print(answer, end=" ")
print()

print("guesses: ", end="")

for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")

#i need to push this into git!