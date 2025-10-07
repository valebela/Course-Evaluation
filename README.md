# Course-Evaluation
# student Grades Summary Tool

![Python](https://img.shields.io/badge/Python-3.6+-blue) ![pandas](https://img.shields.io/badge/pandas-required-brightgreen)

A simple Python script to collect student data and summarize grades by course. Enter student names, courses, and grades, then calculate the average, minimum, and maximum grades for a chosen course.

## Features

* Collect multiple student entries until `done` is typed.
* Validates grade input to ensure numeric values.
* Stores data in a `pandas.DataFrame`.
* Displays all student data in a table.
* Calculates average, minimum, and maximum grades for a specific course (case-insensitive).

## Requirements

* Python 3.6 or higher
* Install `pandas` in library

1. Run the script:

```bash
python student_grades.py
```

2. Enter student information when prompted:

   * Student name
   * Course name
   * Final grade (numeric)

3. Repeat for additional students. Type `done` to finish.

4. The script will display a table of all entered data.

5. Enter a course name to calculate the average, minimum, and maximum grades.

## Example

```
Enter student's name (or 'done' to finish): Alice
Enter course: Math
Enter final grade: 92

Enter student's name (or 'done' to finish): Bob
Enter course: Math
Enter final grade: 85

Enter student's name (or 'done' to finish): done
DataFrame created:
 Name Course  Grade
Alice   Math   92.0
  Bob   Math   85.0

Enter a course to calculate the average grade: Math
The average grade for Math is: 88.50
The minimum grade for Math is: 85.00
The maximum grade for Math is: 92.00
```

## Notes

* Course name matching is case-insensitive.
* Non-numeric grades will prompt re-entry.
* If no data is entered, the script will notify the user and terminate.

## Contributing

Contributions and improvements are welcome! Please fork the repository and submit a pull request.

---
Thank you for reading!
