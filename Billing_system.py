while True:
    Name=input("Enter your name: ")
    Total=0
    while True:
        print("Enter the Quantity name and price : ")
        Quantity=input("Enter the Quantity: ")
        Price=input("Enter the price: ")
        Total=Total+(int(Quantity)*int(Price))
        more=input("Do you want to add more items? (yes/no): ")
        if more=="no":
            break
    print("Name of The Customer: ",Name)
    print("Total Amount: ",Total)
    another=input("Do you want to process another customer? (yes/no): ")
    if another=="no":
        break    
