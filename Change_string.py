def change_string(s):
    new_string="X" + s[1:]
    print("Inside function:", new_string)

s=input("Enter a string:")
print("before function call string is :",s)

change_string(s)
print("after function call string is :",s)