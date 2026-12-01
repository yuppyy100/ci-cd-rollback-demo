
from flask import Flask, render_template_string, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "student-course-planner-demo-key"

VERSION = "1.0"

# Available university courses
COURSES = [
    {
        "id": 1,
        "name": "Web Development",
        "code": "CSC 3101",
        "credits": 3,
        "description": "Learn how to build modern websites."
    },
    {
        "id": 2,
        "name": "Database Systems",
        "code": "CSC 3202",
        "credits": 3,
        "description": "Learn how to store and manage data."
    },
    {
        "id": 3,
        "name": "Artificial Intelligence",
        "code": "CSC 3303",
        "credits": 4,
        "description": "Explore intelligent computer systems."
    },
    {
        "id": 4,
        "name": "Computer Networks",
        "code": "CSC 3404",
        "credits": 3,
        "description": "Understand how computers communicate."
    },
    {
        "id": 5,
        "name": "Software Testing",
        "code": "CSC 3505",
        "credits": 2,
        "description": "Learn how to test software quality."
    }
]

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Course Planner</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f4f6fb;
            color: #1e293b;
        }

        header {
            background: #172554;
            color: white;
            padding: 22px 8%;
        }

        header h1 {
            margin: 0;
            font-size: 25px;
        }

        header p {
            margin-bottom: 0;
            color: #cbd5e1;
        }

        .container {
            max-width: 1100px;
            margin: 35px auto;
            padding: 0 20px;
        }

        .summary {
            background: white;
            border-radius: 12px;
            padding: 22px;
            margin-bottom: 30px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 8px #0000000d;
        }

        .summary h2 {
            margin: 0 0 5px;
            color: #172554;
        }

        .credits {
            font-size: 30px;
            font-weight: bold;
            color: #2563eb;
        }

        .courses {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 18px;
        }

        .course {
            background: white;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 2px 8px #0000000d;
        }

        .course h3 {
            margin-top: 0;
            color: #172554;
        }

        .course p {
            color: #64748b;
            line-height: 1.5;
        }

        .code {
            font-size: 13px;
            color: #2563eb;
            font-weight: bold;
        }

        button {
            border: none;
            border-radius: 7px;
            padding: 11px 16px;
            cursor: pointer;
            font-weight: bold;
            background: #2563eb;
            color: white;
        }

        button:hover {
            background: #1d4ed8;
        }

        button.remove {
            background: #dc2626;
        }

        .registered {
            background: #eff6ff;
            border-radius: 10px;
            padding: 20px;
            margin-top: 30px;
        }

        .registered li {
            margin: 12px 0;
        }

        .version {
            text-align: center;
            color: #64748b;
            margin-top: 35px;
            font-size: 13px;
        }
    </style>
</head>

<body>

<header>
    <h1>Student Course Planner</h1>
    <p>Manage your university courses and academic credits.</p>
</header>

<div class="container">

    <div class="summary">
        <div>
            <h2>My Academic Dashboard</h2>
            <p>Your current course registration summary.</p>
        </div>

        <div>
            <div class="credits">{{ total_credits }}</div>
            <strong>Total Credits</strong>
        </div>
    </div>

    <h2>Available Courses</h2>

    <div class="courses">
        {% for course in courses %}
        <div class="course">
            <span class="code">{{ course.code }}</span>
            <h3>{{ course.name }}</h3>
            <p>{{ course.description }}</p>
            <p><strong>{{ course.credits }} Credits</strong></p>

            {% if course.id in selected %}
                <button disabled>Already Added</button>
            {% else %}
                <form action="/add/{{ course.id }}" method="POST">
                    <button type="submit">Add Course</button>
                </form>
            {% endif %}
        </div>
        {% endfor %}
    </div>

    <div class="registered">
        <h2>My Registered Courses</h2>

        {% if selected_courses %}
            <ul>
            {% for course in selected_courses %}
                <li>
                    <strong>{{ course.name }}</strong>
                    ({{ course.credits }} credits)

                    <form action="/remove/{{ course.id }}"
                          method="POST"
                          style="display:inline;">
                        <button class="remove" type="submit">
                            Remove
                        </button>
                    </form>
                </li>
            {% endfor %}
            </ul>
        {% else %}
            <p>You have not registered for any courses yet.</p>
        {% endif %}
    </div>

    <div class="version">
        Application Version {{ version }} | Status: Operational
    </div>

</div>
</body>
</html>
"""


@app.route("/")
def home():
    raise RuntimeError("Simulated deployment failure!")

    selected = session.get("selected", [])

    selected_courses = [
        course for course in COURSES
        if course["id"] in selected
    ]

    total_credits = sum(
        course["credits"] for course in selected_courses
    )

    return render_template_string(
        HTML,
        courses=COURSES,
        selected=selected,
        selected_courses=selected_courses,
        total_credits=total_credits,
        version=VERSION
    )


@app.route("/add/<int:course_id>", methods=["POST"])
def add_course(course_id):
    selected = session.get("selected", [])

    if any(course["id"] == course_id for course in COURSES):
        if course_id not in selected:
            selected.append(course_id)

    session["selected"] = selected

    return redirect(url_for("home"))


@app.route("/remove/<int:course_id>", methods=["POST"])
def remove_course(course_id):
    selected = session.get("selected", [])

    if course_id in selected:
        selected.remove(course_id)

    session["selected"] = selected

    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "version": VERSION
    }, 200


if __name__ == "__main__":
    import os

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
