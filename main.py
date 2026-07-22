"""
=========================================
Student Result Management System
Author : Your Name
Language : Python
=========================================

This is the main file of the project.

It displays the menu and calls different
functions based on the user's choice.
"""

# Import student functions
from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from marks import (
    enter_marks,
    generate_marksheet,
    show_topper,
    show_rankings,
    show_failed_students,
    show_statistics
)
from charts import (
    show_percentage_chart,
    show_result_pie_chart
)



def display_menu():
    """
    Displays the main menu.
    """

    print("\n" + "=" * 50)
    print("      STUDENT RESULT MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Enter Marks")
    print("7. Generate Marksheet")
    print("8. Show Topper")
    print("9. Show Rankings")
    print("10. Show Failed Students")
    print("11. Show Class Statistics")
    print("12. Show Percentage Chart")
    print("13. Show Pass/Fail Pie Chart")
    print("14. Exit")

def main():
    """
    Main program loop.
    """

    while True:

        display_menu()

        choice = input("Enter your choice : ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            enter_marks()

        elif choice == "7":
            generate_marksheet()

        elif choice == "8":
            show_topper()
        elif choice == "9":
            show_rankings()

        elif choice == "10":
            show_failed_students
        
        elif choice == "11":
            show_statistics()
        
        elif choice == "12":
            show_percentage_chart()

        elif choice == "13":
            show_result_pie_chart()

        elif choice == "14":
            print("\nThank you for using Student Result Management System.")
            break

        else:
            print("\nInvalid Choice!")

# Start the program
if __name__ == "__main__":
    main()