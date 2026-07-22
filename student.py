"""
=====================================
Student Functions
=====================================

This file contains all functions related
to student management.
"""

import csv
import os


FILE_NAME = "students.csv"


def add_student():

    print("\n------ Add Student ------")

    roll = input("Enter Roll Number : ")
    name = input("Enter Name : ")

    # Check if file exists
    file_exists = os.path.isfile(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        # Write header only once
        if not file_exists or os.path.getsize(FILE_NAME) == 0:

            writer.writerow([
                "Roll",
                "Name",
                "Math",
                "Physics",
                "Chemistry",
                "English",
                "Computer",
                "Total",
                "Percentage",
                "Grade"
            ])

        writer.writerow([
            roll,
            name,
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            ""
        ])

    print("\nStudent Added Successfully!")


def view_students():


    print("\n==================== STUDENT LIST ====================")

    # Check if file exists
    if not os.path.exists(FILE_NAME):
        print("No student records found!")
        return

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        rows = list(reader)

        # Check if only header exists
        if len(rows) <= 1:
            print("No students available.")
            return

        # Print table header
        print(f"{'Roll':<10}{'Name':<20}{'Math':<8}{'Science':<10}{'English':<10}")
        print("-" * 60)

        # Skip the CSV header row
        for row in rows[1:]:

            print(
                f"{row[0]:<10}"
                f"{row[1]:<20}"
                f"{row[2]:<8}"
                f"{row[3]:<10}"
                f"{row[4]:<10}"
            )

        print("-" * 60)


def search_student():

    roll = input("\nEnter Roll Number : ")

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    found = False

    with open(FILE_NAME, "r") as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) > 0 and row[0] == roll:

                print("\nStudent Found")
                print(row)

                found = True
                break

    if not found:
        print("Student not found.")


def update_student():



    print("\n========== UPDATE STUDENT ==========")

    roll = input("Enter Roll Number to update: ")

    # Check if file exists
    if not os.path.exists(FILE_NAME):
        print("No student records found.")
        return

    rows = []

    found = False

    # Read all rows
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)

        for row in reader:

            # Skip empty rows
            if len(row) == 0:
                continue

            # Header row
            if row[0] == "Roll":
                rows.append(row)
                continue

            # Student found
            if row[0] == roll:

                print("\nStudent Found")
                print("Current Name :", row[1])

                new_name = input("Enter New Name : ")

                row[1] = new_name

                found = True

            rows.append(row)

    # Save updated data
    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if found:
        print("\n✅ Student Updated Successfully!")

    else:
        print("\n❌ Roll Number Not Found!")


def delete_student():


    print("\n========== DELETE STUDENT ==========")

    roll = input("Enter Roll Number to delete: ")

    # Check if the file exists
    if not os.path.exists(FILE_NAME):
        print("No student records found.")
        return

    rows = []
    found = False

    # Read all rows
    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            # Skip empty rows
            if len(row) == 0:
                continue

            # Keep the header row
            if row[0] == "Roll":
                rows.append(row)
                continue

            # Skip the student to delete
            if row[0] == roll:
                found = True
                continue

            rows.append(row)

    # Save the remaining rows
    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)
        writer.writerows(rows)

    if found:
        print("\n✅ Student Deleted Successfully!")

    else:
        print("\n❌ Roll Number Not Found!")