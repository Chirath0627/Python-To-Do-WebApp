import os
from datetime import datetime

import streamlit as st

# --- 1. PAGE CONFIG ---
st.set_page_config(page_title="Pro To-Do Web", page_icon="🚀")

# --- 2. CSS STYLE ---
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            .stDeployButton {display:none;}
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)


# --- 3. TASK CLASS ---
class Task:
    def __init__(self, description, priority="3", done=False, timestamp=None):
        self.description = description
        self.priority = priority
        self.done = done
        # Set Date & Time
        self.timestamp = (
            timestamp if timestamp else datetime.now().strftime("%Y-%m-%d %H:%M")
        )


# --- 4. FILE LOGIC (Save/Load) ---
def load_tasks():
    tasks = []
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 4:
                    tasks.append(Task(parts[0], parts[1], parts[2] == "True", parts[3]))
    return tasks


def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(
                f"{task.description},{task.priority},{task.done},{task.timestamp}\n"
            )


# --- 5. SESSION STATE (Save Memories) ---
if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

# --- 6. SIDEBAR ---
st.sidebar.header("➕ Add New Task")

# When use st.form we can auto-clear inputs
with st.sidebar.form(key="task_form", clear_on_submit=True):
    new_task_desc = st.text_input("Task Description")
    prio_input = st.selectbox("Priority", ["1 (High)", "2 (Medium)", "3 (Low)"])
    submit_button = st.form_submit_button(label="Add Task")

    if submit_button:
        if new_task_desc.strip():
            p_val = prio_input.split()[0]
            # Add New Tasks
            st.session_state.tasks.append(Task(new_task_desc, p_val))
            save_tasks(st.session_state.tasks)
            st.success("Task Added!")
            st.rerun()  #Upadate list automatically
        else:
            st.error("Task cannot be empty!")

# --- 7. MAIN AREA ---
st.title("🚀 My Professional To-Do Web App")
st.subheader("📝 Your Pending Tasks")

if not st.session_state.tasks:
    st.write("No tasks yet. Add one from the sidebar!")

for i, task in enumerate(st.session_state.tasks):
    # Color Priority
    color = (
        "red" if task.priority == "1" else "orange" if task.priority == "2" else "blue"
    )

    col1, col2, col3 = st.columns([0.1, 0.7, 0.2])

    with col1:
        # Mark ad Done
        is_done = st.checkbox("", value=task.done, key=f"check_{i}")
        if is_done != task.done:
            st.session_state.tasks[i].done = is_done
            save_tasks(st.session_state.tasks)
            st.rerun()

    with col2:
        # Draw a line for done tasks
        if task.done:
            st.write(f"~~{task.description}~~")
        else:
            st.write(f":{color}[**{task.description}**] - :{color}[{task.timestamp}]")

    with col3:
        # Delete Tasks
        if st.button("🗑️", key=f"del_{i}"):
            st.session_state.tasks.pop(i)
            save_tasks(st.session_state.tasks)
            st.rerun()

# --- 8. SUMMARY AREA ---
done_count = sum(1 for t in st.session_state.tasks if t.done)
st.divider()
st.info(f"📊 Total Tasks: {len(st.session_state.tasks)} | ✅ Completed: {done_count}")
