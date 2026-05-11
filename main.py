from expense_service import *

print("EXPENSE TRACKER")
while True:
    print("1: TO ADD EXPENSE")
    print("2: TO DELETE EXPENSE")
    print("3: TO VIEW ALL EXPENSES")
    print("4: TO CHECK TOTAL EXPENSES")
    print("5: TO EXIT")

    choice=input("ENTER CHOICE: ")
    if (choice=="1"):
        category=input("ENTER CATEGORY: ")
        amount=int(input("ENTER AMOUNT: "))
        date=input("ENTER DATE: ")
        addexpense(category,amount,date)
        
    elif(choice=="2"):
        doc_id=input("ENTER DOC ID TO DELETE: ")
        delete(doc_id)
        
    elif (choice=="3"):
        view()
        
        
    elif (choice=="4"):
        total()

    else:
        print("EXITED")
        break