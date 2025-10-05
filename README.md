# 📚 Task Manager (Python + MongoDB + Flask)

## 📝 Description
A backend application to manage daily tasks using Python, Flask, and MongoDB.  
Supports CRUD operations (Create, Read, Update, Delete), task filtering by status, and a simple web interface using Flask templates.  
Designed to provide a practical personal task management solution.

## 🚀 Features
- CRUD Operations → Add, View, Delete tasks
- Task Filtering:
     * Filter by status → Pending / Completed / All
- Modular Python Code:
     * `connection.py` → MongoDB connection setup
     * `app.py` → Flask app with routes for CRUD and filtering
- Web Interface:
     * Responsive UI with HTML + CSS
     * Form to add tasks and dynamic task list display
- Real-time MongoDB interaction

## 📂 Project Structure
TASK_MANAGER/
│
├── src/                         # Main source folder
│   ├── app.py                   # Flask app & route handling
│   │
│   ├── database/                # Database related files
│   │   └── connection.py        # MongoDB connection setup
│   │
│   ├── templates/               # HTML templates
│   │   └── index.html           # Main Task Manager UI
│   │
│   └── static/                  # Static files (CSS, JS if any)
│       └── style.css            # Styling for the web UI
│
├── screenshots/                 # Demo screenshots
│   ├── 1_project_structure.png
│   ├── 2_venv_activation.png
│   ├── 3_flask_run_terminal.png
│   ├── 4_home_page.png
│   ├── 5_add_task_form_before_submit.png
│   ├── 6_task_added_successfully.png
│   ├── 7_mongodb_task_verification.png
│   ├── 8_delete_task_success.png
│   ├── 9_mongodb_after_deletion.png
│   └── 10_filter_tasks.png
│
├── venv/                        # Python virtual environment
├── .env                         # MongoDB URI & environment variables
├── .gitignore                   # Git ignore file
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation

## ⚙️ Setup & Installation
Step 1 – Clone Repository
git clone git@github.com:vishantrana007/Task-Manager.git
cd Task-Manager

Step 2 – Create Virtual Environment
python -m venv venv
Activate Virtual Environment
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate

Step 3 – Install Dependencies
pip install -r requirements.txt

Step 4 – Setup Environment Variables
Create a .env file in project root with:
MONGO_URI=mongodb://localhost:27017

Step 5 – Run Flask App
python src/app.py
Open browser and go to:
http://127.0.0.1:5000/

## 🖥️ Output Example

✅ MongoDB Connection Successful
📄 Current tasks in DB:
{'_id': ObjectId('...'), 'title': 'Test Task', 'description': 'Check MongoDB connection', 'status': 'pending'}
{'_id': ObjectId('...'), 'title': 'Python Test', 'description': 'Check connection', 'status': 'pending'}

=== TASK MANAGER UI ===
1. Add new tasks via form
2. Filter tasks by Pending / Completed / All
3. Delete tasks dynamically
4. All changes reflect in MongoDB in real-time

## 📸 Screenshots

Project Structure  
![Project Structure](screenshots/1_project_structure.png)

Virtual Environment Activation  
![Venv Activation](screenshots/2_venv_activation.png)

Flask Run in Terminal  
![Flask Run Terminal](screenshots/3_flask_run_terminal.png)

Home Page  
![Home Page](screenshots/4_home_page.png)

Add Task Form (Before Submit)  
![Add Task Form Before Submit](screenshots/5_add_task_form_before_submit.png)

Task Added Successfully  
![Task Added Successfully](screenshots/6_task_added_successfully.png)

MongoDB Task Verification  
![MongoDB Task Verification](screenshots/7_mongodb_task_verification.png)

Delete Task Example  
![Delete Task](screenshots/8_delete_task_success.png)

MongoDB After Deletion  
![MongoDB After Deletion](screenshots/9_mongodb_after_deletion.png)

Filter Tasks by Status  
![Filter Tasks](screenshots/10_filter_tasks.png)

## 📝 Notes
1. Make sure MongoDB service is running before executing the app.
2. Store your MongoDB URI in the .env file to keep credentials private.
3. Activate virtual environment before running Flask app.
4. All screenshots are stored in the /screenshots folder for demo reference.
5. This README serves as a complete guide for setting up, running, and testing the Task Manager project.
