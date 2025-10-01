import random

    # Python Practice Tasks
    # =====================

    # Rules:
    #     - Everything must be written inside functions.
    #     - The file should run as a script.
    #     - When the script starts, the user must see a menu of numbered scenarios  (1: List order, 2: Pepole with favorite color , .....).
    #     - The user chooses a number, and the program runs the corresponding function.
    #     - Each task should only run when chosen from the menu.
    #     - At ANY stage: if the user enters invalid input, the program must:
    #           * Show an error message
    #           * Display what valid input looks like
    #           * Let the user try again (do not crash or exit)

    # Tasks:

    # 1 - Ask the user to enter 5 numbers.
    #     Store them, then display them in ascending order and descending order.

def displayAscDesc():
    numbers = []
    while len(numbers)<5:
        try:
            num = int(input("Enter number: "))
            numbers.append(num)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    

    # 2 - Write a function that takes two numbers: (length, start).
    #     Generate a sequence of numbers with the given length,
    #     starting from the given start number and increasing by one each time.
    #     Print the result.
def sequence(length, start):
    seq = []
    for i in range(length):
        seq.append(start + i)
    return seq


    # 3 - Keep asking the user for numbers until they type "done".
    #     When finished, print:
    #         * The total of all numbers entered
    #         * The count of valid entries
    #         * The average
    #     If the user enters something invalid, show an error and continue.
def doneFn():
    numbers = []
    while True:
        value = input("Enter a number (or type 'done' to finish): ").strip().lower()
        if value == "done":
            break
        try:
            num = float(value)
            numbers.append(num)
        except ValueError:
            print("invalid!! Please enter a number or done.")
    
    if numbers:
        total = sum(numbers)
        count = len(numbers)
        average = total / count
        print("Total:", total)
        print("Count:", count)
        print("Average:", average)
    else:
        print("No valid numbers entered.")

        
    # 4 - Ask the user to enter a list of numbers.
    #     Remove any duplicates, sort the result, and display it.
def removeDuplicates():
    while True:
        raw = input("Enter numbers separated by spaces: ").strip()
        try:
            nums = list(map(int, raw.split()))
            unique_sorted = sorted(set(nums))
            print(unique_sorted)
            break
        except ValueError:
            print("Invalid input.")
    # 6 - Ask the user to enter a sentence.
    #     Count how many times each word appears in the sentence
    #     and display the result.
def countWords():
    while True:
        sentence = input("Enter sentence: ").strip()
        if not sentence:  
            print("Invalid sentence")
            continue
        words = sentence.split()
        dicti ={}
        for word in words:
            dicti[word] = dicti.get(word, 0) + 1
        for key, value in dicti.items():
	        print(f"{key}: {value}")

    # 7 - Create a small gradebook system:
    #     - The user enters 5 students names and their scores.
    #     - At the end, show:
    #         * The highest score
    #         * The lowest score
    #         * The average score.

def gradeBookSys():
    students = {}
    for i in range(5):
        name = input(f"Enter name for student {i+1}: ").strip()
        while True:
            try:
                score = float(input(f"Enter score for {name}: "))
                students[name] = score
                break
            except ValueError:
                print("Invalid score. Enter a number.")
    scores = list(students.values())
    print("Highest score:", max(scores))
    print("Lowest score:", min(scores))
    print("Average score:", sum(scores)/len(scores))

    # 8 - Write a program that simulates a shopping cart:
    #     - The user can add items with a name and a price.
    #     - The user can remove items by name.
    #     - The user can view all items with their prices.
    #     - At the end, display the total cost.
def cart():
    cart = {}
    while True:
        print("\nShopping Cart Menu:")
        print("1. Add item")
        print("2. Remove item")
        print("3. View items")
        print("4. Get Total and Exit")
        choice = input("Choose: ")
        if choice == "1":
            name = input("Item name: ").strip()
            try:
                price = float(input("Item price: "))
                cart[name] = cart.get(name, 0) + price
            except ValueError:
                print("Invalid price.")
        elif choice == "2":
            name = input("Item name to remove: ").strip()
            if name in cart:
                del cart[name]
                print(f"{name} removed.")
            else:
                print("Item not found.")
        elif choice == "3":
            if not cart:
                print("Cart is empty.")
            else:
                for item, price in cart.items():
                    print(f"{item}: {price}")
        elif choice == "4":
            total = sum(cart.values())
            print("Total cost:", total)
            break
        else:
            print("Invalid choice. Pick 1–4.")

    # 9 - Create a number guessing game:
    #     - The program randomly selects a number between 1 and 20.
    #     - The user keeps guessing until they get it right.
    #     - After each guess, show if the guess was too high or too low.
    #     - When correct, display the number of attempts.
def guess():
    secret = random.randint(1, 20)
    attempts = 0
    while True:
        try:
            guess = int(input("Guess a number between 1 and 20: "))
            if not 1 <= guess <= 20:  
                print("Number must be between 1 and 20.")
                continue
            attempts += 1
            if guess < secret:
                print("Too low.")
            elif guess > secret:
                print("Too high.")
            else:
                print(f"Correct! The number was {secret}. Attempts: {attempts}")
                break
        except ValueError:
            print("Invalid input.")


def app():
    tasks = {
        "1": displayAscDesc,
        "2": sequence,
        "3": doneFn,
        "4": removeDuplicates,
        "6": countWords,
        "7": gradeBookSys,
        "8": cart,
        "9": guess,
    }

    while True:
        print("\nPython Practice Menu")
        print("1: Ascending / Descending order")
        print("2: Generate sequence")
        print("3: Numbers until 'done'")
        print("4: Remove duplicates")
        print("6: Count words in a sentence")
        print("7: Gradebook system")
        print("8: Shopping cart")
        print("9: Guessing game")
        print("0: Exit")

        choice = input("Choose a task: ").strip()
        if choice == "0":
            print("👋 Goodbye!")
            break
        elif choice in tasks:
            tasks[choice]()
        else:
            print("Invalid choice. Please pick from the menu.")

