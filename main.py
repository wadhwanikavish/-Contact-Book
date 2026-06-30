import json,os
FILE="contacts.json"

def load():
    if os.path.exists(FILE):
        with open(FILE) as f: return json.load(f)
    return {}

def save(data):
    with open(FILE,"w") as f: json.dump(data,f,indent=2)

contacts=load()
while True:
    print("\n1.Add 2.Search 3.Delete 4.List 5.Exit")
    ch=input("Choice: ")
    if ch=="1":
        n=input("Name: "); p=input("Phone: ")
        contacts[n]=p; save(contacts)
    elif ch=="2":
        n=input("Name: "); print(contacts.get(n,"Not found"))
    elif ch=="3":
        n=input("Name: ")
        contacts.pop(n,None); save(contacts)
    elif ch=="4":
        for k,v in contacts.items(): print(k,":",v)
    elif ch=="5":
        break
