# FastAPI Student API

A simple FastAPI application that stores student data either in a local file or in a PostgreSQL database. This API demonstrates basic CRUD operations (Create, Read, Update, Delete) using FastAPI and PostgreSQL via `psycopg2`.

---

## 🚀 Features
- Save student data to a local file (`students.txt`)
- Insert student data into a PostgreSQL database
- Retrieve all students from the database
- Retrieve a specific student by ID
- Update an existing student's information
- Delete a student record

---

## 📦 Requirements

Install dependencies:
```bash
pip install fastapi uvicorn psycopg2-binary pydantic
```

To run the API server:
```bash
uvicorn main:app --reload
```

---

## 🗄️ Database Configuration

This project connects to a PostgreSQL database using the following connection string (update with your own credentials if needed):

```
postgresql://neondb_owner:password@host/database?sslmode=require&channel_binding=require
```

Ensure your database has a table named **student**:
```sql
CREATE TABLE student (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    age INT
);
```

---

## 📚 API Endpoints

### **1. Save Student to File**
**POST** `/students`

Stores student data in `students.txt`.

### **2. Insert Student into DB**
**POST** `/students/db/insert`

Inserts a new student record into the database.

### **3. Get All Students**
**GET** `/students/db`

Retrieves all student records.

### **4. Get Student by ID**
**GET** `/students/db/{student_id}`

Returns a single student by ID.

### **5. Update Student**
**PUT** `/students/db/{student_id}`

Updates name and age for the given student.

### **6. Delete Student**
**DELETE** `/students/db/{student_id}`

Deletes the student with the given ID.

---

## 📁 Project Structure
```
project/
│── main.py
│── students.txt  (auto-generated)
│── README.md
```

---

## 📝 Notes
- Ensure your database credentials are correct.
- The API expects `id`, `name`, and `age` in the request body.
- SSL mode is required due to Neon DB configuration.

---

## 💡 Example Student JSON
```json
{
  "id": 1,
  "name": "John Doe",
  "age": 22
}
```

---

## 📬 Contact
For questions or improvements, feel free to reach out!

