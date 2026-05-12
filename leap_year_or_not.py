num = int(input("Enter the Year\n"))
if num % 4 == 0 :
    if num%100 != 0 :
        if num%400 == 0 :
            print(f"the year {num} is a leap year")
        else :
            print(f"The year {num} is not a leap year")
    else :
        print(f"The year {num} is not a leap year")
else:
    print(f"{num} is not a leap year")

