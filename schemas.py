from pydantic import BaseModel

class TodoBase(BaseModel):
    title : str
    description : str | None = None
    completed : bool = False

class user(TodoBase):
    pass

class res(TodoBase):
    id : int
    class config:
        orm_mode = True
        