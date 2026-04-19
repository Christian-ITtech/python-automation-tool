# TO-DO import math
import math
continue_program = True
while continue_program is True:
    number = int(input("Please enter a whole number: "))
    
    print("The number you enter is:", number)

# TO-DO Determine if number is even or odd
    if number % 2 == 0:
        print(number, "is an even number.")
    else:
        print(number, "is an odd number.")

# TO-DO Determine if number has perfect square root
    square_root = math.sqrt(number)
    if int(square_root) == square_root:
        print(number, "has a perfect square root.")
    else:
        print(number, "does not have a perfect square root.")

# TO-DO Determine all factors of number
    factors_list = [1]
    for i in range(2, number):
        if number % i == 0:
            factors_list.append(i)
    factors_list.append(number)
    print("the factors of", number, "are:", factors_list)
    
    answer = input("Would you like to enter another number? (Y/N): ")
    if answer.lower() == "n":
        continue_program = False
        print("Thank you for playing")