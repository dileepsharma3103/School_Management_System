# School_Management_System


A school records app built with **Python** and **Streamlit**. Register students and teachers, organise students by class, record grades, and see how each class is doing on a chalkboard-themed dashboard.

<!-- Add a screenshot or GIF here, for example: -->
<!-- ![Schoolhouse dashboard](screenshots/dashboard.png) -->

## Features

- **Dashboard:** totals for students, classes and teachers, the school average, average marks by subject, a top-5 ranking and a "Classes at a glance" table. A class filter narrows the charts to one class.
- **Students:** register, browse, find and remove students, filtered by class.
- **Teachers:** register, browse, find and remove teachers.
- **Gradebook:** pick a class, then a student, then add subject marks. Each subject gets a progress bar and a letter grade (A+ to F).
- **Validation:** email format checks, required fields, and duplicate protection.
- **JSON storage:** all data is saved to `school_db.json`, with no database to set up.

## Roll number rule

Roll numbers are unique **within a class**, not across the whole school.

| Class | Roll no | Allowed? |
|-------|---------|----------|
| 10-A  | 1       | Yes |
| 10-B  | 1       | Yes, different class |
| 10-A  | 1 (again) | No, already taken in 10-A |

Class names ignore capitalisation, so `10-a` and `10-A` count as the same class.

## Getting started

**Requirements:** Python 3.9 or newer.

```bash
# 1. Clone the repository
git clone https://github.com/dileepsharma3103/School_Management_System.git
cd School_Management_System

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install streamlit pandas

# 4. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

### Optional: dark theme settings

Create `.streamlit/config.toml` next to `app.py`:

```toml
[theme]
base = "dark"
primaryColor = "#F2B632"
backgroundColor = "#0F1A17"
secondaryBackgroundColor = "#16231F"
textColor = "#F2F0E6"
```

## Project structure

```
.
├── app.py             # Streamlit app: models, pages and styling
├── school_db.json     # Created automatically on first registration
└── README.md
```

### Code overview

- `Person` is an abstract base class with shared email validation.
- `Student` and `Teacher` extend `Person` and handle registering, finding, deleting and grades.
- Page functions (`page_dashboard`, `page_students`, `page_teachers`, `page_gradebook`) draw the UI.

## Data format

```json
{
    "student": [
        {
            "name": "Asha",
            "age": 14,
            "email": "asha@example.com",
            "class": "10-A",
            "role_no": 1,
            "greades": [
                { "sub": "Math", "makes": 90.0 }
            ]
        }
    ],
    "teacher": [
        {
            "name": "Mr. Sharma",
            "age": 38,
            "email": "sharma@example.com",
            "id": 1,
            "sub": "Math"
        }
    ]
}
```

The keys `greades` and `makes` keep the original spelling so older data files still load. Students from older files that have no class are shown as `Unassigned`.

## Tech stack

- Python
- Streamlit
- pandas
- JSON file storage

## Ideas for next steps

- Edit existing students and teachers
- Export a class report as CSV or PDF
- Attendance tracking
- Login for teachers
- Move storage to SQLite

## Author

Built by **Dileep Kumar Sharma**. Connect with me on [LinkedIn](https://www.linkedin.com/in/dileep-sharma-8a1897442/).
