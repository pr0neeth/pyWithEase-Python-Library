def QuizQuestions(question, opt1, opt2, opt3, opt4, correctOption):
    print("Hello User! Welcome to this quiz. Here are some questions. Solve all of them by writing the correct option number (1-4).")
    print(question)
    print("1.", opt1)
    print("2.", opt2)
    print("3.", opt3)
    print("4.", opt4)

    answer = input("Enter the correct option number (1-4): ")

    score = 0

    if answer != int(answer):
        print("Invalid input. Please enter a number between 1 and 4.")

    elif answer == correctOption:
        print("Correct!")
        score += 1

    else:
        print("Incorrect! Try next Question.")

