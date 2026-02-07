import tkinter as tk
from tkinter import ttk, messagebox


class AllPromisesView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f0f2f5")
        tk.Label(self, text="รายการคำสัญญาทั้งหมด", font=('Arial', 16, 'bold'), bg="#f0f2f5").pack(pady=10)
        
        cols = ('ID', 'นักการเมือง', 'รายละเอียด', 'วันที่ประกาศ', 'สถานะ')
        self.tree = ttk.Treeview(self, columns=cols, show='headings')
        for c in cols: self.tree.heading(c, text=c)
        self.tree.pack(fill="both", expand=True, padx=20)
        self.tree.bind("<Double-1>", lambda e: controller.view_promise_details(self.tree.item(self.tree.selection())['values'][0]))
        
        btn_f = tk.Frame(self, bg="#f0f2f5")
        btn_f.pack(fill="x", pady=10)
        tk.Button(btn_f, text="👥 รายชื่อนักการเมือง", command=controller.list_politicians).pack(side="left", padx=20)
        tk.Button(btn_f, text="🔐 Login (Admin)", command=controller.show_login).pack(side="right", padx=20)


class PromiseDetailView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")
        self.controller = controller

    def display(self, promise, updates, is_admin):
        for w in self.winfo_children(): w.destroy()
        tk.Button(self, text="← กลับ", command=self.controller.index).pack(anchor="w", padx=10, pady=10)
        tk.Label(self, text=f"รายละเอียดสัญญา #{promise[0]}", font=('Arial', 14, 'bold'), bg="white").pack()
        tk.Label(self, text=promise[2], wraplength=600, font=('Arial', 12), bg="white").pack(pady=15)
        tk.Label(self, text=f"สถานะปัจจุบัน: {promise[4]}", fg="blue", font=('Arial', 10, 'bold'), bg="white").pack()
        
        tk.Label(self, text="--- ประวัติความคืบหน้า ---", font=('Arial', 10, 'bold'), bg="white").pack(pady=10)
        for u in updates:
            tk.Label(self, text=f"• {u[2]}: {u[3]}", bg="white", wraplength=500, justify="left").pack(anchor="w", padx=50)

        if is_admin and promise[4] != "เงียบหาย":
            tk.Button(self, text="+ อัปเดตความคืบหน้า", bg="#28a745", fg="white", 
                      command=lambda: self.controller.show_update_form(promise[0])).pack(pady=20)


class UpdateProgressView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

    def display(self, pid):
        for w in self.winfo_children(): w.destroy()
        tk.Label(self, text=f"บันทึกความคืบหน้า (ID: {pid})", font=('Arial', 12, 'bold')).pack(pady=20)
        tk.Label(self, text="วันที่ (YYYY-MM-DD):").pack()
        self.ent_date = tk.Entry(self); self.ent_date.insert(0, "2026-02-07"); self.ent_date.pack()
        tk.Label(self, text="รายละเอียดความคืบหน้า:").pack()
        self.txt_desc = tk.Text(self, height=5, width=40); self.txt_desc.pack(pady=10)
        
        tk.Button(self, text="บันทึกข้อมูล", bg="#007bff", fg="white", 
                  command=lambda: self.controller.submit_update(pid, self.ent_date.get(), self.txt_desc.get("1.0","end-1c"))).pack()
        tk.Button(self, text="ยกเลิก", command=lambda: self.controller.view_promise_details(pid)).pack(pady=5)


class PoliticiansView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

    def display(self, pols):
        for w in self.winfo_children(): w.destroy()
        tk.Label(self, text="👥 รายชื่อนักการเมือง", font=('Arial', 14, 'bold')).pack(pady=10)
        for p in pols:
            f = tk.Frame(self, pady=5)
            f.pack(fill="x", padx=50)
            tk.Label(f, text=f"{p[1]} ({p[2]})", font=('Arial', 11)).pack(side="left")
            tk.Button(f, text="ดูคำสัญญา", command=lambda pid=p[0]: self.controller.view_politician_promises(pid)).pack(side="right")
        tk.Button(self, text="กลับหน้าหลัก", command=self.controller.index).pack(pady=20)


class LoginView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        tk.Label(self, text="🔑 ระบบยืนยันตัวตน", font=('Arial', 14, 'bold')).pack(pady=40)
        tk.Label(self, text="Username (admin):").pack()
        self.u = tk.Entry(self); self.u.insert(0, "admin"); self.u.pack()
        tk.Label(self, text="Password (1234):").pack()
        self.p = tk.Entry(self, show="*"); self.p.insert(0, "1234"); self.p.pack()
        tk.Button(self, text="Login", command=lambda: controller.attempt_login(self.u.get(), self.p.get())).pack(pady=10)
        tk.Button(self, text="เข้าใช้งานทั่วไป", command=controller.index, relief="flat").pack()

class TrackerView(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Politician Promise Tracker MVC")
        self.geometry("850x650")
        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        self.frames = {}

    def set_controller(self, controller):
        self.controller = controller
        for F in (AllPromisesView, PromiseDetailView, UpdateProgressView, PoliticiansView, LoginView):
            f = F(self.container, self.controller)
            self.frames[F] = f
            f.grid(row=0, column=0, sticky="nsew")

    def show_all_promises(self, data):
        f = self.frames[AllPromisesView]
        for i in f.tree.get_children(): f.tree.delete(i)
        for d in data: f.tree.insert('', 'end', values=d)
        f.tkraise()

    def show_details(self, p, u, admin): self.frames[PromiseDetailView].display(p, u, admin); self.frames[PromiseDetailView].tkraise()
    def show_update(self, pid): self.frames[UpdateProgressView].display(pid); self.frames[UpdateProgressView].tkraise()
    def show_politicians(self, pols): self.frames[PoliticiansView].display(pols); self.frames[PoliticiansView].tkraise()
    def show_login(self): self.frames[LoginView].tkraise()