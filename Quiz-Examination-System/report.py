from database import db
from openpyxl import Workbook


class ReportManager:

    # Lấy thông tin quiz
    def get_quiz_info(self, quiz_id):
        sql = "SELECT * FROM quizzes WHERE id=%s"
        cur = db.query(sql, (quiz_id,))
        return cur.fetchone()

    # Lấy kết quả theo quiz
    def get_quiz_results(self, quiz_id):
        sql = """
            SELECT u.name, s.score, s.submitted_at
            FROM submissions s
            JOIN users u ON u.id = s.user_id
            WHERE s.quiz_id = %s
            ORDER BY s.submitted_at DESC
        """
        cur = db.query(sql, (quiz_id,))
        return cur.fetchall()

    # Xuất Excel
    def export_excel(self, quiz_title, results, filename):
        wb = Workbook()
        ws = wb.active
        ws.title = "Quiz Results"

        ws.append(["Name", "Score", "Submitted At"])

        for r in results:
            ws.append([r["name"], r["score"], str(r["submitted_at"])])

        wb.save(filename)

    # Admin xem toàn bộ kết quả
    def get_all_results(self):
        sql = """
            SELECT u.name, q.title, s.score, s.submitted_at
            FROM submissions s
            JOIN users u ON u.id=s.user_id
            JOIN quizzes q ON q.id=s.quiz_id
            ORDER BY s.submitted_at DESC
        """
        cur = db.query(sql)
        return cur.fetchall()
