import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, timedelta


# PHẦN 1: ĐỊNH NGHĨA CLASS (OOP DESIGN)

class Book:
    def __init__(self, book_id, title, author, category, status="Available"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.status = status


class User:
    def __init__(self, username, password, role, full_name):
        self.username = username
        self.password = password
        self.role = role
        self.full_name = full_name


class Member(User):
    def __init__(self, member_id, username, password, full_name, email):
        super().__init__(username, password, "Member", full_name)
        self.member_id = member_id
        self.email = email


class Librarian(User):
    def __init__(self, username, password, full_name):
        super().__init__(username, password, "Librarian", full_name)


class Loan:
    def __init__(self, loan_id, book_id, member_id, borrow_date, due_date, status="Ongoing"):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.borrow_date = borrow_date
        self.due_date = due_date
        self.status = status


# PHẦN 2: DỮ LIỆU MẪU (OBJECTS)

# 1. Sách
library_books = [
    Book(1, "Harry Potter", "J.K. Rowling", "Fantasy"),
    Book(2, "Clean Code", "Robert C. Martin", "IT", "Borrowed"),
    Book(3, "Dế Mèn Phiêu Lưu Ký", "Tô Hoài", "Fiction"),
    Book(4, "Data Structures", "Unknown", "IT")
]

# 2. Users
system_users = []
system_users.append(User("admin", "123", "Admin", "Administrator"))
system_users.append(Librarian("lib1", "123", "Nguyen Van Lib"))
system_users.append(Member(101, "user1", "123", "Nguyen Van A", "a@gmail.com"))
system_users.append(Member(102, "user2", "123", "Tran Thi B", "b@gmail.com"))

# 3. Phiếu mượn
loans_list = [
    Loan(1, 2, 101, "2023-10-01", "2023-10-15")
]


# PHẦN 3: GIAO DIỆN CHÍNH (GUI)

class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System - Group 9 (Final OOP)")
        self.geometry("1100x750")
        self.current_user = None

        self.container = tk.Frame(self)
        self.container.pack(fill="both", expand=True)
        self.show_login_screen()

    def clear_screen(self):
        for w in self.container.winfo_children(): w.destroy()

    # AUTHENTICATION
    def show_login_screen(self):
        self.clear_screen()
        frame = tk.Frame(self.container)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="LIBRARY SYSTEM", font=("Arial", 20, "bold")).pack(pady=20)
        tk.Label(frame, text="Username:").pack(anchor="w");
        self.entry_user = tk.Entry(frame, width=30);
        self.entry_user.pack(pady=5)

        tk.Label(frame, text="Password:").pack(anchor="w");
        self.entry_pass = tk.Entry(frame, show="*", width=30);
        self.entry_pass.pack(pady=5)

        # Nút Login
        tk.Button(frame, text="LOGIN", command=self.login_action, bg="#4CAF50", fg="white", width=20).pack(pady=10)

        tk.Button(frame, text="🔍 Search as Guest", command=self.show_guest_interface, relief="groove", width=20).pack(
            pady=5)

        tk.Button(frame, text="Register New Account", command=self.show_register_screen, relief="flat", fg="blue").pack(
            pady=5)
        tk.Label(frame, text="(Test: admin/123, lib1/123, user1/123)", fg="gray").pack(pady=10)

    def login_action(self):
        u_in, p_in = self.entry_user.get(), self.entry_pass.get()
        found_user = next((u for u in system_users if u.username == u_in and u.password == p_in), None)

        if found_user:
            self.current_user = found_user
            messagebox.showinfo("Success", f"Welcome {found_user.role}: {found_user.full_name}")
            if found_user.role == "Admin":
                self.show_admin_interface()
            elif found_user.role == "Librarian":
                self.show_librarian_interface()
            elif found_user.role == "Member":
                self.show_member_interface()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    def show_register_screen(self):
        self.clear_screen()
        frame = tk.Frame(self.container)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="REGISTER MEMBER", font=("Arial", 16, "bold")).pack(pady=15)

        tk.Label(frame, text="Username:").pack(anchor="w")
        self.reg_user = tk.Entry(frame, width=30);
        self.reg_user.pack(pady=5)

        tk.Label(frame, text="Password:").pack(anchor="w")
        self.reg_pass = tk.Entry(frame, show="*", width=30);
        self.reg_pass.pack(pady=5)

        tk.Label(frame, text="Full Name:").pack(anchor="w")
        self.reg_name = tk.Entry(frame, width=30);
        self.reg_name.pack(pady=5)

        tk.Button(frame, text="Sign Up", command=self.perform_register, bg="#2196F3", fg="white", width=15).pack(
            pady=20)
        tk.Button(frame, text="Back", command=self.show_login_screen).pack()

    def perform_register(self):
        u, p, fname = self.reg_user.get(), self.reg_pass.get(), self.reg_name.get()
        if not u or not p or not fname: return messagebox.showerror("Error", "All fields required!")

        if any(user.username == u for user in system_users):
            return messagebox.showerror("Error", "Username exists!")

        new_id = 100 + len([u for u in system_users if isinstance(u, Member)]) + 1
        system_users.append(Member(new_id, u, p, fname, ""))
        messagebox.showinfo("Success", "Account created! Please Login.");
        self.show_login_screen()

    # GUEST INTERFACE (Chế độ Khách)
    def show_guest_interface(self):
        self.clear_screen()
        # Header riêng cho khách
        f = tk.Frame(self.container, bg="#9E9E9E", height=50);
        f.pack(fill="x")
        tk.Label(f, text="GUEST SEARCH PORTAL", bg="#9E9E9E", fg="white", font=("Arial", 12, "bold")).pack(side="left",
                                                                                                           padx=10)
        tk.Button(f, text="Back to Login", command=self.show_login_screen).pack(side="right", padx=10)

        # Khu vực tìm kiếm
        search_frame = tk.Frame(self.container);
        search_frame.pack(fill="x", padx=10, pady=10)
        tk.Label(search_frame, text="Keyword:").pack(side="left")
        self.ent_search = tk.Entry(search_frame);
        self.ent_search.pack(side="left", padx=5)
        tk.Button(search_frame, text="Search", command=self.guest_search_book).pack(side="left")

        # Nút Mượn sách hiện thông báo
        tk.Button(search_frame, text="Request Borrow", bg="#FF9800", fg="white", command=self.guest_borrow_alert).pack(
            side="right")

        # Bảng hiển thị sách
        self.tree_books = ttk.Treeview(self.container, columns=("ID", "Title", "Author", "Status"), show="headings")
        for c in ("ID", "Title", "Author", "Status"): self.tree_books.heading(c, text=c)
        self.tree_books.pack(fill="both", expand=True, padx=10, pady=10)

        # Hiển thị toàn bộ sách ban đầu
        self.update_book_tree(library_books, self.tree_books)

    def guest_search_book(self):
        k = self.ent_search.get().lower()
        self.update_book_tree([b for b in library_books if k in b.title.lower()], self.tree_books)

    def guest_borrow_alert(self):
        messagebox.showinfo("Requirement", "You must register an account to borrow books!\nPlease go back and Sign Up.")

    # MEMBER INTERFACE
    def show_member_interface(self):
        self.clear_screen()
        self.create_header("MEMBER PORTAL", "#2196F3")
        nb = ttk.Notebook(self.container);
        nb.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_search = tk.Frame(nb);
        nb.add(self.tab_search, text=" Search & Borrow ")
        self.setup_member_search()

        self.tab_hist = tk.Frame(nb);
        nb.add(self.tab_hist, text=" My Loans ")
        self.setup_member_history()

    def setup_member_search(self):
        f = tk.Frame(self.tab_search);
        f.pack(fill="x", padx=10, pady=5)
        tk.Label(f, text="Keyword:").pack(side="left")
        self.ent_search = tk.Entry(f);
        self.ent_search.pack(side="left", padx=5)
        tk.Button(f, text="Search", command=self.search_book).pack(side="left")
        tk.Button(f, text="Request Borrow", bg="#FF9800", fg="white", command=self.req_borrow).pack(side="right")

        self.tree_books = ttk.Treeview(self.tab_search, columns=("ID", "Title", "Author", "Status"), show="headings")
        for c in ("ID", "Title", "Author", "Status"): self.tree_books.heading(c, text=c)
        self.tree_books.pack(fill="both", expand=True, padx=10)
        self.update_book_tree(library_books)

    def search_book(self):
        k = self.ent_search.get().lower()
        self.update_book_tree([b for b in library_books if k in b.title.lower()])

    def req_borrow(self):
        sel = self.tree_books.selection()
        if not sel: return
        val = self.tree_books.item(sel)['values']
        if val[3] == "Available":
            messagebox.showinfo("Info", "Request sent to Librarian!")
        else:
            messagebox.showerror("Error", "Book is not available!")

    def setup_member_history(self):
        cols = ("LoanID", "BookID", "Due", "Status")
        self.tree_hist = ttk.Treeview(self.tab_hist, columns=cols, show="headings")
        for c in cols: self.tree_hist.heading(c, text=c)
        self.tree_hist.pack(fill="both", expand=True, padx=10)
        tk.Button(self.tab_hist, text="Return Request",
                  command=lambda: messagebox.showinfo("Info", "Return request sent!")).pack(pady=5)

        if isinstance(self.current_user, Member):
            for l in loans_list:
                if l.member_id == self.current_user.member_id:
                    self.tree_hist.insert("", "end", values=(l.loan_id, l.book_id, l.due_date, l.status))

    # LIBRARIAN INTERFACE
    def show_librarian_interface(self):
        self.clear_screen()
        self.create_header("LIBRARIAN DASHBOARD", "#FF9800")
        nb = ttk.Notebook(self.container);
        nb.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_lib_books = tk.Frame(nb);
        nb.add(self.tab_lib_books, text=" Manage Books ")
        self.setup_lib_books()

        self.tab_lib_mems = tk.Frame(nb);
        nb.add(self.tab_lib_mems, text=" Manage Members ")
        self.setup_lib_members()

        self.tab_circ = tk.Frame(nb);
        nb.add(self.tab_circ, text=" Process Borrow/Return ")
        self.setup_lib_circulation()

    def setup_lib_books(self):
        f = tk.Frame(self.tab_lib_books);
        f.pack(fill="x", padx=10, pady=5)
        tk.Button(f, text="Add Book", bg="#4CAF50", fg="white", command=self.action_add_book).pack(side="left", padx=5)
        tk.Button(f, text="Delete Book", bg="#F44336", fg="white", command=self.action_del_book).pack(side="left",
                                                                                                      padx=5)

        cols = ("ID", "Title", "Author", "Status")
        self.tree_lib_books = ttk.Treeview(self.tab_lib_books, columns=cols, show="headings")
        for c in cols: self.tree_lib_books.heading(c, text=c)
        self.tree_lib_books.pack(fill="both", expand=True, padx=10)
        self.update_book_tree(library_books, self.tree_lib_books)

    def action_add_book(self):
        # 1. Nhập Tiêu đề sách
        title = simpledialog.askstring("Add New Book", "Enter Book Title:")
        if not title: return

        # 2. Nhập Tên Tác giả
        author = simpledialog.askstring("Add New Book", "Enter Author Name:")
        if not author: author = "Unknown"

        # 3. Nhập Thể loại
        category = simpledialog.askstring("Add New Book", "Enter Category (e.g., IT, Fiction):")
        if not category: category = "General"

        # 4. Tạo sách mới
        new_id = len(library_books) + 1
        new_book = Book(new_id, title, author, category)
        library_books.append(new_book)

        # 5. Refresh
        self.update_book_tree(library_books, self.tree_lib_books)
        messagebox.showinfo("Success", f"Book added:\n'{title}'\nAuthor: {author}\nCategory: {category}")

    def action_del_book(self):
        sel = self.tree_lib_books.selection()
        if sel:
            bid = self.tree_lib_books.item(sel)['values'][0]
            global library_books
            library_books = [b for b in library_books if b.book_id != bid]
            self.update_book_tree(library_books, self.tree_lib_books)
            messagebox.showinfo("Success", "Book deleted!")

    def setup_lib_members(self):
        f = tk.Frame(self.tab_lib_mems);
        f.pack(fill="x", padx=10, pady=5)
        tk.Button(f, text="Add Member", bg="#4CAF50", fg="white", command=self.action_add_mem).pack(side="left", padx=5)
        tk.Button(f, text="Delete Member", bg="#F44336", fg="white", command=self.action_del_mem).pack(side="left",
                                                                                                       padx=5)

        self.tree_mems = ttk.Treeview(self.tab_lib_mems, columns=("ID", "User", "Name"), show="headings")
        for c in ("ID", "User", "Name"): self.tree_mems.heading(c, text=c)
        self.tree_mems.pack(fill="both", expand=True, padx=10)
        self.refresh_mem_list()

    def refresh_mem_list(self):
        for i in self.tree_mems.get_children(): self.tree_mems.delete(i)
        for u in system_users:
            if isinstance(u, Member): self.tree_mems.insert("", "end", values=(u.member_id, u.username, u.full_name))

    def action_add_mem(self):
        # 1. Nhập Username
        u = simpledialog.askstring("Add Member", "Enter Username:")
        if not u: return  # Nếu bấm Cancel thì thoát

        # Kiểm tra xem Username đã tồn tại chưa
        if any(user.username == u for user in system_users):
            return messagebox.showerror("Error", "Username already exists!")

        # 2. Nhập Full Name
        fname = simpledialog.askstring("Add Member", "Enter Full Name:")
        if not fname: fname = "Unknown Member"  # Nếu không nhập thì để mặc định

        # 3. Tạo Member mới (Mặc định Password là "123")
        new_id = 200 + len(system_users)
        system_users.append(Member(new_id, u, "123", fname, ""))

        # 4. Refresh danh sách và thông báo
        self.refresh_mem_list()
        messagebox.showinfo("Success", f"Member added:\nUsername: {u}\nName: {fname}\nDefault Password: 123")

    def action_del_mem(self):
        sel = self.tree_mems.selection()
        if sel: messagebox.showinfo("Info", "Member deleted (simulated).")

    def setup_lib_circulation(self):
        f = tk.LabelFrame(self.tab_circ, text="Transaction Processing");
        f.pack(fill="x", padx=10, pady=10)
        tk.Label(f, text="Book ID:").pack(side="left");
        self.ent_bid = tk.Entry(f, width=5);
        self.ent_bid.pack(side="left", padx=5)
        tk.Label(f, text="Member ID:").pack(side="left");
        self.ent_mid = tk.Entry(f, width=5);
        self.ent_mid.pack(side="left", padx=5)

        tk.Button(f, text="ISSUE BOOK", bg="#2196F3", fg="white", command=self.lib_process_borrow).pack(side="left",
                                                                                                        padx=10)
        tk.Button(f, text="RETURN BOOK (Calculate Fine)", bg="#FF5722", fg="white",
                  command=self.lib_process_return).pack(side="left", padx=10)

    def lib_process_borrow(self):
        try:
            bid, mid = int(self.ent_bid.get()), int(self.ent_mid.get())
            book = next((b for b in library_books if b.book_id == bid), None)
            if book and book.status == "Available":
                new_loan_id = len(loans_list) + 1
                today = datetime.now().strftime("%Y-%m-%d")
                due = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
                loans_list.append(Loan(new_loan_id, bid, mid, today, due, "Ongoing"))
                book.status = "Borrowed"
                self.update_book_tree(library_books, self.tree_lib_books)
                messagebox.showinfo("Success", f"Book {bid} issued to Member {mid}.")
            else:
                messagebox.showerror("Error", "Book unavailable/Invalid ID")
        except:
            messagebox.showerror("Error", "Invalid Input")

    def lib_process_return(self):
        try:
            bid = int(self.ent_bid.get())
            loan = next((l for l in loans_list if l.book_id == bid and l.status == "Ongoing"), None)
            if loan:
                due = datetime.strptime(loan.due_date, "%Y-%m-%d")
                if datetime.now() > due:
                    messagebox.showwarning("OVERDUE", "Late Return! Penalty: 5000 VND.")
                else:
                    messagebox.showinfo("Success", "Returned on time.")
                loan.status = "Returned"
                book = next((b for b in library_books if b.book_id == bid), None)
                if book: book.status = "Available"
                self.update_book_tree(library_books, self.tree_lib_books)
            else:
                messagebox.showerror("Error", "No active loan found.")
        except:
            messagebox.showerror("Error", "Invalid ID")

    # --- ADMIN INTERFACE (FULL FEATURES) ---
    def show_admin_interface(self):
        self.clear_screen()
        self.create_header("ADMIN DASHBOARD", "#607D8B")
        nb = ttk.Notebook(self.container);
        nb.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_admin_libs = tk.Frame(nb);
        nb.add(self.tab_admin_libs, text=" Manage Librarians ")
        self.setup_admin_librarians()

        self.tab_admin_users = tk.Frame(nb);
        nb.add(self.tab_admin_users, text=" Manage Users ")
        self.setup_admin_users()

    def setup_admin_librarians(self):
        f = tk.LabelFrame(self.tab_admin_libs, text="Hire New Librarian")
        f.pack(fill="x", padx=10, pady=10)
        tk.Label(f, text="Username:").pack(side="left")
        self.ent_lib_user = tk.Entry(f);
        self.ent_lib_user.pack(side="left", padx=5)
        tk.Label(f, text="Full Name:").pack(side="left")
        self.ent_lib_name = tk.Entry(f);
        self.ent_lib_name.pack(side="left", padx=5)
        tk.Button(f, text="Create", bg="#4CAF50", fg="white", command=self.create_librarian).pack(side="left", padx=10)
        tk.Button(f, text="Fire Selected", bg="#F44336", fg="white", command=self.delete_user_admin).pack(side="right",
                                                                                                          padx=10)

        cols = ("Username", "Full Name", "Role")
        self.tree_libs = ttk.Treeview(self.tab_admin_libs, columns=cols, show="headings")
        for c in cols: self.tree_libs.heading(c, text=c)
        self.tree_libs.pack(fill="both", expand=True, padx=10)
        self.refresh_admin_trees()

    def setup_admin_users(self):
        f = tk.Frame(self.tab_admin_users);
        f.pack(fill="x", padx=10, pady=5)
        tk.Button(f, text="Delete Selected", bg="#F44336", fg="white", command=self.delete_user_admin).pack(
            side="right", padx=10)

        cols = ("ID", "Username", "Full Name", "Email")
        self.tree_users = ttk.Treeview(self.tab_admin_users, columns=cols, show="headings")
        for c in cols: self.tree_users.heading(c, text=c)
        self.tree_users.pack(fill="both", expand=True, padx=10)
        self.refresh_admin_trees()

    def create_librarian(self):
        u, fname = self.ent_lib_user.get(), self.ent_lib_name.get()
        if u and fname:
            if any(user.username == u for user in system_users): return messagebox.showerror("Error", "Exists!")
            system_users.append(Librarian(u, "123", fname))
            self.refresh_admin_trees();
            messagebox.showinfo("Success", f"Created Librarian '{u}'")
        else:
            messagebox.showerror("Error", "Fill all fields")

    def delete_user_admin(self):
        # Check tab nao dang active
        if hasattr(self, 'tree_libs') and self.tree_libs.selection():
            sel = self.tree_libs.selection()
            u_name = self.tree_libs.item(sel)['values'][0]
            if u_name == self.current_user.username: return messagebox.showerror("Error", "Cannot delete yourself")
            global system_users
            system_users = [u for u in system_users if u.username != u_name]
            self.refresh_admin_trees();
            messagebox.showinfo("Success", "Deleted")
            return

        if hasattr(self, 'tree_users') and self.tree_users.selection():
            sel = self.tree_users.selection()
            u_name = self.tree_users.item(sel)['values'][1]
            system_users = [u for u in system_users if u.username != u_name]
            self.refresh_admin_trees();
            messagebox.showinfo("Success", "Deleted")
            return

        messagebox.showwarning("Warning", "Select a user to delete")

    def refresh_admin_trees(self):
        if hasattr(self, 'tree_libs') and self.tree_libs.winfo_exists():
            for i in self.tree_libs.get_children(): self.tree_libs.delete(i)
            for u in system_users:
                if isinstance(u, Librarian): self.tree_libs.insert("", "end", values=(u.username, u.full_name, u.role))

        if hasattr(self, 'tree_users') and self.tree_users.winfo_exists():
            for i in self.tree_users.get_children(): self.tree_users.delete(i)
            for u in system_users:
                if isinstance(u, Member): self.tree_users.insert("", "end",
                                                                 values=(u.member_id, u.username, u.full_name, u.email))

    # UTILS
    def create_header(self, text, color):
        f = tk.Frame(self.container, bg=color, height=50);
        f.pack(fill="x")
        tk.Label(f, text=text, bg=color, fg="white", font=("Arial", 12, "bold")).pack(side="left", padx=10)
        tk.Button(f, text="Logout", command=self.show_login_screen).pack(side="right", padx=10)

    def update_book_tree(self, b_list, tree=None):
        if tree is None:
            if hasattr(self, 'tree_books'):
                tree = self.tree_books
            else:
                return  # Tranh loi khi chua khoi tao

        # Xoa du lieu cu
        for i in tree.get_children(): tree.delete(i)
        # Them du lieu moi
        for b in b_list: tree.insert("", "end", values=(b.book_id, b.title, b.author, b.status))


if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()