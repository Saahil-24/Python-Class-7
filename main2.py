#take a number as an input from the user, check if are odd or even, if it is even, then check if they are divisible by six or not
number=int(input("Please type a positive number."))
if number%2!=0:
    print("Your number is odd.")
else:
    print("Your number is even.")
    if number%6==0:
        print("Your number is divisble by six.")
    else:
        print("Your number is not divisble by six.")