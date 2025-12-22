while True:
    n1=input("Enter a number: ")
    n2=input("Enter another number: ")

    print("Select operation.")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")

    choice=input("Enter choice(1/2/3/4/5): ")

    if choice in ('1','2','3','4'):
        if choice == '1':
            print(n1,"+",n2,"=", float(n1)+float(n2))

        elif choice == '2':
            print(n1,"-",n2,"=", float(n1)-float(n2))

        elif choice == '3':
            print(n1,"*",n2,"=", float(n1)*float(n2))

        elif choice == '4':
            print(n1,"/",n2,"=", float(n1)/float(n2))
    
    elif choice == '5':
        print("Exiting the calculator. Goodbye!")
        break
    else:
        print("Invalid Input")

