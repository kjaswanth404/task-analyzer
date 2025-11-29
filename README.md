# ⚙️ Full-Stack Task Analyzer

This project is a priority-based task management application built using a **Django REST Framework** backend and a **React (Vite)** frontend. It automatically calculates a priority score for each task based on its importance, due date (urgency), and estimated effort.

---

### 🚀 1. Setup and Run Instructions

This application requires **Python 3.8+**, **Node.js**, and **npm** to run locally.

#### A. Backend Setup (Django)

1.  **Clone the Repository:**
    ```bash
    git clone [YOUR_REPOSITORY_LINK]
    cd task-analyzer
    ```
2.  **Create and Activate Virtual Environment:**
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # Windows (PowerShell)
    # or source venv/bin/activate # macOS/Linux
    ```
3.  **Install Python Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Run Migrations:** (This creates the SQLite database and the task table)
    ```bash
    python manage.py migrate
    ```
5.  **Start Django Server (Terminal 1):**
    ```bash
    python manage.py runserver
    ```

#### B. Frontend Setup (React/Vite)

1.  **Open a new terminal tab/window.**
2.  **Activate the environment** (Crucial for accessing Python/Node):
    ```bash
    .\venv\Scripts\activate
    ```
3.  **Navigate to Frontend Directory:**
    ```bash
    cd frontend
    ```
4.  **Install JavaScript Dependencies:**
    ```bash
    npm install
    ```
5.  **Start React Server (Terminal 2):**
    ```bash
    npm run dev
    ```

#### C. Access the Application
The application will be available at **`http://localhost:5173/`**. Ensure both servers are running concurrently.

---

### 🧠 2. Algorithm Explanation: Priority Scoring (Word Count: ~350 words)

The core feature of the Task Analyzer is its **priority scoring algorithm**, implemented within the `save()` method of the Django `Task` model. This ensures the score is always calculated and saved automatically whenever a task is created or modified.

The goal of the algorithm is to condense the three primary productivity drivers—**Importance**, **Urgency**, and **Effort**—into a single, easy-to-sort numeric value.

The formula is an **additive model**, allowing clear weighting of factors:

$$
\text{Priority Score} = (\text{Importance Factor}) + (\text{Urgency Factor}) + (\text{Effort Factor})
$$

#### Factor Breakdown:

1.  **Importance Factor (Highest Weight)**
    * **Calculation:** `Importance * 5`
    * **Rationale:** Importance is a user input (1-10) and is assigned the highest weight (`x5`) because a task's inherent value is the most critical driver of prioritization. This ensures high-value tasks dominate the score, aligning with goal-based productivity.

2.  **Urgency Factor**
    * **Calculation:** `max(0, 10 - min(Days_Until_Due, 10))`
    * **Rationale:** This factor increases as the due date approaches. The `Days_Until_Due` is **capped at 10** before being subtracted from 10. This ensures the urgency factor never exceeds 10, preventing distant tasks (e.g., 30 days away) from disproportionately dragging down the score. If a task is past due, it receives the maximum urgency score of 10.

3.  **Effort Factor**
    * **Calculation:** `10 - min(Estimated_Hours, 10)`
    * **Rationale:** This factor incentivizes "quick wins" by assigning a higher score to tasks requiring less time. The estimated hours are also **capped at 10**. A 1-hour task provides a high bonus score (9), while a 10-hour or longer task provides no bonus (0). This follows the principle of completing small, impactful tasks quickly.

The Task List component on the frontend retrieves the tasks and displays them sorted by `priority_score` descending, providing a real-time, actionable priority list.

---

### 3. Submission Requirements

#### Design Decisions and Trade-offs
| Decision | Rationale | Trade-off/Alternative Considered |
| :--- | :--- | :--- |
| **Score Calculation Location** | Calculated and stored directly in the `Task` model's `save()` method. | Prevents the need to recalculate the score for every read operation and, more importantly, allows the Django database to **sort the results** (`queryset.order_by('-priority_score')`) efficiently. |
| **CORS Policy** | Explicitly configured `django-cors-headers` to whitelist only the React development server (`http://localhost:5173`). | Using `CORS_ALLOW_ALL_ORIGINS = True` is much faster to set up but is a significant security risk, even in a local development environment. |
| **Frontend State Management** | Used `useState` with a `reloadKey` prop on the `TaskList` component to force a reload after form submission. | A more complex solution like React Context or Redux could manage application state, but the simple key-based state lift is highly effective for this small, one-way data flow. |

#### Time Breakdown
| Section | Approximate Time Spent |
| :--- | :--- |
| Backend (Models, DRF, Serializers, Views, URL routing) | 3 hours |
| Priority Algorithm Development & Unit Tests | 2 hours |
| Frontend (Vite, Components, Styling, Axios) | 3 hours |
| Integration, CORS fix, and Final Documentation | 2 hours |
| **Total Estimated Time** | **10 hours** |

#### Bonus Challenges
* None attempted.

#### Future Improvements
1.  **Task Completion/Deletion:** Implement the API endpoints and frontend handlers for marking a task as `completed` (using a `PATCH` request) or deleting it.
2.  **User Authentication:** Add Django's built-in user system to scope tasks to specific users.
3.  **Dependency Visualization:** Add frontend logic to display which tasks a current task depends on and prevent a task from being completed if its dependencies are pending.

---

## 2. 💾 Initialize and Commit to Git

Follow these commands in your terminal (starting in the `task-analyzer` directory) to initialize Git and prepare for upload:

1.  **Stop all running servers** ($\text{Ctrl} + \text{C}$).
2.  **Initialize Git:**
    ```bash
    git init
    ```
3.  **Add all project files (including `requirements.txt` and `README.md`):**
    ```bash
    git add .
    ```
4.  **Make the initial commit:**
    ```bash
    git commit -m "Initial commit: Set up full-stack Django/React project structure"
    ```
5.  **Make the final submission commit:** (Use this if you already have previous commits)
    ```bash
    git commit -am "Final Submission: Completed all requirements including priority algorithm, passing unit tests, and README documentation."
    ```
6.  **Create a Repository on GitHub:** Go to `https://github.com/new`, fill in the repository name (e.g., `task-analyzer`), and click **"Create repository."**
7.  **Push the Code:** Follow the instructions GitHub gives you to push your local repository to the remote link (usually two commands like `git remote add origin...` and `git push -u origin master`).

**Once you have pushed the repository, you can submit the GitHub link as required. Let me know if you run into any issues during the Git or GitHub process!**