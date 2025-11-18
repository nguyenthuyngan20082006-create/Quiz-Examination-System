# quiz.py — Đồng bộ hoàn chỉnh

from database import db


class QuizManager:

    # ==========================
    # TẠO QUIZ (Teacher)
    # ==========================
    def create_quiz(self, teacher_id, title, subject, duration_min, question_count):
        sql = """
            INSERT INTO quizzes (teacher_id, title, subject, duration_min, question_count, is_open)
            VALUES (%s, %s, %s, %s, %s, 0)
        """
        db.query(sql, (teacher_id, title, subject, duration_min, question_count))
        return True

    # ==========================
    # LẤY QUIZ THEO ID
    # ==========================
    def get_quiz_by_id(self, quiz_id):
        sql = "SELECT * FROM quizzes WHERE id = %s"
        cur = db.query(sql, (quiz_id,))
        return cur.fetchone()

    # ==========================
    # LẤY DANH SÁCH QUIZ THEO GIÁO VIÊN
    # ==========================
    def get_quizzes_by_teacher(self, teacher_id):
        sql = "SELECT * FROM quizzes WHERE teacher_id = %s ORDER BY id DESC"
        cur = db.query(sql, (teacher_id,))
        return cur.fetchall()

    # ==========================
    # MỞ QUIZ
    # ==========================
    def open_quiz(self, quiz_id):
        sql = "UPDATE quizzes SET is_open = 1 WHERE id=%s"
        db.query(sql, (quiz_id,))
        return True

    # ==========================
    # ĐÓNG QUIZ
    # ==========================
    def close_quiz(self, quiz_id):
        sql = "UPDATE quizzes SET is_open = 0 WHERE id=%s"
        db.query(sql, (quiz_id,))
        return True

    # ==========================
    # QUIZ ĐANG MỞ (Student làm bài)
    # ==========================
    def get_open_quizzes(self):
        sql = "SELECT * FROM quizzes WHERE is_open = 1 ORDER BY id DESC"
        cur = db.query(sql)
        return cur.fetchall()

    # ==========================
    # TẢI CÂU HỎI THEO QUIZ
    # ==========================
    def load_questions(self, quiz_id):
        sql = "SELECT * FROM questions WHERE quiz_id = %s ORDER BY id"
        cur = db.query(sql, (quiz_id,))
        return cur.fetchall()

    # ==========================
    # XÓA QUIZ (Admin)
    # ==========================
    def delete_quiz(self, quiz_id):
        sql = "DELETE FROM quizzes WHERE id = %s"
        db.query(sql, (quiz_id,))
        return True

    # ==========================
    # LẤY TẤT CẢ QUIZ (Admin)
    # ==========================
    def get_all_quizzes(self):
        sql = "SELECT * FROM quizzes ORDER BY id DESC"
        cur = db.query(sql)
        return cur.fetchall()
