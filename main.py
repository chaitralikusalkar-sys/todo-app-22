# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel

# app = FastAPI()

# # CORS (allow frontend to connect)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # In-memory database
# tasks = []

# # Task model
# class Task(BaseModel):
#     title: str
#     description: str


# # CREATE TASK
# @app.post("/tasks")
# def create_task(task: Task):
#     new_task = {
#         "id": len(tasks) + 1,
#         "title": task.title,
#         "description": task.description,
#         "completed": False
#     }
#     tasks.append(new_task)
#     return {"message": "Task Added", "task": new_task}


# # READ TASKS
# @app.get("/tasks")
# def get_tasks():
#     return tasks


# # UPDATE TASK
# @app.put("/tasks/{task_id}")
# def update_task(task_id: int, task: Task):
#     for t in tasks:
#         if t["id"] == task_id:
#             t["title"] = task.title
#             t["description"] = task.description
#             return {"message": "Task Updated"}
#     return {"message": "Task Not Found"}


# # MARK COMPLETE
# @app.patch("/tasks/{task_id}")
# def mark_complete(task_id: int):
#     for t in tasks:
#         if t["id"] == task_id:
#             t["completed"] = True
#             return {"message": "Task Completed"}
#     return {"message": "Task Not Found"}


# # DELETE TASK
# @app.delete("/tasks/{task_id}")
# def delete_task(task_id: int):
#     for t in tasks:
#         if t["id"] == task_id:
#             tasks.remove(t)
#             return {"message": "Task Deleted"}
#     return {"message": "Task Not Found"}




from fastapi import FastAPI
from typing import Optional
 
app = FastAPI()
 
students = [
    {"id": 1, "name": "Rohan", "age": 21, "city": "Nanded"},
    {"id": 2, "name": "Amit", "age": 22, "city": "Pune"},
    {"id": 3, "name": "Priya", "age": 20, "city": "Mumbai"},
    {"id": 4, "name": "Rahul", "age": 21, "city": "Pune"},
    {"id": 5, "name": "Sneha", "age": 22, "city": "Mumbai"},
    {"id": 6, "name": "Anjali", "age": 21, "city": "Nanded"}
]
 
 
@app.get("/students")
def get_students(
    age: Optional[int] = None,
    city: Optional[str] = None,
    name: Optional[str] = None
):
    filtered_students = students
 
    # Filter by age
    if age is not None:
        filtered_students = [
            student for student in filtered_students
            if student["age"] == age
        ]
 
    # Filter by city
    if city is not None:
        filtered_students = [
            student for student in filtered_students
            if student["city"].lower() == city.lower()
        ]
 
    # Filter by name
    if name is not None:
        filtered_students = [
            student for student in filtered_students
            if name.lower() in student["name"].lower()
        ]
 
    return {
        "count": len(filtered_students),
        "students": filtered_students
    }
