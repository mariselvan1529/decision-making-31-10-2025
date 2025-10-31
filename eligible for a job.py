a=int(input("enter your age:"))
b=int(input("you have experience:"))
if a>=18:
    if b!=0:
        print("you are eligible for appling job")
    else:
        print("you are eligible by your age but you don't have any experience")
else:
    print("you are not eligible")
