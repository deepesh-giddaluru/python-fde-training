import requests
import json
from pathlib import Path

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    students = response.json()

    output_file = Path("students.json")

    output_file.write_text(
        json.dumps(students, indent=4),
        encoding="utf-8"
    )

    print("Student data downloaded successfully!")
    print("Total records:", len(students))
    print("Saved file:", output_file)

    for student in students:
        print(
            "Name:", student["name"],
            "| Email:", student["email"]
        )

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except (ValueError, OSError) as error:
    print("Data processing error:", error)