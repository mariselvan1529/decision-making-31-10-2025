name=input ("enter your name: ")
password=input ("enter your password: ")

if name.isalpha():
    print("valid")
    if password.isdigit():
        print("valid")
    else:
        print("invalid password")
else:
    print("invalid name")
       
