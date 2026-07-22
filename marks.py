"""
=========================================
Marks Management Module
=========================================

This file handles:
1. Enter Marks
2. Calculate Total
3. Calculate Percentage
4. Assign Grade
5. Generate Marksheet
"""

import csv
import os

FILE_NAME = "students.csv"


def calculate_grade(percentage):
    """
    Returns grade according to percentage.
    """

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 50:
        return "D"

    else:
        return "F"


def enter_marks():


    roll = input("\nEnter Roll Number: ")

    if not os.path.exists(FILE_NAME):
        print("Student database not found.")
        return

    rows = []
    found = False

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) == 0:
                continue

            # Keep header
            if row[0] == "Roll":
                rows.append(row)
                continue

            # Student found
            if row[0] == roll:

                found = True

                print(f"\nEntering marks for {row[1]}")

                while True:
                    math = int(input("Math: "))

                    if 0 <= math <= 100:
                        break

                    print("❌ Marks should be between 0 and 100.")
                while True:
                    physics = int(input("Physics: "))

                    if 0 <= physics <= 100:
                        break

                    print("❌ Marks should be between 0 and 100.")
                while True:
                    chemistry = int(input("Chemistry: "))

                    if 0 <= chemistry <= 100:
                        break

                    print("❌ Marks should be between 0 and 100.")
                while True:
                    english = int(input("English: "))

                    if 0 <= english <= 100:
                        break

                    print("❌ Marks should be between 0 and 100.")
                while True:
                    computer = int(input("Computer: "))

                    if 0 <= computer <= 100:
                        break

                    print("❌ Marks should be between 0 and 100.")

                total = math + physics + chemistry + english + computer

                percentage = total / 5

                grade = calculate_grade(percentage)

                row[2] = math
                row[3] = physics
                row[4] = chemistry
                row[5] = english
                row[6] = computer
                row[7] = total
                row[8] = round(percentage, 2)
                row[9] = grade

            rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if found:
        print("\n✅ Marks Saved Successfully!")

    else:
        print("\n❌ Student Not Found!")

def generate_marksheet():

    roll = input("\nEnter Roll Number: ")

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    found = False

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            # Skip header
            if row[0] == "Roll":
                continue

            if row[0] == roll:

                found = True

                print("\n")
                print("=" * 50)
                print("          STUDENT MARKSHEET")
                print("=" * 50)

                print(f"Roll Number : {row[0]}")
                print(f"Name        : {row[1]}")

                print("-" * 50)

                print(f"Mathematics : {row[2]}")
                print(f"Physics     : {row[3]}")
                print(f"Chemistry   : {row[4]}")
                print(f"English     : {row[5]}")
                print(f"Computer    : {row[6]}")

                print("-" * 50)

                print(f"Total       : {row[7]}")
                print(f"Percentage  : {row[8]} %")
                print(f"Grade       : {row[9]}")

                # Pass / Fail
                if row[9] == "F":
                    result = "FAIL"
                else:
                    result = "PASS"

                print(f"Result      : {result}")

                print("=" * 50)

                break

    if not found:
        print("\nStudent Not Found!")

def show_topper():

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    topper = None
    highest = -1

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == "Roll":
                continue

            if row[8] == "":
                continue

            percentage = float(row[8])

            if percentage > highest:
                highest = percentage
                topper = row

    if topper:

        print("\n")
        print("=" * 50)
        print("              CLASS TOPPER")
        print("=" * 50)

        print(f"Roll Number : {topper[0]}")
        print(f"Name        : {topper[1]}")
        print(f"Percentage  : {topper[8]} %")
        print(f"Grade       : {topper[9]}")

        print("=" * 50)

    else:
        print("No marks entered yet.")
def show_rankings():
    """
    Display all students ranked by percentage.
    """

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    students = []

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            # Skip header
            if row[0] == "Roll":
                continue

            # Skip students without marks
            if row[8] == "":
                continue

            students.append(row)

    if len(students) == 0:
        print("No student marks found.")
        return

    # Sort students by percentage (highest first)
    students.sort(key=lambda x: float(x[8]), reverse=True)

    print("\n" + "=" * 70)
    print("                  CLASS RANKINGS")
    print("=" * 70)

    print(f"{'Rank':<8}{'Roll':<10}{'Name':<20}{'Percentage':<15}{'Grade'}")
    print("-" * 70)

    rank = 1

    for student in students:

        print(
            f"{rank:<8}"
            f"{student[0]:<10}"
            f"{student[1]:<20}"
            f"{student[8]:<15}"
            f"{student[9]}"
        )

        rank += 1

    print("=" * 70)

def show_failed_students():
    """
    Display all students who have failed.
    """

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    found = False

    print("\n" + "=" * 60)
    print("              FAILED STUDENTS")
    print("=" * 60)

    print(f"{'Roll':<10}{'Name':<20}{'Grade'}")
    print("-" * 60)

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == "Roll":
                continue

            if row[9] == "F":

                found = True

                print(f"{row[0]:<10}{row[1]:<20}{row[9]}")

    if not found:
        print("No failed students found.")

    print("=" * 60)

def show_statistics():
    """
    Display class statistics.
    """

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    total_students = 0
    passed = 0
    failed = 0
    total_percentage = 0

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            # Skip header
            if row[0] == "Roll":
                continue

            # Skip students without marks
            if row[8] == "":
                continue

            total_students += 1
            total_percentage += float(row[8])

            if row[9] == "F":
                failed += 1
            else:
                passed += 1

    if total_students == 0:
        print("No student data available.")
        return

    average = total_percentage / total_students

    print("\n" + "=" * 50)
    print("           CLASS STATISTICS")
    print("=" * 50)

    print(f"Total Students  : {total_students}")
    print(f"Passed Students : {passed}")
    print(f"Failed Students : {failed}")
    print(f"Class Average   : {average:.2f}%")

    print("=" * 50)