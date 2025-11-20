from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()
#pip install psycopg2-binary
db_url = "postgresql://neondb_owner:npg_KMBbTIGPO1i8@ep-divine-term-a49gk6tn-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

class Students(BaseModel):
    id : int
    name : str
    age : int
    
    
def get_connection_url():
    conn = psycopg2.connect(db_url, cursor_factory=RealDictCursor)
    return conn

def save_student_to_file(data):
    with open("students.txt", "a") as f:
        f.write(f"{data.id}, {data.name}, {data.age}\n")


@app.post("/students")
def create_student(stud:Students):
    save_student_to_file(stud)
    return {"message": "Student data saved successfully"}


@app.post("/students/db/insert")
def store_student_in_db(student: Students):
    conn = get_connection_url()
    cursor = conn.cursor()
    insert_query = "INSERT INTO student (id, name, age) VALUES (%s, %s, %s)"
    cursor.execute(insert_query, (student.id, student.name, student.age))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Student data inserted into database successfully"}


# ----------- READ ALL -----------
@app.get("/students/db")
def get_all_students():
    conn = get_connection_url()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


# ----------- READ BY ID -----------
@app.get("/students/db/{student_id}")
def get_student(student_id: int):
    conn = get_connection_url()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student WHERE id = %s", (student_id,))
    student = cursor.fetchone()
    cursor.close()
    conn.close()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# ----------- UPDATE -----------
@app.put("/students/db/{student_id}")
def update_student(student_id: int, student: Students):
    conn = get_connection_url()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student WHERE id = %s", (student_id,))
    if not cursor.fetchone():
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Student not found")

    update_query = "UPDATE student SET name = %s, age = %s WHERE id = %s"
    cursor.execute(update_query, (student.name, student.age, student_id))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Student updated successfully"}


# ----------- DELETE -----------
@app.delete("/students/db/{student_id}")
def delete_student(student_id: int):
    conn = get_connection_url()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM student WHERE id = %s", (student_id,))
    if not cursor.fetchone():
        cursor.close()
        conn.close()
        raise HTTPException(status_code=404, detail="Student not found")

    cursor.execute("DELETE FROM student WHERE id = %s", (student_id,))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Student deleted successfully"}

