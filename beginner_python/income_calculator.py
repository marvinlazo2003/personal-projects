def income_calculator():
    print("Welcome to the paycheck calculator! Where you are able to calculate how much you pay in federal taxes!")
    gross_income = input(float("How much money you make in a week?: "))
    print("Your weekly gross income is, ", gross_income)
    annual_income = gross_income * 52
    if annual_income <= 12800:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.9) / 52 )
    elif annual_income > 12800 and annual_income <= 52025:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.88) / 52 )
    elif annual_income > 52025 and annual_income <= 109125:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.78) / 52 )
    elif annual_income > 109125 and annual_income <= 208325:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.76) / 52 )
    elif annual_income > 208325 and annual_income <= 264550:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.68) / 52 )
    elif annual_income > 264550 and annual_income <= 661375:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.65) / 52 )
    elif annual_income > 661375:
        print ("Not including state and local taxes, your paycheck after federal taxes will be: ", (annual_income*.63) / 52 )