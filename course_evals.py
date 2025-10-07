# Collects student data until 'done' is entered and
# summarizes grades by course

import pandas as pd

#nested list to hold all student data
data = []

#collecting data
while True:
    student = input("Enter student's name (or 'done' to finish): ").strip()
    if student.lower() == "done":
        break

    course = input("\nEnter course: ").strip()
    grade_input = input("Enter final grade: ").strip()

    #checking if grade is a number
    try:
        grade = float(grade_input)
    except ValueError:
        print("That does not look like a number. Please try again!\n")
        continue

    #adding to the list
    data.append([student, course, grade])
    print("\n") 

# checking if data was entered
if not data:
    print("No data entered. Try Again.")
else:
    #DataFrame from nested list
    df = pd.DataFrame(data, columns=["Name", "Course", "Grade"])

    # Displaying
    print("DataFrame created:")
    print(df.to_string(index=False))

    #Asking which course
    course_name = input("Enter a course to calculate the average grade: ").strip()

    #filtering data frame
    selected = df[df["Course"].str.lower() == course_name.lower()]

    if selected.empty:
        print(f"No data found for {course_name}.")
    else:
        avg = selected["Grade"].mean()
        low = selected["Grade"].min()
        high = selected["Grade"].max()

        #results using f-strings
        print(f"The average grade for {course_name} is: {avg:.2f}")
        print(f"The minimum grade for {course_name} is: {low:.2f}")
        print(f"The maximum grade for {course_name} is: {high:.2f}")
