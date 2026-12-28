
import json
from datetime import datetime, timezone


def lambda_handler(event, context):
    """
    Lambda function that takes student information
    and returns a report card summary.
    """

    print("Event received:", json.dumps(event))

    # Extract student information
    name = event.get("name", "Student")
    marks = event.get("marks", {})

    # Calculate total and percentage
    total = sum(marks.values())
    subjects = len(marks)

    percentage = (
        round(total / subjects, 2)
        if subjects > 0 else 0
    )

    # Determine grade
    if percentage >= 90:
        grade = "A+"
    elif percentage >= 75:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

    # Prepare report card
    result = {
        "student": name,
        "subjects": marks,
        "total_marks": total,
        "percentage": percentage,
        "grade": grade,
        "generated_at": datetime.now(timezone.utc).strftime(
            "%Y-%m-%d %H:%M:%S UTC"
        )
    }

    print("Result:", json.dumps(result))

    # Return Lambda response
    return {
        "statusCode": 200,
        "body": json.dumps(result)
    }


# to test it

# {
#   "name": "Rohit",
#   "marks": {
#     "Mathematics": 92,
#     "Physics": 85,
#     "Chemistry": 78,
#     "English": 88,
#     "Computer Science": 95
#   }
# }

# to zip it
# zip function.zip students_grade.py

