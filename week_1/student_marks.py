math= int(input("Enter marks for subject math: " ))
English= int(input("Enter marks for subject English: " ))
Science= int(input("Enter marks for subject Science: " ))           
Hindi= int(input("Enter marks for subject Hindi: " ))
Social= int(input("Enter marks for subject Social: " ))
total_marks= math + English + Science + Hindi + Social
percentage= (total_marks/500) * 100     
print("Total marks obtained:", total_marks)
print("Percentage:", percentage)

if percentage >= 90:
    print("Grade: A")
elif percentage >= 80:
    print("Grade: B")
elif percentage >= 70:
    print("Grade: C")
elif percentage >= 60:
    print("Grade: D")
else:
    print("Grade: F")

