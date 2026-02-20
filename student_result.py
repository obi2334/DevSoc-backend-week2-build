# Student Result Processor

# ----- FUNCTION -----
def calculate_result(score):
    # determine grade using conditions
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 45:
        grade = "D"
    elif score >= 40:
        grade = "E"
    else:
        grade = "F"

    # determine pass or fail
    if score >= 50:
        status = "PASS"
    else:
        status = "FAIL"

    return grade, status


# ----- LOOP -----
while True:
    print("\n Welcome to Eman Student Result Processor ")

    # input
    name = input("Enter student name: ")
    
    # if name is numeric, prompt user to enter a valid name
    if name.isnumeric():
        print("Invalid input! Please enter a name.")
        print("enter a valid name")
    else:
        # Name is valid, exit the loop
        break

# This only runs AFTER a valid name is entered
score = float(input("Enter score: "))

grade, status = calculate_result(score)

# output
print("\nResult")
print("Name:", name)
print("Score:", score)
print("Grade:", grade)
print("Status:", status)


# if score is 100, congratulate the student
if score == 100:
    print("Congratulations! You scored a perfect 100!")

# ask user if they want to continue
again = input("\nProcess another student? (yes/no): ").lower()

if again != "yes":
    print("Program ended.")