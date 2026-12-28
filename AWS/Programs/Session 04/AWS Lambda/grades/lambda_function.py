import json
from student_utils import calculate_percentage, calculate_grade


def lambda_handler(event, context):

    name = event.get("name", "Student")
    marks = event.get("marks", {})

    percentage = calculate_percentage(marks)
    grade = calculate_grade(percentage)

    result = {
        "student": name,
        "percentage": percentage,
        "grade": grade
    }

    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }