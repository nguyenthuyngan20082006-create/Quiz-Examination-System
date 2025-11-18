import time
from database import db


class SubmissionManager:

    # ===== Lưu kết quả =====
    def save_submission(self, uid, qid, score, correct, total):
        sql = """
            INSERT INTO submissions (user_id, quiz_id, score, correct_count, total_questions)
            VALUES (%s, %s, %s, %s, %s)
        """
        db.query(sql, (uid, qid, score, correct, total))

    # ===== Lịch sử bài làm =====
    def get_history(self, uid):
        sql = """
            SELECT q.title, s.score, s.submitted_at
            FROM submissions s
            JOIN quizzes q ON q.id = s.quiz_id
            WHERE s.user_id = %s
            ORDER BY s.submitted_at DESC
        """
        cur = db.query(sql, (uid,))
        return cur.fetchall()

    # ===== Xử lý làm bài =====
    def start_quiz(self, quiz, questions, user_id):

        print("\n=== BẮT ĐẦU BÀI KIỂM TRA ===")
        print(f"Tiêu đề: {quiz['title']}")
        print(f"Số câu hỏi: {len(questions)}")
        print(f"Thời lượng: {quiz['duration_min']} phút")

        input("\nNhấn Enter để bắt đầu...")

        start = time.time()
        limit = quiz["duration_min"] * 60

        correct = 0
        answers = {}

        for idx, q in enumerate(questions, start=1):

            remain = int(limit - (time.time() - start))
            if remain <= 0:
                print("\n⏰ Hết giờ!")
                break

            print("=" * 40)
            print(f"Câu {idx}/{len(questions)} — Còn {remain} giây")
            print(q["question_text"])
            print(f"A. {q['option_a']}")
            print(f"B. {q['option_b']}")
            print(f"C. {q['option_c']}")
            print(f"D. {q['option_d']}")

            ans = input("Đáp án (A/B/C/D): ").upper()
            answers[q["id"]] = ans

            if ans == q["correct_answer"]:
                correct += 1

        # ===== TÍNH ĐIỂM THEO 10 =====
        score = round((correct / len(questions)) * 10, 2)

        self.save_submission(user_id, quiz["id"], score, correct, len(questions))

        print("\n=== KẾT QUẢ ===")
        print(f"Điểm: {score}/10")
        print(f"Đúng: {correct}/{len(questions)}")

        print("\n=== XEM LẠI BÀI ===")
        for q in questions:
            ua = answers.get(q["id"], "Không chọn")
            ca = q["correct_answer"]
            status = "ĐÚNG" if ua == ca else "SAI"
            print(f"\nCâu: {q['question_text']}")
            print(f"Bạn chọn: {ua}")
            print(f"Đáp án đúng: {ca}")
            print(f"Kết quả: {status}")
