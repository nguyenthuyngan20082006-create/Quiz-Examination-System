from user_base import UserBase
from quiz import QuizManager
from question import QuestionManager
from report import ReportManager

quiz_mgr = QuizManager()
question_mgr = QuestionManager()
report_mgr = ReportManager()


class Teacher(UserBase):

    def show_menu(self):
        while True:
            self.header("TEACHER MENU")
            print("1. Tạo quiz")
            print("2. Thêm câu hỏi vào quiz")
            print("3. Xem quiz của tôi")
            print("4. Mở quiz")
            print("5. Đóng quiz")
            print("6. Xem ngân hàng câu hỏi")
            print("7. Đổi mật khẩu")
            print("8. Xem kết quả & Xuất Excel")
            print("0. Đăng xuất")

            ch = input("Chọn: ")

            if ch == "1": self.create_quiz()
            elif ch == "2": self.add_question()
            elif ch == "3": self.view_my_quizzes()
            elif ch == "4": self.open_quiz()
            elif ch == "5": self.close_quiz()
            elif ch == "6": self.view_bank()
            elif ch == "7": self.change_password()
            elif ch == "8": self.quiz_report()
            elif ch == "0": return
            else: print("⚠ Lựa chọn không hợp lệ!")

    # ====== Tạo quiz ======
    def create_quiz(self):
        title = input("Tiêu đề: ")
        subject = input("Môn: ")
        duration = int(input("Thời lượng (phút): "))
        count = int(input("Số câu hỏi dự kiến: "))

        quiz_mgr.create_quiz(self.id, title, subject, duration, count)
        print("✅ Tạo quiz thành công!")

    # ====== Thêm câu hỏi ======
    def add_question(self):
        quiz_id = input("ID quiz: ")
        question_mgr.add_question_flow(quiz_id, self.id)

    # ====== Xem quiz ======
    def view_my_quizzes(self):
        quizzes = quiz_mgr.get_quizzes_by_teacher(self.id)
        print("=== QUIZ CỦA TÔI ===")
        for q in quizzes:
            status = "Mở" if q["is_open"] else "Đóng"
            print(f"{q['id']} - {q['title']} ({status})")

    # ====== Mở quiz ======
    def open_quiz(self):
        quiz_id = input("ID quiz: ")
        quiz_mgr.open_quiz(quiz_id)
        print("📢 Quiz đã mở!")

    # ====== Đóng quiz ======
    def close_quiz(self):
        quiz_id = input("ID quiz: ")
        quiz_mgr.close_quiz(quiz_id)
        print("🔒 Đã đóng quiz!")

    # ====== Ngân hàng câu hỏi ======
    def view_bank(self):
        qs = question_mgr.get_question_bank(self.id)
        print("=== NGÂN HÀNG CÂU HỎI ===")
        for q in qs:
            print(f"{q['id']} | {q['question_text']} | {q['correct_answer']}")

    # ====== Đổi mật khẩu ======
    def change_password(self):
        from user import UserManager
        um = UserManager()

        old = input("Mật khẩu cũ: ")
        new = input("Mật khẩu mới: ")

        if um.change_password(self.id, old, new):
            print("✅ Đổi mật khẩu thành công!")
        else:
            print("❌ Sai mật khẩu cũ!")

    # ====== Xem kết quả quiz ======
    def quiz_report(self):
        quiz_id = input("ID quiz cần xem: ")
        quiz = report_mgr.get_quiz_info(quiz_id)

        if not quiz:
            print("❌ Quiz không tồn tại!")
            return

        results = report_mgr.get_quiz_results(quiz_id)

        print("=== KẾT QUẢ QUIZ ===")
        for r in results:
            print(f"{r['name']} | {r['score']} điểm | {r['submitted_at']}")

        filename = f"quiz_{quiz_id}_results.xlsx"
        report_mgr.export_excel(quiz["title"], results, filename)

        print(f"📄 Xuất file thành công: {filename}")
