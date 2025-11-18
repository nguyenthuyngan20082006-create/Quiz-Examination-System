class UserBase:
    def __init__(self, user):
        self.id = user["id"]
        self.name = user["name"]
        self.email = user["email"]
        self.role = user["role"]

    # Tên cũ vẫn giữ để không lỗi nếu file khác dùng
    def header(self, text):
        print("=" * 45)
        print(text)
        print("=" * 45)

    # Thêm hàm mới show_header để Teacher/Student/Admin sử dụng
    def show_header(self, text):
        print("=" * 45)
        print(text)
        print("=" * 45)
