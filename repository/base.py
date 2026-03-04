from typing import Any, Generic, Type, TypeVar
from sqlalchemy.orm import Session

T = TypeVar("T")

class BaseRepository(Generic[T]):
    model= None
    
    def __init__(self, session: Session):
        self.session = session

    def add(self, obj: T, commit: bool = True):
        if self.model is None:
            raise NotImplementedError("Repository must define model")
        self.session.add(obj)

        if commit:
            self.session.commit()
            self.session.refresh(obj)

        return obj

    def get_by_id(self, obj_id: int):
        object = self.session.get(self.model, obj_id)
        if not object:
            raise ValueError(f"{self.model.__name__} with id {obj_id} not found")
        return object

    def delete(self, obj, commit: bool = True):
        self.session.delete(obj)
        if commit:
            self.session.commit()