# 🏭 Machine Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

**A full-stack industrial machine tracking and management web application built with Python & Flask.**

[🚀 Live Demo](#) · [🐛 Report Bug](#) · [✨ Request Feature](#)

</div>

---

## 📌 Project Overview

The **Machine Management System** is a production-ready web application designed for industrial environments to track, manage, and monitor the lifecycle of machines. Built on top of **Python (Flask)** with an **SQLite** backend, it provides a clean dashboard interface to perform complete CRUD (Create, Read, Update, Delete) operations on machine records.

This is **Phase 1** of a multi-phase project roadmap, focused on delivering core machine data management functionality with a responsive and professional UI.

---

## ✨ Features (Phase 1)

| Feature | Description |
|---|---|
| ➕ Add Machine | Register new machines with complete details |
| 📋 View Machines | Browse all machine records in a tabular dashboard |
| ✏️ Update Machine | Edit any existing machine record in-place |
| 🗑️ Delete Machine | Remove machine records with confirmation prompt |
| 🟢🟡🔴 Status Badges | Visual status indicators: Running, Maintenance, Stopped |
| 💾 SQLite Integration | Persistent local database — no external DB setup needed |
| 🧭 Navigation Bar | Smooth navigation across all pages |
| ⚡ Flash Messages | Real-time success/error feedback to the user |
| 📱 Responsive UI | Glassmorphism-styled dark UI, works on all screen sizes |

---

## 🛠️ Technologies Used

| Layer | Technology |
|---|---|
| Backend | Python 3.10+, Flask 2.x |
| Database | SQLite3 |
| Frontend | HTML5, CSS3 (Glassmorphism UI) |
| Templating | Jinja2 (Flask's built-in template engine) |
| Server | Flask Development Server (Gunicorn for production) |

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────┐
│                  WEB BROWSER                    │
│           (HTML + CSS + Jinja2 Templates)       │
└─────────────────┬───────────────────────────────┘
                  │  HTTP Request / Response
┌─────────────────▼───────────────────────────────┐
│              FLASK APPLICATION                  │
│   ┌──────────┐  ┌──────────┐  ┌─────────────┐  │
│   │  Routes  │  │  Views   │  │   Flash Msg │  │
│   └──────────┘  └──────────┘  └─────────────┘  │
└─────────────────┬───────────────────────────────┘
                  │  SQL Queries (sqlite3)
┌─────────────────▼───────────────────────────────┐
│              SQLite DATABASE                    │
│              (database.db)                      │
│   ┌─────────────────────────────────────────┐   │
│   │  TABLE: machines                        │   │
│   │  id | machine_id | machine_name | ...   │   │
│   └─────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

---

## 🔄 Workflow

```
                    ┌─────────────────┐
                    │    HOME PAGE    │
                    │  (index.html)   │
                    └────────┬────────┘
                             │
               ┌─────────────▼──────────────┐
               │       ADD MACHINE          │
               │    (add_machine.html)      │
               │  Fill form → Submit POST   │
               └─────────────┬──────────────┘
                             │
               ┌─────────────▼──────────────┐
               │  SAVE IN SQLite DATABASE   │
               │     (database.db)          │
               │  INSERT INTO machines      │
               └─────────────┬──────────────┘
                             │
               ┌─────────────▼──────────────┐
               │      VIEW MACHINES         │
               │   (view_machines.html)     │
               │  SELECT * FROM machines    │
               └──────┬──────────────┬──────┘
                      │              │
         ┌────────────▼──┐      ┌────▼─────────────┐
         │ UPDATE MACHINE│      │  DELETE MACHINE   │
         │  (PUT/POST)   │      │  (GET /delete)    │
         │ UPDATE in DB  │      │  DELETE from DB   │
         └────────────┬──┘      └────┬──────────────┘
                      │              │
               ┌──────▼──────────────▼──────┐
               │   UPDATED MACHINE RECORDS  │
               │  (Reflected in View Page)  │
               └────────────────────────────┘
```

---

## 📁 Project Structure

```
machine-management-system/
│
├── app.py                      # Main Flask application — routes & DB logic
├── database.db                 # SQLite database file (auto-created on first run)
│
├── templates/                  # Jinja2 HTML templates
│   ├── index.html              # Home page / Dashboard
│   ├── add_machine.html        # Add new machine form
│   ├── view_machines.html      # View all machines (table + actions)
│   └── update_machine.html     # Update existing machine form
│
├── static/                     # Static assets
│   └── style.css               # Global stylesheet (Glassmorphism dark UI)
│
├── requirements.txt            # Python dependencies
├── .gitignore                  # Files to ignore in version control
└── README.md                   # Project documentation (you are here)
```

---

## ⚙️ Installation Guide

### Prerequisites

Make sure you have the following installed on your system:

- Python 3.10 or higher
- pip (Python package manager)
- Git

### Step 1 — Clone the Repository

```bash
git clone https://github.com/your-username/machine-management-system.git
cd machine-management-system
```

### Step 2 — Create a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS / Linux
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Verify Flask Installation

```bash
python -c "import flask; print(flask.__version__)"
```

---

## ▶️ Running the Project

```bash
python app.py
```

Open your browser and navigate to:

```
http://127.0.0.1:5000/machines
```

> **Note:** The SQLite database (`database.db`) and the `machines` table are created automatically on first run. No manual database setup is required.

---

## 📸 Screenshots

> *(Replace placeholder images with actual screenshots of your application)*

| Page | Preview |
|---|---|
| 🏠 Home Dashboard | `![Home](screenshots/home.png)` |
| ➕ Add Machine | `![Add](screenshots/add_machine.png)` |
| 📋 View Machines | `![View](screenshots/view_machines.png)` |
| ✏️ Update Machine | `![Update](screenshots/update_machine.png)` |

---

## 🔧 CRUD Operations Explained

### ➕ CREATE — Add Machine
- **Route:** `POST /add-machine`
- **Template:** `add_machine.html`
- User fills in Machine ID, Name, Model Number, Arrival Date, Problem, and Status.
- Data is inserted into the `machines` table via `INSERT INTO` SQL query.
- A success flash message is displayed on completion.

### 📖 READ — View Machines
- **Route:** `GET /view-machines`
- **Template:** `view_machines.html`
- All records are fetched via `SELECT * FROM machines`.
- Displayed in a styled HTML table with status badges.

### ✏️ UPDATE — Modify Machine Record
- **Route:** `GET/POST /update-machine/<id>`
- **Template:** `update_machine.html`
- The form is pre-filled with existing machine data.
- On submission, the record is updated via `UPDATE machines SET ... WHERE id = ?`.

### 🗑️ DELETE — Remove Machine
- **Route:** `GET /delete-machine/<id>`
- A JavaScript `confirm()` dialog prevents accidental deletion.
- Record is removed via `DELETE FROM machines WHERE id = ?`.

---

## 🗄️ Database Design

**Database:** `database.db` (SQLite)

**Table:** `machines`

| Column | Data Type | Description |
|---|---|---|
| `id` | INTEGER (PK, AUTO) | Unique auto-incremented identifier |
| `machine_id` | TEXT | User-defined machine identifier (e.g., M-001) |
| `machine_name` | TEXT | Human-readable name of the machine |
| `model_number` | TEXT | Manufacturer model number |
| `arrival_date` | TEXT | Date when machine arrived / was registered |
| `problem` | TEXT | Description of current issue or condition |
| `status` | TEXT | Machine status: Running / Maintenance / Stopped |

**SQL Schema:**

```sql
CREATE TABLE IF NOT EXISTS machines (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    machine_id   TEXT,
    machine_name TEXT,
    model_number TEXT,
    arrival_date TEXT,
    problem      TEXT,
    status       TEXT
);
```

---

## 🚀 Phase 2 Roadmap

The following features are planned for upcoming development phases:

- [ ] 🔐 **User Authentication** — Login/logout system with session management and role-based access control
- [ ] 📊 **Dashboard Analytics** — Charts and KPIs: total machines, machines by status, recent activity
- [ ] 🔍 **Search & Filter** — Filter machines by status, name, date range, or model number
- [ ] 📤 **Export Reports** — Export machine records to CSV, Excel, or PDF format
- [ ] 🔔 **Maintenance Tracking** — Schedule and track maintenance history per machine with reminders
- [ ] 🌐 **REST API Integration** — JSON-based API endpoints for third-party integrations
- [ ] 🧪 **Unit Testing** — pytest-based test suite for routes and database operations
- [ ] 🐳 **Docker Support** — Containerized deployment via Docker and Docker Compose

---

## 📚 Learning Outcomes

By building this project, the following real-world engineering concepts are practiced:

- Structuring a multi-route Flask application
- Designing and querying a relational database with SQLite
- Implementing CRUD operations end-to-end from UI to database
- Using Jinja2 templating for dynamic HTML rendering
- Passing data between Python backend and HTML frontend
- Flash messaging and form validation in Flask
- Applying glassmorphism and modern CSS design patterns
- Using conditional rendering in Jinja2 templates

---

## 👩‍💻 Author

**Himanshi**

> Aspiring Python & AI Developer | Building real-world projects one phase at a time.

- 🌐 GitHub: https://github.com/himanshichouhan25
- 💼 LinkedIn: https://www.linkedin.com/in/himanshi-chouhan-69180a339/


---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026 Himanshi

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software...
```

See the [LICENSE](LICENSE) file for full details.

---

<div align="center">

⭐ **If this project helped you, please consider giving it a star!** ⭐

*Made with ❤️ by Himanshi — Phase 1 of many.*

</div>
