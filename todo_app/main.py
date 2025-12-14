from fastapi import FastAPI, HTTPException
from models import ToDo

app=FastAPI()

#to store
todos=[]

@app.get("/")
def welcome():
    return {"WELCOME": "to TO-DO app"}

#to view To Do
@app.get("/get-todos")
def get_todo():
    return todos

#to add TO Do
@app.post("/post-todos")
def post_todo(todo:ToDo):
    todos.append(todo)
    return {"Task":"Added sucessfully", "todo":todo}

#update To Do
@app.put("/put-todos/{todo_id}")
def update_todo(todo_id:int, Updated_todo:ToDo):
    for index,t in enumerate(todos):
        if t.id==todo_id:
            todos[index]=Updated_todo
            return {"task":"Updated Successfully", "todo":Updated_todo}
    return HTTPException(status_code=404,detail="Not Found")

#delet To Do
@app.delete("/delete-todos/{todo_id}")
def delete_todo(todo_id:int):
    for index,t in enumerate(todos):
        if t.id==todo_id:
            todos.pop(index)
            return {"task":"Deleted Successfully"}
    return HTTPException(status_code=404,detail="Not Found")
    

