import sqlite3

def setup_database():
    conn = sqlite3.connect('tracker.db')
    cursor = conn.cursor()

    # 1. Politicians 
    cursor.execute('CREATE TABLE IF NOT EXISTS Politicians (pid INTEGER PRIMARY KEY, name TEXT, party TEXT)')
    
    # 2. Campaigns
    cursor.execute('CREATE TABLE IF NOT EXISTS Campaigns (cid INTEGER PRIMARY KEY AUTOINCREMENT, year INTEGER, area TEXT)')
    
    # 3. Promises 
    cursor.execute('''CREATE TABLE IF NOT EXISTS Promises (
        promise_id INTEGER PRIMARY KEY AUTOINCREMENT, pid INTEGER, details TEXT, 
        date_announced TEXT, status TEXT, FOREIGN KEY(pid) REFERENCES Politicians(pid))''')
    
    # 4. PromiseUpdates
    cursor.execute('''CREATE TABLE IF NOT EXISTS PromiseUpdates (
        update_id INTEGER PRIMARY KEY AUTOINCREMENT, promise_id INTEGER, 
        update_date TEXT, update_details TEXT, FOREIGN KEY(promise_id) REFERENCES Promises(promise_id))''')

    politicians = [
        (12345678, 'สมชาย รักชาติ', 'พรรคก้าวไกล'),
        (22334455, 'สมหญิง จริงใจ', 'พรรคเพื่อไทย'),
        (33445566, 'นายกเก่ง กล้า', 'พรรคภูมิใจไทย'),
        (44556677, 'วิชัย ไปต่อ', 'พรรคพลังประชารัฐ'),
        (55667788, 'ฟ้าใส ใจดี', 'พรรคประชาธิปัตย์')
    ]
    cursor.executemany('INSERT OR IGNORE INTO Politicians VALUES (?,?,?)', politicians)

    promises = [
        (1, 12345678, 'ลดค่าไฟเหลือ 2 บาท', '2023-01-01', 'กำลังดำเนินการ'),
        (2, 12345678, 'รถไฟฟ้าฟรีทุกสาย', '2023-02-15', 'ยังไม่เริ่ม'),
        (3, 22334455, 'เงินดิจิทัล 10,000 บาท', '2023-03-10', 'กำลังดำเนินการ'),
        (4, 33445566, 'กัญชาเพื่อการแพทย์เสรี', '2022-12-01', 'กำลังดำเนินการ'),
        (5, 44556677, 'เบี้ยผู้สูงอายุ 3,000 บาท', '2023-04-20', 'เงียบหาย'),
        (6, 55667788, 'เรียนฟรีถึงปริญญาตรี', '2023-05-05', 'ยังไม่เริ่ม'),
        (7, 12345678, 'ยกเลิกเกณฑ์ทหาร', '2023-06-01', 'กำลังดำเนินการ'),
        (8, 22334455, 'ค่าแรงขั้นต่ำ 600 บาท', '2023-01-20', 'ยังไม่เริ่ม'),
        (9, 33445566, 'สร้างเขื่อนกั้นน้ำท่วม', '2022-11-15', 'เงียบหาย'),
        (10, 44556677, 'ปฏิรูปที่ดินทำกิน', '2023-02-28', 'ยังไม่เริ่ม')
    ]
    cursor.executemany('INSERT OR IGNORE INTO Promises (promise_id, pid, details, date_announced, status) VALUES (?,?,?,?,?)', promises)
    
    conn.commit()
    conn.close()
    print("Database Ready!")

if __name__ == "__main__":
    setup_database()