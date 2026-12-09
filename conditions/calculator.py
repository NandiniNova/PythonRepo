num1 = int(input("Enter First Number: "));
num2 = int(input("Enter Second Number: "));
choice = int(input("Enter your choice: "));
if choice == 1:
    print("The sum is:", num1 + num2);
elif choice == 2:
    print("The Difference is:", num1 - num2);
elif choice == 3:
    print("The product is :", num1 * num2);
elif choice == 4:
    print("The Quotient is:", num1 / num2);
else:
    print("Invalid choice!");

