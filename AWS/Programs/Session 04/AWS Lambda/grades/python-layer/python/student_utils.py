def calculate_percentage(marks):
    total = sum(marks.values())
    subjects = len(marks)

    if subjects == 0:
        return 0

    return round(total / subjects, 2)


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"


# to zip it
# zip -r student-utils-layer.zip python