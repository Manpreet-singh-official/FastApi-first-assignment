from fastapi import FastAPI
app=FastAPI()

@app.get('/')
def home():
    return{
        "message": "Welcome to my first FastAPI assignment"
    }
@app.get('/about')
def about():
    return{
        "student_name": "Manpreet singh",
        "course": "FastAPI",
        "topic": "FAST API Assignment",
        "status": "Learning"
    }
@app.get('/trainer')
def trainer():
    return{
       "name": "Hemanth",
       "role": "Trainer",
       "subject": "FastAPI"
    }

@app.get('/courses')
def courses():
    return[{
        "id": 1,
 "name": "Python Basics",
 "duration": "1 week"
 },
{
 "id": 2,
 "name": "FastAPI",
 "duration": "2 weeks"
 },
 {
 "id": 3,
 "name": "SQL Basics",
 "duration": "1 week"
}
]

@app.get('/students')
def students():
    return[{
 "id": 1,
 "name": "Akhil",
 "course": "Python",
 "city": "Hyderabad"
 },
 {
 "id": 2,
 "name": "Sai",
 "course": "FastAPI",
 "city": "Vijayawada"
 }
]

@app.get('college')
def college():
    return[
        {
 "college_name": "MIET",
 "location": "Jammu",
 "department": "Computer Science",
 "current_module": "FastAPI Basics"
}
    ]
@app.get('/technologies')
def tech():
    return[
 "Python",
 "FastAPI",
 "JSON",
 "HTTP",
 "REST API"
]

@app.get('/students/{student_id}')
def student_by_id(student_id:int):#to get num only
    return{
        "student id": student_id,
        "message": "learning dyanmic URL's"
    }

@app.get('/courses/{course_id}')
def student_by_id(course_id:int):#to get string only
    return{
        "Course id": course_id ,
        "message": "learning dyanmic URL's(COURSES)"
    }
@app.get('/books/{book_id}/author/{author_id}')
def get_booksauthorid(book_id:int,author_id:int):
    return{
        "Book ID":book_id,
        "author ID":author_id,
        "message":"Retrieved"
    }
@app.get('/students/{student_id}/courses/{course_name}/')
def get_student_idcourse_name(student_id:int,course_name):
    return{
        "Student ID": student_id,
        "Course Name": course_name
    }