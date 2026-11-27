import json

def load_contacts():
    try:
        with open('contacts.json','r') as f:
            loaded = json.load(f)
    except(FileNotFoundError , json.JSONDecodeError):
        print('No saved contacts yet')
        loaded=[] 
    return loaded  

def save_contacts(contact):
    with open('contacts.json','w') as f:
        json.dump(contact,f)        
            
def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter contact phone number: ")
    contact ={"name" : name , "phone" : phone }
    return contact

def display_contacts(contacts):
    if not contacts:
        print("No contacts to display.")
        return
    else:
        print("Contacts : ")
        for contact in contacts:
            print(f"Name: {contact['name']} , Phone: {contact['phone']}")

def search_contact(contacts):
    search = input("Enter contact name or phone number to search: ").strip()
    for contact in contacts:
        if search.lower() in contact['name'].lower() or search in contact['phone']:
            print(f"Name: {contact['name']} , Phone: {contact['phone']}")
            break
    else:
        print('unknown contact')        

def delete_contact(del_item , contacts):
    for index , contact in enumerate(contacts) :
        if del_item.lower() == contact['name'].lower() or del_item == contact['phone']:
            print(f"Name : {contact['name']} , Phone : {contact['phone']} is deleted")
            contacts.pop(index)
            return True    
    else:
        print('unknown contact')  
        return False

def status_num():
    while True :
        try :
            status =int(input('please Enter (1 for add , 2 to display , 3 for search , 4 for delete and 0 to Exit) : '))
            break
        except ValueError:
            print('please enter a valid integer number')  
    return status          


contacts=load_contacts()
status = 1
while(status != 0 ):
    status = status_num()
    if(status == 1 ):
        contacts.append(add_contact())
        save_contacts(contacts)
    elif(status == 2 ):
        display_contacts(contacts)
    elif(status == 3 ):
        search_contact(contacts)   
    elif(status == 4 ):
        del_item = input("Enter contact name or phone number to delete : ").strip() 
        is_deleted = delete_contact(del_item , contacts) 
        if(is_deleted):
            save_contacts(contacts)   
    elif(status > 4 or status < 0):
        print('please Enter number between 0 to 4')     
else:
    print('you are out of content book')        


                  