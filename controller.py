from tkinter import messagebox

class TrackerController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.is_admin = False 

    def index(self):
        self.view.show_all_promises(self.model.get_all_promises())

    def view_promise_details(self, pid):
        p, u = self.model.get_promise_details(pid)
        self.view.show_details(p, u, self.is_admin)

    def show_update_form(self, pid):
        if not self.is_admin:
            messagebox.showwarning("เตือน", "เฉพาะผู้ดูแลระบบเท่านั้น")
            return
        self.view.show_update(pid)

    def submit_update(self, pid, date, desc):
        if not desc.strip(): return
        ok, msg = self.model.add_update(pid, date, desc)
        if ok:
            messagebox.showinfo("สำเร็จ", msg)
            self.view_promise_details(pid) 
        else:
            messagebox.showerror("ผิดพลาด", msg)

    def list_politicians(self):
        self.view.show_politicians(self.model.get_all_politicians())

    def view_politician_promises(self, pid):
        self.view.show_all_promises(self.model.get_politician_promises(pid))

    def show_login(self): self.view.show_login()

    def attempt_login(self, u, p):
        if u == "admin" and p == "1234":
            self.is_admin = True
            messagebox.showinfo("Login", "ยินดีต้อนรับ ผู้ดูแลระบบ")
            self.index()
        else:
            messagebox.showerror("Error", "Username หรือ Password ผิด")