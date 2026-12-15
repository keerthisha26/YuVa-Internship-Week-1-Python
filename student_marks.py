
# Student Marks Calculator

tamil = int(input("Enter Tamil marks: "))
english = int(input("Enter English marks: "))
maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
social = int(input("Enter Social marks: "))

total = tamil + english + maths + science + social

percentage = (total / 500) * 100

print("\nTotal Marks:", total)
print("Percentage:", percentage, "%")

if percentage >= 90:
    print("Grade: A")

elif percentage >= 80:
    print("Grade: B")

elif percentage >= 70:
    print("Grade: C")

elif percentage >= 50:
    print("Grade: D")

else:
    print("Grade: Fail")
