temperature=int(input("Enter a temperature:"))

if temperature >=35:
    print("The temperature is hot")
elif 25 <= temperature <35:
    print("The temperature is warm")
elif 15 <= temperature <25:
    print("The temperature is cool")
else:
    print("The temperature is cold")
