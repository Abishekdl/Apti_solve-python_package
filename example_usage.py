from aptisolve.numerical_aptitude import percentages, simple_interest, compound_interest

def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def display_menu():
    print("\n=== Numerical Aptitude Calculator ===")
    print("1. Calculate Percentage")
    print("2. Simple Interest")
    print("3. Compound Interest")
    print("4. Exit")
    return input("Choose an option (1-4): ")

while True:
    choice = display_menu()
    
    if choice == '1':
        print("\n=== Percentage Calculator ===")
        part = get_float_input("Enter the part value: ")
        whole = get_float_input("Enter the whole value: ")
        result = percentages.calculate_percentage(part, whole)
        print("\nResult:")
        print(f"Answer: {result['answer']}%")
        print("Steps:")
        for step in result['steps']:
            print(f"- {step}")
            
    elif choice == '2':
        print("\n=== Simple Interest Calculator ===")
        principal = get_float_input("Enter principal amount: ")
        rate = get_float_input("Enter interest rate (%): ")
        time = get_float_input("Enter time (years): ")
        result = simple_interest.calculate_simple_interest(principal, rate, time)
        print("\nResult:")
        print(f"Final Amount: ${result['answer']}")
        print(f"Interest Earned: ${result['interest']}")
        print("Steps:")
        for step in result['steps']:
            print(f"- {step}")
            
    elif choice == '3':
        print("\n=== Compound Interest Calculator ===")
        principal = get_float_input("Enter principal amount: ")
        rate = get_float_input("Enter annual interest rate (%): ")
        time = get_float_input("Enter time (years): ")
        n = int(input("Enter number of times interest is compounded per year (e.g., 1, 2, 4, 12): "))
        result = compound_interest.calculate_compound_interest(principal, rate, time, n)
        print("\nResult:")
        print(f"Final Amount: ${result['answer']}")
        print(f"Interest Earned: ${result['interest']}")
        print("Steps:")
        for step in result['steps']:
            print(f"- {step}")
            
    elif choice == '4':
        print("Thank you for using the calculator!")
        break
        
    else:
        print("Invalid option! Please choose 1-4.")
    
    input("\nPress Enter to continue...")


