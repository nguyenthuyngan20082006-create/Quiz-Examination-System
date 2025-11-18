from database import db


class QuestionManager:

    # ================================
    # Lấy toàn bộ câu hỏi (Admin)
    # ================================
    def get_all_questions(self):
        sql = "SELECT * FROM questions ORDER BY id DESC"
        cur = db.query(sql)
        return cur.fetchall()

    # ================================
    # Lấy câu hỏi theo quiz
    # ================================
    def get_questions_by_quiz(self, quiz_id):
        sql = "SELECT * FROM questions WHERE quiz_id = %s ORDER BY id"
        cur = db.query(sql, (quiz_id,))
        return cur.fetchall()

    # ================================
    # Ngân hàng câu hỏi theo giáo viên
    # ================================
    def get_question_bank(self, teacher_id):
        sql = """
            SELECT * FROM questions 
            WHERE teacher_id = %s
            ORDER BY id DESC
        """
        cur = db.query(sql, (teacher_id,))
        return cur.fetchall()

    # ================================
    # Thêm câu hỏi
    # ================================
    def add_question(self, quiz_id, teacher_id, text, a, b, c, d, correct, difficulty):
        sql = """
            INSERT INTO questions (quiz_id, teacher_id, question_text,
                                   option_a, option_b, option_c, option_d,
                                   correct_answer, difficulty)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        db.query(sql, (quiz_id, teacher_id, text, a, b, c, d, correct, difficulty))
        return True

    # ================================
    # Xóa câu hỏi
    # ================================
    def delete_question(self, qid):
        sql = "DELETE FROM questions WHERE id = %s"
        db.query(sql, (qid,))
        return True

    # ================================
    # FORM thêm câu hỏi
    # ================================
    def add_question_flow(self, quiz_id, teacher_id):
        print("\n=== NHẬP CÂU HỎI ===")
        text = input("Nội dung câu hỏi: ")

        a = input("Đáp án A: ")
        b = input("Đáp án B: ")
        c = input("Đáp án C: ")
        d = input("Đáp án D: ")

        correct = input("Đáp án đúng (A/B/C/D): ").upper()

        print("\nChọn độ khó:")
        print("1. easy | 2. medium | 3. hard")
        diff = {"1": "easy", "2": "medium", "3": "hard"}
        difficulty = diff.get(input("Chọn: "), "easy")

        ok = self.add_question(quiz_id, teacher_id, text, a, b, c, d, correct, difficulty)

        if ok:
            print("✅ Thêm câu hỏi thành công!")
        else:
            print("❌ Thêm câu hỏi thất bại!")
