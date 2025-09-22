from fastapi import APIRouter,HTTPException
from config.config import students,exams,ranks
from model.model import Student,Exam,Rank,UpdateMarks,UpdateStudent
from bson import ObjectId  

app=APIRouter()

@app.get("/")
def Home_Page():
    return {
        "status":"This serevr running school data"
    }
      
#show all students  
@app.get("/students")
def all_students():
    student=students.find()
    result=[]
    for s in student:
        s["_id"]=str(s["_id"])
        result.append(s)
    return result
    
      
#student collection
@app.post("/students/add")
def add_student(student: Student):
    if students.find_one({"studentid":student.studentid}):
        raise HTTPException(status_code=400, detail="Student already exists")
    students.insert_one(student.model_dump(by_alias=True))
    return {"message": "Student added successfully"}


@app.get("/exams")
def show_all_exams():
    exam=exams.find({},{"_id":0})
    result=[]
    for e in exam:
        result.append(e)
    return result    


#exam collection
@app.post("/exams/add")
def add_exam(exam: Exam):
    if exams.find_one({"examid": exam.examid}):
        raise HTTPException(status_code=400, detail="Exam already exists")
    exams.insert_one(exam.model_dump())
    return {"message": "Exam added successfully"}

#rank collection
@app.post("/ranks/add")
def add_rank(rank: Rank):
    if not students.find_one({"studentid": rank.studentid}):
        raise HTTPException(status_code=404, detail="Student not found")
    if not exams.find_one({"examid": rank.examid}):
        raise HTTPException(status_code=404, detail="Exam not found")
    ranks.insert_one(rank.model_dump())
    return {"message": "Marks added successfully"}

#get student detials
@app.get("/students/{studentid}")
def get_student(studentid: int):
    student = students.find_one({"studentid": studentid}, {"_id": 0})
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

#get exam detials
@app.get("/exams/{examid}")
def get_exam(examid: int):
    exam = exams.find_one({"examid": examid},{"_id":0})
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    return exam

#get student marks
@app.get("/marks/{studentid}/{examid}")
def get_marks(studentid: int, examid: int):
    marks = ranks.find_one({"studentid": studentid, "examid": examid}, {"_id": 0})
    if not marks:
        raise HTTPException(status_code=404, detail="Marks not found")
    return marks

#update student detials
@app.put("/students/update")
def update_student(update: UpdateStudent):
    update_data = {k: v for k, v in update.model_dump().items() if v is not None}
    if "class_" in update_data:
        update_data["class"] = update_data.pop("class_")
    result = students.update_one(
        {"studentid": update.studentid},
        {"$set": update_data}
        )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student updated successfully"}
    


#update marks 
@app.put("/update/marks")
def update_marks(update:UpdateMarks):
    result=ranks.update_one(
        {"studentid":update.studentid,"examid":update.examid},
        {"$set":{"marks":update.marks}}
        )
    if result.matched_count==0:
        raise HTTPException(status_code=404,detail="marks not found")
    return {"message":"marks are updated"}


#delete exam and ranks
@app.delete("/exam/delete/{examid}")
def delete_exam(examid:int):
    result=exams.delete_one({"examid":examid})
    
    ranks.delete_many({"examid":examid})
    if result.deleted_count==0:
        raise HTTPException(status_code=404,detail="exam not found")
    return {"message":"exam and related ranks deleted"}
