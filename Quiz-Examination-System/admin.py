from user_base import UserBase
from user import UserManager
from quiz import QuizManager
from question import QuestionManager
from report import ReportManager

um = UserManager()
qm = QuizManager()
qsm = QuestionManager()
rpm = ReportManager()


class Admin(UserBase):

    def show_menu(self):
        while True:
            self.header("ADMIN MENU")
            print("1. Duyệt tài khoản")
            print("2. Xem tất cả tài khoản")
            print("3. Khóa tài khoản")
            print("4. Mở khóa tài khoản")
            print("5. Xóa tài khoản")
            print("6. Chỉnh sửa tài khoản")
            print("7. Xem tất cả quiz")
            print("8. Xóa quiz")
            print("9. Xem tất cả câu hỏi")
            print("10. Xóa câu hỏi")
            print("11. Xem kết quả học sinh")
            print("12. Đổi mật khẩu cho tài khoản")
            print("0. Đăng xuất")
            print("---------------------------------------------")

            ch = input("Chọn: ")

            try:
                if ch == "1":
                    self.approve_users()
                elif ch == "2":
                    self.view_all_users()
                elif ch == "3":
                    self.lock_users()
                elif ch == "4":
                    self.unlock_users()
                elif ch == "5":
                    self.delete_users()
                elif ch == "6":
                    self.edit_user()
                elif ch == "7":
                    self.view_all_quizzes()
                elif ch == "8":
                    self.delete_quiz()
                elif ch == "9":
                    self.view_all_questions()
                elif ch == "10":
                    self.delete_question()
                elif ch == "11":
                    self.view_results()
                elif ch == "12":
                    self.change_user_password()
                elif ch == "0":
                    return
                else:
                    print("⚠ Lựa chọn không hợp lệ!")

            except Exception as e:
                print("❌ Lỗi:", e)
                print("⚠ Quay về Admin Menu…")

    # ==============================
    # 1. Duyệt tài khoản
    # ==============================
    def approve_users(self):
        users = um.get_pending_users()
        if not users:
            print("Không có tài khoản nào chờ duyệt.")
            return

        print("=============================================")
        print("=== TÀI KHOẢN CHỜ DUYỆT ===")
        for u in users:
            print(f"{u['id']} | {u['name']} | {u['email']}")

        ids = input("ID cần duyệt (ví dụ: 4,5,6): ")
        id_list = [x.strip() for x in ids.split(",")]

        count = 0
        for uid in id_list:
            if uid.isdigit() and um.approve_user(uid):
                count += 1

        print(f"✔ Đã duyệt {count} tài khoản")

    # ==============================
    # 2. Xem tất cả tài khoản
    # ==============================
    def view_all_users(self):
        users = um.get_all_users()

        print("=== DANH SÁCH TÀI KHOẢN ===")
        for u in users:
            status = "🔒 Khóa" if u["is_locked"] else "✔ Hoạt động"
            print(f"{u['id']} | {u['name']} | {u['email']} | {u['role']} | {status}")

    # ==============================
    # 3. Khóa tài khoản
    # ==============================
    def lock_users(self):
        ids = input("ID cần khóa (4,5,6): ")
        id_list = [x.strip() for x in ids.split(",")]

        count = 0
        for uid in id_list:
            if uid.isdigit() and um.lock_user(uid):
                count += 1

        print(f"🔒 Đã khóa {count} tài khoản")

    # ==============================
    # 4. Mở khóa tài khoản
    # ==============================
    def unlock_users(self):
        ids = input("ID cần mở khóa (4,5,6): ")
        id_list = [x.strip() for x in ids.split(",")]

        count = 0
        for uid in id_list:
            if uid.isdigit() and um.unlock_user(uid):
                count += 1

        print(f"🔓 Đã mở khóa {count} tài khoản")

    # ==============================
    # 5. Xóa tài khoản
    # ==============================
    def delete_users(self):
        ids = input("ID cần xóa (4,5,6): ")
        id_list = [x.strip() for x in ids.split(",")]

        count = 0
        for uid in id_list:
            if uid.isdigit() and um.delete_user(uid):
                count += 1

        print(f"🗑 Đã xóa {count} tài khoản")

    # ==============================
    # 6. Chỉnh sửa tài khoản
    # ==============================
    def edit_user(self):
        uid = input("ID người dùng cần sửa: ")

        name = input("Tên mới: ")
        email = input("Email mới: ")
        role = input("Vai trò mới (student/teacher/admin): ")

        if um.edit_user(uid, name, email, role):
            print("✔ Sửa thông tin thành công!")
        else:
            print("❌ Không sửa được!")

    # ==============================
    # 7. Xem tất cả quiz
    # ==============================
    def view_all_quizzes(self):
        quizzes = qm.get_all_quizzes()

        print("=== DANH SÁCH QUIZ ===")
        for q in quizzes:
            status = "Mở" if q["is_open"] else "Đóng"
            print(f"{q['id']} | {q['title']} | {q['subject']} | {status}")

    # ==============================
    # 8. Xóa quiz
    # ==============================
    def delete_quiz(self):
        quiz_id = input("ID quiz cần xóa: ")

        if qm.delete_quiz(quiz_id):
            print("🗑 Đã xóa quiz!")
        else:
            print("❌ Không xóa được quiz!")

    # ==============================
    # 9. Xem tất cả câu hỏi
    # ==============================
    def view_all_questions(self):
        questions = qsm.get_all_questions()

        print("=== DANH SÁCH CÂU HỎI ===")
        for q in questions:
            print(f"{q['id']} | Quiz {q['quiz_id']} | {q['question_text']}")

    # ==============================
    # 10. Xóa câu hỏi
    # ==============================
    def delete_question(self):
        qid = input("ID câu hỏi cần xóa: ")
        if qsm.delete_question(qid):
            print("🗑 Xóa câu hỏi thành công!")
        else:
            print("❌ Không thể xóa!")

    # ==============================
    # 11. Xem kết quả học sinh
    # ==============================
    def view_results(self):
        results = rpm.get_all_results()

        print("=== KẾT QUẢ HỌC SINH ===")
        for r in results:
            print(f"{r['name']} | {r['title']} | {r['score']} điểm | {r['submitted_at']}")

    # ==============================
    # 12. Admin đổi mật khẩu cho user
    # ==============================
    def change_user_password(self):
        uid = input("ID tài khoản cần đổi mật khẩu: ")
        new = input("Mật khẩu mới: ")

        if um.admin_change_password(uid, new):
            print("✔ Đổi mật khẩu thành công!")
        else:
            print("❌ Không đổi được mật khẩu!")
