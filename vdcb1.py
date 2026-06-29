"""
Client gọi GET /getStudents
        ↓
FastAPI nhận request, route vào get_students()
        ↓
return "Danh sach sinh vien: " + str(students)
        ↓
str(["An", "Binh", "Cuong"]) → '["An", "Binh", "Cuong"]'
        ↓
FastAPI wrap chuỗi đó thành JSON string
        ↓
Response trả về: "Danh sach sinh vien: [\"An\", \"Binh\", \"Cuong\"]"
        ↓
Frontend nhận → kiểu string, KHÔNG phải JSON array → lỗi parse
Frontend expect một JSON array ["An", "Binh", "Cuong"] để map sang list/array — nhưng nhận được string thô → không thể .map(), .forEach() hay index được.

Đúng chuẩn   resfull   /students
"""

from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]

@app.get("/students")
def get_students():
    return students