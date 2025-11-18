import pymysql

class Database:
    def __init__(self):
        self.db = pymysql.connect(
            host="localhost",
            user="root",
            password="061206",
            database="quiz_system",
            autocommit=True,   # 🔥 QUAN TRỌNG: bật autocommit để tránh LOCK
            cursorclass=pymysql.cursors.DictCursor
        )

    def query(self, sql, params=None):
        """Thực thi query an toàn không bị lock."""
        try:
            with self.db.cursor() as cur:
                cur.execute(sql, params)
                return cur
        except Exception as e:
            print("❌ SQL Error:", e)
            return None

    def close(self):
        self.db.close()

db = Database()
