#Personal Expense Tracker using fiel HNDLING CONCEPT
with open("expenses.txt","a")as file:
    total=0
    while True:
        name=input("enter the expenses name:- ")
        file.write("\n")
        file.write(name)
        file.write(" - ")
        amount=input("enter amount of the expenses:- ")
        file.write(amount)
        convert=int(amount)
        total=total+convert
            
        expence=input('type quit to exit:- ')
        if expence == 'quit':
            file.write("\n total expenses:- ")
            file.write(str(total))
            
            break
        print("continue adding")
            

with open("expenses.txt","r")as file:
    content=file.read()
    
    print(content)
