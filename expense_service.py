from db import db

def addexpense(category,amount,date):
    data={"category":category,"amount":amount,"date":date}
    db.collection("Expenses").add(data)
    print("Expense Added")

def view():
    docs=db.collection("Expenses").get()

    for doc in docs:
        print(doc.id,doc.to_dict())

def delete(doc_id):
    db.collection("Expenses").document(doc_id).delete()
    print("Deleted successfully")
    

def total():
   sum=0
   docs=db.collection("Expenses").get()
   for doc in docs:
    data=doc.to_dict()
    amount=data["amount"]
    sum+=amount
    
   print("Total: ",sum)
   
