def student_generator(student_list, major):
    """
    Return a generator expression for all students matching a given major.
    """
    return (student for student in student_list if student["major"].lower() == major.lower())
