from fastapi import FastAPI, Request, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from schema import TodoCreate, TodoResponse, TodoUpdate

app = FastAPI()

todos = [
    {"id": 1,  "title": "Task 1", "content": "Complete it", "date": "29th May 2026"},
    {"id": 2,  "title": "Task 2", "content": "Take your time", "date": "30th May 2026"}
]

@app.get("/", include_in_schema = False)
def home():
    return todos

@app.get("/api/todos/{todo_id}", response_model = TodoResponse)
def get_todo(todo_id: int):
    for todo in todos:
        if todo.get("id") == todo_id:
            return todo
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Todo not found")

@app.get("/api/todos", response_model = list[TodoResponse])
def get_todos():
    return todos

@app.post("/api/todos", response_model = TodoResponse, status_code = status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_todo = {
        "id": len(todos) + 1,
        "title": todo.title,
        "content": todo.content,
        "date": "31st May 2026"
    }
    todos.append(new_todo)
    return new_todo

@app.patch("/api/todos/{todo_id}", response_model = TodoResponse)
def update_todo(todo_id: int, updated_todo: TodoUpdate):
    for todo in todos:
        if todo.get("id") == todo_id:
            if updated_todo.title is not None:
                todo["title"] = updated_todo.title
            if updated_todo.content is not None:
                todo["content"] = updated_todo.content
            return todo
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Todo not found")

@app.delete("/api/todos/{todo_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.get("id") == todo_id:
            del todos[index]
            return
    raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Todo not found")





# Exception Handling
@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
    message = (
        exception.detail
        if exception.detail
        else "An error occurred. Please check your request and try again."
    )

    return JSONResponse(
            status_code=exception.status_code,
            content={"detail": message},)


@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exception: RequestValidationError):
    return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": exception.errors()},
        )
