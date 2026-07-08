'''
Phân tích
Input: bảng dạng JSON chứa thông tin học viên (student_db): full_name (str), email (str), age (int), course (str), phone (str)
Output: Nếu hợp lệ thông báo thành công và hiển thị dữ liệu JSON vừa thêm vào
        Nếu không hợp lệ trả về JSON cùng thông tin chi tiết về thiếu tên trường, sai email, tên quá ngắn, email tồn tại

Giải pháp 1: Dùng điều kiện if-else để kiểm tra thiếu trường, độ dài chuỗi, định dạng email, kiểm tra trùng
Giải pháp 2: DÙng thư viện Pydantic định nghĩa 1 class BaseModel sử dụng các kiểu dữ liệu của Pydantic kết hợp với Field hoặc validator để kiểm tra tính hợp lệ

So sánh
Giải pháp 1
- Độ dễ hiểu: rất cao đối với người mới học
- Số lượng code cần viết: nhiều dòng hơn
- Khả năng kiểm soát lỗi: dễ có thể mò được chỗ rò rỉ
- Độ rõ ràng của cấu trúc dữ liệu: khá khó vì dữ liệu truyền vào là Dict

Giải pháp 2
- Độ dễ hiểu: cần tìm hiểu sâu mới dùng được
- Số lượng code cần viết: ngắn hơn
- Khả năng kiểm soát lỗi: lỗi khá sâu, phức tạp
- Độ rõ ràng của cấu trúc dữ liệu: dễ hiểu khi nhìn qua kiểu dữ liệu trong class 

--> Dùng giải pháp 1
'''

from fastapi import FastAPI
app = FastAPI()

students_db = [
    {
        "full_name": "Nguyen Van Mau",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "java",
        "phone": "0123456789"
    }
]

@app.post("/students")
def create_student(student_data: dict):
    
    if "full_name" not in student_data:
        return {"detail": "Lỗi: Thiếu trường dữ liệu bắt buộc 'full_name'"}
        
    if "email" not in student_data:
        return {"detail": "Lỗi: Thiếu trường dữ liệu bắt buộc 'email'"}

    full_name = student_data["full_name"]
    email = student_data["email"]
    age = student_data.get("age", None)
    course = student_data.get("course", None)
    phone = student_data.get("phone", None)

    if full_name is None:
        return {"detail": "Họ tên không được để trống"}
        
    full_name_stripped = str(full_name).strip()
    if full_name_stripped == "":
        return {"detail": "Họ tên không được để trống"}
        
    if len(full_name_stripped) < 3:
        return {"detail": "Họ tên phải có độ dài tối thiểu là 3 ký tự"}

    if email is None:
        return {"detail": "Email không được để trống"}
        
    if "@" not in str(email):
        return {"detail": "Email sai định dạng"}

    for student in students_db:
        if student["email"] == email:
            return {"detail": "Email đã tồn tại trong hệ thống"}

    new_student = {
        "full_name": full_name_stripped,
        "email": email,
        "age": age,
        "course": course,
        "phone": phone
    }
    students_db.append(new_student)
    
    return {
        "message": "Thêm học viên thành công",
        "data": new_student
    }