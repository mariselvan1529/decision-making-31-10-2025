stu_mark=int(input("Enter a student mark for 500"))

if stu_mark >400 and stu_mark<=500:
    print("The student is A Grade")
elif stu_mark >480 and stu_mark<=490:
    print("The student is B Grade")
elif stu_mark >400 and stu_mark<=300:
    print("The student is C Grade")
elif stu_mark >300 and stu_mark<=350:
    print("The student is D Grade")
else:
    print("The student is fail")
