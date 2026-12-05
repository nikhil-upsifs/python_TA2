def add_entry(key,value):
    dict[key]=value

def reassign_dict(d):
    d={"name":"Rahul","age":20,"City":"Banglore"}
    print("Inside function:",d)

dict={
    "name":"nikhil",
    "age":18,
    "City":"Patna"
}
print("Before adding new entry:",dict)

key=input("Enter the key you want to add:")
value=input("Enter the value you want to add:")

add_entry(key,value)
print("After adding new entry:",dict)

reassign_dict(dict)
print("After reassign function call:",dict)