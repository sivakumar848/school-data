from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    studentid: int
    name: str
    class_: str
    section: str


class Exam(BaseModel):
    examid: int
    examname: str
    date: str
    examclass: str
    
class Rank(BaseModel):
    studentid: int
    examid: int
    marks: int    
    
class UpdateStudent(BaseModel):
    studentid: int
    name: Optional[str] = None
    class_: Optional[str] = None
    section: Optional[str] = None 
    
class UpdateMarks(BaseModel):
    studentid: int
    examid: int
    marks: int       