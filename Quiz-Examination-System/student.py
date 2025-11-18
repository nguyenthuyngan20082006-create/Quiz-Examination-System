# student.py — FIXED V1.3

from user_base import UserBase
from quiz import QuizManager
from question import QuestionManager
from submission import SubmissionManager
from report import ReportManager

quiz_mgr = QuizManager()
question_mgr = QuestionManager()
submission_mgr = SubmissionManager()
report_mgr = ReportManager()


class Student(UserBase):

    def show_menu(self):
        while True:
            self.header("STUDENT MENU")
            print("1. Làm bài kiểm tra")
            print("2. Lịch sử làm bài")
            print("3. Đổi mật khẩu")
            print("0. Đăng xuất")
            print("-" * 45)

            ch = input("Chọn: ").strip()

            try:
                if ch == "1":
                    self.take_quiz()

                elif ch == "2":
                    self.view_history()

                elif ch == "3":
                    self.change_password()

                elif ch == "0":
                    return

                else:
                    print("⚠ Lựa chọn không hợp lệ!")

            except Exception as e:
                print("❌ Lỗi:", e)

    # ====================================================
    # 1. LÀM BÀI KIỂM TRA
    # ====================================================
    def take_quiz(self):
        quizzes = quiz_mgr.get_open_quizzes()

        if not quizzes:
            print("⚠ Không có quiz nào đang mở.")
            return

        print("=== QUIZ HIỆN CÓ ===")
        for q in quizzes:
            print(f"{q['id']} - {q['title']} ({q['duration_min']} phút)")

        qid = input("Chọn ID quiz: ").strip()
        quiz = quiz_mgr.get_quiz_by_id(qid)

        if not quiz:
            print("⚠ Quiz không tồn tại!")
            return

        questions = quiz_mgr.load_questions(qid)

        if not questions:
            print("⚠ Quiz chưa có câu hỏi!")
            return

        # GỌI ĐÚNG: start_quiz(quiz, questions, user_id)
        submission_mgr.start_quiz(quiz, questions, self.id)

    # ====================================================
    # 2. LỊCH SỬ
    # ====================================================
    def view_history(self):
        history = submission_mgr.get_history(self.id)

        if not history:
            print("⚠ Chưa có lịch sử làm bài.")
            return

        print("=== LỊCH SỬ LÀM BÀI ===")
        for h in history:
            print(f"{h['title']} | {h['score']} điểm | {h['submitted_at']}")

    # ====================================================
    # 3. ĐỔI MẬT KHẨU
    # ====================================================
    def change_password(self):
        from user import UserManager
        um = UserManager()

        oldpw = input("Mật khẩu cũ: ").strip()
        newpw = input("Mật khẩu mới: ").strip()

        if um.change_password(self.id, oldpw, newpw):
            print("✅ Đổi mật khẩu thành công!")
        else:
            print("❌ Đổi mật khẩu thất bại!")
