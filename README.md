# 🧠 ARC Task Solver – AGI Model Interface

This project is an interactive AI system built for the [Kaggle ARC Prize 2025](https://www.kaggle.com/competitions/arc-prize-2025). It uses a rule-based framework to solve **Abstraction and Reasoning Corpus (ARC)** tasks — an important benchmark toward Artificial General Intelligence (AGI).

---

## 🚀 Features

- Modular solvers: flood-fill, reflection, connected components, color matching, bounding box
- Intelligent pattern recognizer (`recognizer`) to route each task to the best solver
- Flask backend with RESTful API (`/api/predict`)
- Industrial-style frontend to upload `.json` ARC tasks
- Compatible with Hugging Face Spaces

---

## 🗂️ Project Structure

arc_solver_project/
├── app/ # Backend logic
│ ├── main.py
│ ├── routes.py
│ ├── utils.py
│ ├── solver/
│ │ ├── model.py
│ │ ├── bounding_box.py
│ │ ├── color_match.py
│ │ ├── components.py
│ │ ├── flood_fill.py
│ │ └── grid_utils.py
│ └── test_tasks/ # Sample tasks for testing
├── frontend/ # Frontend UI (HTML/CSS/JS)
│ ├── index.html
│ ├── script.js
│ └── style.css
├── submission/ # Submission generator
│ └── generate_submission.py
├── requirements.txt
├── README.md
└── .gitignore

yaml
Copy
Edit

---

## 🧪 Local Testing

### 1. Install dependencies:

```bash
pip install -r requirements.txt
2. Run the backend:
bash
Copy
Edit
python -m app.main
3. Open in browser:
cpp
Copy
Edit
http://127.0.0.1:5000/