"""
=========================================
Charts Module
=========================================

This module creates charts for the Student
Result Management System.
"""

import csv
import os
import matplotlib.pyplot as plt

FILE_NAME = "students.csv"


def show_percentage_chart():
    """
    Display a bar chart of student percentages.
    """

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    names = []
    percentages = []

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            # Skip header
            if row[0] == "Roll":
                continue

            # Skip students with no marks
            if row[8] == "":
                continue

            names.append(row[1])
            percentages.append(float(row[8]))

    if len(names) == 0:
        print("No student marks available.")
        return

    plt.figure(figsize=(8,5))

    plt.bar(names, percentages)

    plt.title("Student Percentage")

    plt.xlabel("Students")

    plt.ylabel("Percentage")

    plt.ylim(0,100)

    plt.grid(axis="y")

    plt.show()

def piechart():
    import csv
    import os
    import matplotlib.pyplot as plt

    FILE_NAME = "students.csv"

def show_result_pie_chart():

    passed = 0
    failed = 0

    import csv
    import os
    import matplotlib.pyplot as plt

    FILE_NAME = "students.csv"

    if not os.path.exists(FILE_NAME):
        print("Database not found.")
        return

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == "Roll":
                continue

            if row[9] == "":
                continue

            if row[9] == "F":
                failed += 1
            else:
                passed += 1

    plt.figure(figsize=(6,6))

    plt.pie(
        [passed, failed],
        labels=["Pass", "Fail"],
        autopct="%1.1f%%"
    )

    plt.title("Pass vs Fail")

    plt.show()