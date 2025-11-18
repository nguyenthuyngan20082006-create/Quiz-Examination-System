# ============================
# main.py — Quiz Examination System v1.2 PRO
# ============================

from user import UserManager
from admin import Admin
from teacher import Teacher
from student import Student
import re


# ============================
# Khởi tạo User Manager
# ============================

auth = UserManager()


# ============================
# UI Helper
# ============================

def line():
    print("=" * 60)


def sep():
    print("-" * 60)


# ============================
# MAIN MENU
# ============================

def main_menu():
    while True:
        try:
            line()
            print("QUIZ EXAMINATION SYSTEM — VERSION 1.2")
            line()
            print("1. Đăng ký (Sign Up)")
            print("2. Đăng nhập (Login)")
            print("0. Thoát chương trình")
            sep()

            choice = input("Chọn: ").strip()

            if choice == "1":
                signup_flow()

            elif choice == "2":
                login_flow()

            elif choice == "0":
                print("Tạm biệt! Hẹn gặp lại.")
                return

            else:
                print("Lựa chọn không hợp lệ!")

        except Exception as e:
            print("Lỗi hệ thống:", e)
            print("Quay về menu chính…")


# ============================
# SIGN UP — ĐĂNG KÝ
# ============================

def validate_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)


def validate_date(date):
    pattern = r"^\d{4}-\d{2}-\d{2}$"
    return re.match(pattern, date)


def signup_flow():
    try:
        line()
        print("=== ĐĂNG KÝ TÀI KHOẢN ===")

        name = input("Họ tên: ").strip()
        if name == "":
            print("Lỗi: Họ tên không được để trống!")
            return

        email = input("Email: ").strip()
        if not validate_email(email):
            print("Lỗi: Email không hợp lệ! (ví dụ: user@gmail.com)")
            return

        password = input("Mật khẩu: ").strip()
        if len(password) < 4:
            print("Lỗi: Mật khẩu phải từ 4 ký tự trở lên!")
            return

        birthdate = input("Ngày sinh (YYYY-MM-DD): ").strip()
        if not validate_date(birthdate):
            print("Lỗi: Ngày sinh không hợp lệ! (ví dụ: 2006-12-06)")
            return

        print("\nChọn vai trò:")
        print("1. Học sinh")
        print("2. Giáo viên")
        print("3. Admin")

        role_choice = input("Vai trò: ").strip()
        role_map = {"1": "student", "2": "teacher", "3": "admin"}

        if role_choice not in role_map:
            print("❌ Vai trò không hợp lệ!")
            return

        role = role_map[role_choice]

        result = auth.signup(name, email, password, birthdate, role)

        if result == "email_exists":
            print("Email đã tồn tại. Vui lòng dùng email khác.")
            return

        if result == "ok":
            print("Đăng ký thành công! Tài khoản đang chờ duyệt bởi Admin.")
        else:
            print("❌ Lỗi đăng ký! Vui lòng thử lại.")

    except Exception as e:
        print("❌ Lỗi khi đăng ký:", e)


# ============================
# LOGIN — ĐĂNG NHẬP
# ============================

def login_flow():
    try:
        line()
        print("=== ĐĂNG NHẬP ===")

        email = input("Email: ").strip()
        password = input("Mật khẩu: ").strip()

        result = auth.login(email, password)

        if result == "invalid":
            print("Email hoặc mật khẩu sai!")
            return

        if result == "not_approved":
            print("Tài khoản đang chờ duyệt")
            return

        if result == "locked":
            print("Tài khoản đã bị khóa!")
            return

        if result == "error":
            print("Lỗi hệ thống! Không thể đăng nhập.")
            return

        # Thành công
        user = result
        print(f"Xin chào {user['name']} — ROLE: {user['role']}")

        # Điều hướng đến menu Role
        if user["role"] == "admin":
            Admin(user).show_menu()

        elif user["role"] == "teacher":
            Teacher(user).show_menu()

        else:
            Student(user).show_menu()

    except Exception as e:
        print("❌ Lỗi đăng nhập:", e)
        print("⚠ Vui lòng thử lại!")


# ============================
# START PROGRAM
# ============================

if __name__ == "__main__":
    main_menu()
