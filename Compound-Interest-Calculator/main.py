# Python compound interest calculator

print("==== Compound Interest Calculator====")

while True:
    
    principal = float(input("Enter principal amount: "))
    rate_of_interest = float(input("Enter rate of interest: "))
    time = int(input("Enter time (in years): "))
    type_of_interest = input("What is the type of compound interest (Annual/Semi-Annual/Quarterly/Monthly): ")
    n = 0
    
    final_amount = principal*(1+(rate_of_interest/100*n))**(n*time)
    compound_interest = final_amount - principal


    if type_of_interest == "Annual":
            n = 1
            print("Your final amount is:",round(final_amount))
            print(f"Your {type_of_interest} compound interest is : {compound_interest}")

    elif type_of_interest == "Semi-Annual":
            n = 2
            print("Your final amount is:",round(final_amount))
            print(f"Your {type_of_interest} compound interest is : {compound_interest}")

    elif type_of_interest == "Quarterly":
            n = 4
            print("Your final amount is:",round(final_amount))
            print(f"Your {type_of_interest} compound interest is : {compound_interest}")

    elif type_of_interest == "Monthly":
            n = 12
            print("Your final amount is:",round(final_amount))
            print(f"Your {type_of_interest} compound interest is : {compound_interest}")
    choice = input("Do you want to calculate again(Y/N):").lower()

    if choice == "n":
           print("Thank you for using the calculator!")
           break
    else:
           print("Invalid response!")


