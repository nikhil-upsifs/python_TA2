s= input("Enter a string:")
s=s.lower()
i=0
j= len(s)-1
while i<j:
    if s[i] != s[j]:
        print("The string is not a palindrome")
        break
    i+=1
    j-=1
else:
    print("The string is a palindrome")