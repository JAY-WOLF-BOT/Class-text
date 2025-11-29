text:

from flask import Flask, request, jsonify

app = Flask(__name__)

# Mock database (in real apps, use SQL/NoSQL)
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78},
    {"name": "Diana", "score": 92}
]

@app.route('/top-students', methods=['GET'])
def get_top_students():
    if not students:
        return jsonify({"message": "No student records found"}), 404

    # Find the highest score
    highest_score = max(student["score"] for student in students)

    # Get all students with that score
    top_students = [s for s in students if s["score"] == highest_score]

    return jsonify({
        "highest_score": highest_score,
        "top_students": top_students
    })

@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()
    name = data.get("name")
    score = data.get("score")

    if not name or score is None:
        return jsonify({"error": "Name and score are required"}), 400

    students.append({"name": name, "score": score})
    return jsonify({"message": f"Student {name} added successfully"}), 201


if __name__ == '__main__':
    app.run(debug=True)