🗓️ Task Scheduler Optimization System & Dashboard

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

A highly interactive, constraint-aware Data Structures and Algorithms (DSA) optimization engine. This system assigns tasks to time slots based on execution time, deadlines, and priorities to maximize resource profit, visualizing the entire process through a dynamic Streamlit dashboard.

---

## 🎯 Key Features

* **Dynamic Data Generation:** Real-time generation of CPU processes and tasks using interactive sliders.
* **Algorithm Battle Engine:** Head-to-head comparison of 7 scheduling algorithms (FCFS, SJF, Priority, EDF, Round Robin, Greedy, LLF).
* **Interactive Gantt Charts:** Visual timeline of task execution using Plotly.
* **Deep Analytics:** Radar charts, bottleneck analysis, and automated smart insights.
* **What-If Simulator:** Real-time parameter tweaking to forecast system efficiency.

---
### 1. Engine Overview
![Dashboard Overview](images/Dashboard_overview.png)

### 2. Task Management & Distribution
![Task Manager](images/Task_Manager_dashboard.png)

### 3. Algorithm Battle Comparison
![Algorithm Battle](images/Algorithm_Battle.png)

### 4. Interactive Gantt Chart Timeline
![Gantt Chart](<images/Gantt Chart — Execution Timeline.png>)

### 5. Deep Analytics & Bottlenecks
![Analytics](images/anlytics.png)

### 6. What-If Simulator
![Simulator](images/what_if_simulatore.png)


## ⚙️ Installation & Setup

**Step 1: Clone the repository**
```bash
git clone https://github.com/dalimkumar452-sudo/Task-Scheduler-Dashboard.git
cd Task-Scheduler-Dashboard
Step 2: Create a virtual environment (Recommended)

Bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Mac/Linux
source venv/bin/activate
Step 3: Install dependencies

Bash
pip install -r requirements.txt
Step 4: Run the Application

Bash
python -m streamlit run app.py
📂 Project Structure
Plaintext
Task-Scheduler-Dashboard/
│
├── data/
│   ├── images/                 # Contains dashboard preview screenshots
│   └── mock_tasks.csv          # Sample dataset for algorithms
│
├── src/                        # Core algorithmic engine (optional modularity)
│   └── scheduler.py            
│
├── app.py                      # Main Streamlit Dashboard Application
├── requirements.txt            # Project dependencies
├── README.md                   # Project documentation
└── .gitignore                  # Git ignore definitions
🧠 DSA Concepts Demonstrated
Greedy Algorithms: Maximizing local profit constraints to approximate global efficiency.

Priority Queues (Heaps): Managing tasks dynamically based on computed priority multipliers.

Array Manipulation: Timeline state tracking for interval scheduling.

Time Complexity Optimization: Achieving near O(n log n) execution for priority sorting.

👨‍💻 Author
Dalim Kumar

GitHub: https://github.com/dalimkumar452-sudo

Passionate about building full-stack applications, NLP research tools, and Python frameworks (FastAPI, Streamlit).