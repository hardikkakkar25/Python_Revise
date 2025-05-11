a = int(input("Enter a number\n"))

match a:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case _:
        print("No Match Found")