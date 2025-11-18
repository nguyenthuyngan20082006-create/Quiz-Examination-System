# user.py
from database import db

class UserManager:

    # ==========================
    # SIGN UP
    # ==========================
    def signup(self, name, email, password, birthdate, role):
        try:
            # Check duplicate
            sql_check = "SELECT id FROM users WHERE email=%s"
            cur = db.query(sql_check, (email,))
            if cur and cur.fetchone():
                return "email_exists"

            sql = """
                INSERT INTO users (name, email, password, birthdate, role, approved, is_locked)
                VALUES (%s, %s, %s, %s, %s, 0, 0)
            """
            db.query(sql, (name, email, password, birthdate, role))
            return "ok"

        except Exception as e:
            print("❌ Signup error:", e)
            return "error"

    # ==========================
    # LOGIN
    # ==========================
    def login(self, email, password):
        try:
            sql = "SELECT * FROM users WHERE email=%s AND password=%s"
            cur = db.query(sql, (email, password))
            user = cur.fetchone()

            if not user:
                return "invalid"
            if user["approved"] == 0:
                return "not_approved"
            if user["is_locked"] == 1:
                return "locked"

            return user

        except Exception as e:
            print("❌ Login error:", e)
            return "error"

    # ==========================
    # ADMIN FUNCTIONS
    # ==========================

    # 1. Danh sách tài khoản CHỜ DUYỆT
    def get_pending_users(self):
        sql = "SELECT * FROM users WHERE approved = 0"
        cur = db.query(sql)
        return cur.fetchall()

    # 2. Duyệt tài khoản
    def approve_user(self, uid):
        sql = "UPDATE users SET approved = 1 WHERE id = %s"
        db.query(sql, (uid,))
        return True

    # 3. Xem tất cả tài khoản
    def get_all_users(self):
        sql = "SELECT * FROM users ORDER BY id DESC"
        cur = db.query(sql)
        return cur.fetchall()

    # 4. Khóa tài khoản
    def lock_user(self, uid):
        sql = "UPDATE users SET is_locked = 1 WHERE id=%s"
        db.query(sql, (uid,))
        return True

    # 5. Mở khóa tài khoản
    def unlock_user(self, uid):
        sql = "UPDATE users SET is_locked = 0 WHERE id=%s"
        db.query(sql, (uid,))
        return True

    # 6. Xóa tài khoản
    def delete_user(self, uid):
        sql = "DELETE FROM users WHERE id=%s"
        db.query(sql, (uid,))
        return True

    # 7. Chỉnh sửa thông tin tài khoản
    def edit_user(self, uid, name, email, role):
        sql = """
            UPDATE users
            SET name=%s, email=%s, role=%s
            WHERE id=%s
        """
        db.query(sql, (name, email, role, uid))
        return True

    # 8. Đổi mật khẩu (cho chính mình)
    def change_password(self, uid, old, new):
        sql_check = "SELECT id FROM users WHERE id=%s AND password=%s"
        cur = db.query(sql_check, (uid, old))

        if not cur.fetchone():
            return False  # Sai mật khẩu cũ

        sql = "UPDATE users SET password=%s WHERE id=%s"
        db.query(sql, (new, uid))
        return True

    # 9. Admin đổi mật khẩu cho tài khoản bất kỳ
    def admin_change_password(self, uid, newpass):
        sql = "UPDATE users SET password=%s WHERE id=%s"
        db.query(sql, (newpass, uid))
        return True
