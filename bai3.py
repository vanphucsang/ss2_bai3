# Phần 1: Báo cáo phân tích
# Input của bài toán là gì?
# Input là danh sách sinh iên:
# students = [
# {"id": 1, "name": "An", "status": "active"},
# {"id": 2, "name": "Binh", "status": "inactive"},
# {"id": 3, "name": "Cuong", "status": "active"},
# {"id": 4, "name": "Dung", "status": "pending"}
# ]
# Output mong muốn là gì?
# API trả về một đối tượng JSON gồm hai trường:
# message: Thông báo kết quả.
# data: Danh sách sinh viên có trạng thái "active".
# Nếu không có sinh viên đang học thì trả về:
# {
# "message": "Không có sinh viên đang học",
# "data": []
# }
# Điều kiện nào dùng để xác định sinh viên đang học?
# Sinh viên đang học là sinh viên có:
# status == "active"
# Các bước xử lý API GET /students/active
# Khai báo API với endpoint /students/active bằng phương thức GET.
# Duyệt toàn bộ danh sách sinh viên.
# Lọc các sinh viên có status == "active".
# Nếu danh sách sau khi lọc rỗng thì trả về message "Không có sinh viên đang học" và data là mảng rỗng.
# Nếu có dữ liệu thì trả về message "Danh sách sinh viên đang học" cùng danh sách sinh viên.


# code
from fastapi import FastAPI
app = FastAPI()
students = [
{"id": 1, "name": "An", "status": "active"},
{"id": 2, "name": "Binh", "status": "inactive"},
{"id": 3, "name": "Cuong", "status": "active"},
{"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }