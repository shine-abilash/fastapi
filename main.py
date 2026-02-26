from fastapi import FastAPI,Depends,HTTPException
from schemas import user,res
from sqlalchemy.orm import Session
from database import sessionLocat,Base,engine
from model import Todo

Base.metadata.create_all(bind = engine)
app = FastAPI()

def get_db():
    db = sessionLocat()
    try:
        yield db
    finally:
        db.close()

@app.post('/todos', response_model=res)
def create(todo: user, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.dict())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

@app.get('/todos/{todo_id}', response_model=res)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="id not found")
    return todo

@app.get('/todos',response_model=list[res])
def get_todos(db: Session = Depends(get_db)):
    return db.query(Todo).all()

@app.put('/todos/{todo_id}', response_model=res)
def update_todo(todo_id: int, updated: user, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="wrong todo_id")
    for key, value in updated.dict().items():
        setattr(todo,key,value)
    db.commit()
    db.refresh(todo)
    return todo 

@app.delete('/todos/{todo_id}')
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id==todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="invalid todo id")
    db.delete(todo)
    db.commit()
    return {"message": "deleted"}