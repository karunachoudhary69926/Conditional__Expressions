# Write a program to take marks of 4 subjects from the user.
# Assume that the maximum marks that can be obtained by a student in each subject is 100.

marks1 = int(input("enter marks for subject 1:"))
marks2 = int(input("enter marks for subject 2:"))
marks3 = int(input("enter marks for subject 3:"))
marks4 = int(input("enter marks for subject 4:"))
total_percentage = (marks1 + marks2 + marks3 + marks4)/4 # or (devide by 400 & *100)

if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33 and marks4>=33):
    print("you have passed the exam:",total_percentage,"%")

else:
    print("you have failed the exam:",total_percentage,"%")