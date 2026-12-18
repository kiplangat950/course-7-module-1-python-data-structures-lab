def format_student_data(student):
    """Format a student's details as a readable string."""
    return f"Name: {student['name']}, Major: {student['major']}, GPA: {student['gpa']}"


def display_students(student_list):
    """
    Loop through all students and print each student's details
    using the format_student_data function.
    """
    for student in student_list:
        print(format_student_data(student))
