import sqlite3

class TrackerModel:
    def __init__(self, db_path='tracker.db'):
        self.db_path = db_path

    def _query(self, sql, params=()):
        with sqlite3.connect(self.db_path) as conn:
            cur = conn.cursor()
            cur.execute(sql, params)
            return cur.fetchall()

    def get_all_promises(self):
        return self._query("""SELECT p.promise_id, pol.name, p.details, p.date_announced, p.status 
                              FROM Promises p JOIN Politicians pol ON p.pid = pol.pid 
                              ORDER BY p.date_announced DESC""")

    def get_promise_details(self, promise_id):
        p = self._query("SELECT * FROM Promises WHERE promise_id=?", (promise_id,))
        u = self._query("SELECT * FROM PromiseUpdates WHERE promise_id=? ORDER BY update_date DESC", (promise_id,))
        return (p[0] if p else None, u)

    def get_politician_promises(self, pid):
        return self._query("""SELECT p.promise_id, pol.name, p.details, p.date_announced, p.status 
                              FROM Promises p JOIN Politicians pol ON p.pid = pol.pid 
                              WHERE p.pid=? ORDER BY p.date_announced DESC""", (pid,))

    def get_all_politicians(self):
        return self._query("SELECT * FROM Politicians")

    def add_update(self, promise_id, date, desc):
        p = self._query("SELECT status FROM Promises WHERE promise_id=?", (promise_id,))
        if p and p[0][0] == "เงียบหาย":
            return False, "ไม่สามารถอัปเดตคำสัญญาที่มีสถานะ 'เงียบหาย' ได้"
        
        with sqlite3.connect(self.db_path) as conn:
            conn.cursor().execute("INSERT INTO PromiseUpdates (promise_id, update_date, update_details) VALUES (?,?,?)", 
                                 (promise_id, date, desc))
            conn.commit()
        return True, "อัปเดตความคืบหน้าสำเร็จ"