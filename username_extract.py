def extract_username(s):
    username = ""
    for char in s:
        if char == "@":
            break
        username += char
    return username

s=input("Enter your email address: ")
print("Your username is:", extract_username(s))
