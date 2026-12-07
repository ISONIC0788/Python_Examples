import random 

#display game rules 

print("Welecome to Rock-paper-Scissors!\n")
print("Winning Rules:")
print("Rock vs Paper -> Paper wins ")
print("Rock vs Scissors -> Rock win")
print("Paper vs Scissors -> Scissors wins\n")

choices = ["Rock" , "Paper" , "Scissors"]

while true :
    print ("Choose an option:")
    print ("1 - Rock")
    print ("2 - Paper")
    print ("3 - Scissors")
    # validate user input 
    try: 
        choices = int(input("Enter your choice "))
    except ValueError:
        print("Please enter a valid number .\n ")
        continue 
    while choice < 1 or choice > 3:
        choice = int (input ("Please enter a valid choice (1 - 3 ):"))

        user_choice = choices[choice - 1]
        print("\n User choice is:", user_choice)
        print("Now it 's  Computer's turn...")
    #computer choice 
    comp_choice = random.randint(1 , 3 )
    comp_choice = choice[comp_choice -1 ]

    print("Computer choice is: " , comp_choice)

    print (user_choice , "vs" , comp_choice)

    if choice == comp_choice :
        print("<== It's a Tie  ==>")
    elif (choice == 1 and comp_choice == 3 ) or (choice == 2 and comp_choice == 1) or (choice== 3 and comp_choice == 2 ):
        print("<== Users wins ==>")
        else:
            print("<== Computer wins  ==>")
        while True :
            ans = input("\nDo your want to play want to play again? (Y/N):").lower()
             if ans in ['y' , 'n']
                break 
                print("Please enter Y or N .")
             if ans == 'n'
                break 
            print()
    print("\n Thanks for playing!")
