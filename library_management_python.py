import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error
from datetime import date, timedelta
from ttkthemes import ThemedTk # <-- Import ThemedTk

# --- Database Connection ---
def create_connection(host_name, user_name, user_password, db_name):
    """ Create a database connection to a MySQL database """
    connection = None
    try:
        connection = mysql.connector.connect(
            host=host_name,
            user=user_name,
            passwd=user_password,
            database=db_name
        )
    except Error as e:
        messagebox.showerror("Connection Error", f"Failed to connect to database: {e}\n\nPlease ensure your database is running and credentials are correct in the script.")
        # Exit if connection fails
        exit()
    return connection

# --- Main Application Class ---
# --- Main Application Class ---
class LibraryApp:
    def __init__(self, root, db_connection):
        self.connection = db_connection
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("1300x750")

        # --- Style Configuration ---
        style = ttk.Style(self.root)
        style.theme_use("arc") 
        
        style.configure("TNotebook.Tab", font=("Helvetica", 12), padding=[12, 6])
        style.configure("TButton", font=("Helvetica", 10, "bold"), padding=6)
        style.configure("Treeview", font=("Helvetica", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Helvetica", 11, "bold"))
        style.configure("TLabel", font=("Helvetica", 11))
        style.configure("Header.TLabel", font=("Helvetica", 18, "bold"))
        style.configure("Stat.TLabel", font=("Helvetica", 14))
        
        # --- Main Layout (Tabbed Interface) ---
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(pady=15, padx=15, expand=True, fill="both")

        # --- Status Bar (CORRECTED: Moved before tab creation) ---
        self.status_bar = tk.Label(root, text="Status: Initializing...", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        # --- Create Tabs ---
        self.create_dashboard_tab() 
        self.create_books_tab()
        self.create_members_tab()
        self.create_loans_tab()
        
        # Update status bar after everything is loaded
        self.status_bar.config(text="Status: Connected Successfully")
    def create_dashboard_tab(self):
        dashboard_frame = ttk.Frame(self.notebook, padding="20")
        self.notebook.add(dashboard_frame, text='Dashboard')
        
        header_label = ttk.Label(dashboard_frame, text="Library Overview", style="Header.TLabel")
        header_label.pack(pady=(10, 30))

        stats_frame = ttk.Frame(dashboard_frame)
        stats_frame.pack(expand=True)

        self.total_books_label = ttk.Label(stats_frame, text="Total Books: -", style="Stat.TLabel")
        self.total_books_label.grid(row=0, column=0, padx=50, pady=20, sticky="w")
        
        self.unique_titles_label = ttk.Label(stats_frame, text="Unique Titles: -", style="Stat.TLabel")
        self.unique_titles_label.grid(row=0, column=1, padx=50, pady=20, sticky="w")
        
        self.total_members_label = ttk.Label(stats_frame, text="Total Members: -", style="Stat.TLabel")
        self.total_members_label.grid(row=1, column=0, padx=50, pady=20, sticky="w")
        
        self.on_loan_label = ttk.Label(stats_frame, text="Books on Loan: -", style="Stat.TLabel")
        self.on_loan_label.grid(row=1, column=1, padx=50, pady=20, sticky="w")
        
        refresh_button = ttk.Button(dashboard_frame, text="Refresh Stats", command=self.update_dashboard_stats)
        refresh_button.pack(pady=40)
        
        # Load initial stats
        self.update_dashboard_stats()

    def update_dashboard_stats(self):
        try:
            total_books_q = self.execute_read_query("SELECT SUM(quantity) as total FROM books")
            unique_titles_q = self.execute_read_query("SELECT COUNT(book_id) as total FROM books")
            total_members_q = self.execute_read_query("SELECT COUNT(member_id) as total FROM members")
            on_loan_q = self.execute_read_query("SELECT COUNT(loan_id) as total FROM loans WHERE return_date IS NULL")

            self.total_books_label.config(text=f"Total Books: {total_books_q[0]['total'] or 0}")
            self.unique_titles_label.config(text=f"Unique Titles: {unique_titles_q[0]['total'] or 0}")
            self.total_members_label.config(text=f"Total Members: {total_members_q[0]['total'] or 0}")
            self.on_loan_label.config(text=f"Books on Loan: {on_loan_q[0]['total'] or 0}")
            self.status_bar.config(text="Status: Dashboard refreshed.")
        except Exception as e:
            self.status_bar.config(text=f"Error refreshing dashboard: {e}")


    # --- General Tab Creation Helper ---
    def create_tab_frame(self, tab_name):
        frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(frame, text=tab_name)
        
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(side=tk.TOP, fill=tk.X, pady=(0, 10))
        
        tree_frame = ttk.Frame(frame)
        tree_frame.pack(expand=True, fill="both")
        
        return frame, btn_frame, tree_frame

    def create_books_tab(self):
        frame, btn_frame, tree_frame = self.create_tab_frame("Books Management")
        
        self.books_tree = self.create_treeview(tree_frame, ("ID", "Title", "Author", "Genre", "Year", "Qty"))
        self.books_tree.bind("<Double-1>", self.on_book_double_click)

        ttk.Button(btn_frame, text="Add Book", command=self.open_add_book_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Edit Selected", command=self.open_edit_book_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete Selected", command=self.delete_book).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Search", command=self.open_search_book_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Refresh List", command=self.list_all_books).pack(side=tk.RIGHT, padx=5)
        
        self.list_all_books()

    def create_members_tab(self):
        frame, btn_frame, tree_frame = self.create_tab_frame("Members Management")

        self.members_tree = self.create_treeview(tree_frame, ("ID", "Name", "Email", "Phone"))
        self.members_tree.bind("<Double-1>", self.on_member_double_click)

        ttk.Button(btn_frame, text="Add Member", command=self.open_add_member_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Edit Selected", command=self.open_edit_member_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Delete Selected", command=self.delete_member).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Refresh List", command=self.list_all_members).pack(side=tk.RIGHT, padx=5)

        self.list_all_members()

    def create_loans_tab(self):
        frame, btn_frame, tree_frame = self.create_tab_frame("Loans Management")

        # --- MODIFIED: Added Fine column ---
        self.loans_tree = self.create_treeview(tree_frame, ("Loan ID", "Book Title", "Member Name", "Loan Date", "Due Date", "Days Overdue", "Fine (₹)"))
        
        ttk.Button(btn_frame, text="Issue Book", command=self.open_issue_book_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Return Book", command=self.open_return_book_window).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Show Overdue", command=self.list_overdue_books).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Show All Current Loans", command=self.list_borrowed_books).pack(side=tk.RIGHT, padx=5)

        self.list_borrowed_books()

    def create_treeview(self, parent, columns):
        tree = ttk.Treeview(parent, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            if col == "Title" or col == "Book Title":
                tree.column(col, anchor="w", width=250)
            elif col == "Author" or col == "Member Name":
                tree.column(col, anchor="w", width=180)
            else:
                tree.column(col, anchor="center", width=100)
        
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side='right', fill='y')
        tree.pack(expand=True, fill='both')
        return tree

    # --- Database Query Wrappers ---
    def execute_read_query(self, query, data=None):
        cursor = self.connection.cursor(dictionary=True)
        try:
            cursor.execute(query, data or ())
            return cursor.fetchall()
        except Error as e:
            messagebox.showerror("Database Error", f"An error occurred: {e}")
            return None

    def execute_query(self, query, data=None):
        try:
            cursor = self.connection.cursor()
            cursor.execute(query, data or ())
            self.connection.commit()
            return True
        except Error as e:
            messagebox.showerror("Database Error", f"An error occurred: {e}")
            self.connection.rollback()
            return False

    # --- Core Functionality ---
    def clear_treeview(self, tree):
        for item in tree.get_children():
            tree.delete(item)

    def list_all_books(self):
        self.clear_treeview(self.books_tree)
        query = "SELECT book_id, title, author, genre, publication_year, quantity FROM books ORDER BY title"
        books = self.execute_read_query(query)
        if books:
            for book in books:
                self.books_tree.insert("", "end", values=list(book.values()))

    def list_all_members(self):
        self.clear_treeview(self.members_tree)
        query = "SELECT member_id, name, email, phone FROM members ORDER BY name"
        members = self.execute_read_query(query)
        if members:
            for member in members:
                self.members_tree.insert("", "end", values=list(member.values()))

    # --- MODIFIED: Loans list now shows fines ---
    def list_borrowed_books(self):
        self.clear_treeview(self.loans_tree)
        query = """
        SELECT l.loan_id, b.title, m.name, l.loan_date, l.due_date
        FROM loans l
        JOIN books b ON l.book_id = b.book_id
        JOIN members m ON l.member_id = m.member_id
        WHERE l.return_date IS NULL ORDER BY l.due_date
        """
        borrowed_books = self.execute_read_query(query)
        if borrowed_books:
            fine_rate = 1 # Fine per day (e.g., ₹1)
            for item in borrowed_books:
                days_overdue = 0
                fine = 0.0
                if item['due_date'] < date.today():
                    days_overdue = (date.today() - item['due_date']).days
                    fine = days_overdue * fine_rate
                
                values = list(item.values()) + [days_overdue if days_overdue > 0 else 'N/A', f"{fine:.2f}" if fine > 0 else 'N/A']
                self.loans_tree.insert("", "end", values=values)
    
    def list_overdue_books(self):
        self.clear_treeview(self.loans_tree)
        query = """
        SELECT l.loan_id, b.title, m.name, l.loan_date, l.due_date
        FROM loans l
        JOIN books b ON l.book_id = b.book_id
        JOIN members m ON l.member_id = m.member_id
        WHERE l.return_date IS NULL AND l.due_date < CURDATE() ORDER BY l.due_date
        """
        overdue_books = self.execute_read_query(query)
        if not overdue_books:
            messagebox.showinfo("Info", "No overdue books found.")
        else:
            fine_rate = 1 # Fine per day
            for item in overdue_books:
                days_overdue = (date.today() - item['due_date']).days
                fine = days_overdue * fine_rate
                values = list(item.values()) + [days_overdue, f"{fine:.2f}"]
                self.loans_tree.insert("", "end", values=values)

    # --- Delete Actions ---
    def delete_book(self):
        selected_item = self.books_tree.focus()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a book to delete.")
            return
        
        book_details = self.books_tree.item(selected_item)
        book_id = book_details['values'][0]
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete book ID {book_id}? This is irreversible."):
            query = "DELETE FROM books WHERE book_id = %s"
            if self.execute_query(query, (book_id,)):
                messagebox.showinfo("Success", "Book deleted successfully.")
                self.list_all_books()
                self.update_dashboard_stats()

    def delete_member(self):
        selected_item = self.members_tree.focus()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a member to delete.")
            return

        member_details = self.members_tree.item(selected_item)
        member_id = member_details['values'][0]
        
        loan_check_query = "SELECT COUNT(*) as count FROM loans WHERE member_id = %s AND return_date IS NULL"
        result = self.execute_read_query(loan_check_query, (member_id,))
        if result and result[0]['count'] > 0:
            messagebox.showerror("Error", "Cannot delete member. They have active loans.")
            return

        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete member ID {member_id}?"):
            query = "DELETE FROM members WHERE member_id = %s"
            if self.execute_query(query, (member_id,)):
                messagebox.showinfo("Success", "Member deleted successfully.")
                self.list_all_members()
                self.update_dashboard_stats()
    
    # --- Double-Click Handlers ---
    def on_book_double_click(self, event): self.open_edit_book_window()
    def on_member_double_click(self, event): self.open_edit_member_window()

    # --- Window Openers ---
    def open_add_book_window(self):
        self.create_form_window("Add New Book", {
            "Title": "", "Author": "", "Genre": "", "Publication Year": "", "Quantity": ""
        }, self.add_book_action)

    def open_edit_book_window(self):
        selected_item = self.books_tree.focus()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a book to edit.")
            return
        
        book_details = self.books_tree.item(selected_item)['values']
        initial_data = {
            "Title": book_details[1], "Author": book_details[2], "Genre": book_details[3],
            "Publication Year": book_details[4], "Quantity": book_details[5]
        }
        self.create_form_window("Edit Book", initial_data, lambda entries, win: self.edit_book_action(entries, win, book_details[0]))

    def open_add_member_window(self):
        self.create_form_window("Add New Member", {"Name": "", "Email": "", "Phone": ""}, self.add_member_action)

    def open_edit_member_window(self):
        selected_item = self.members_tree.focus()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a member to edit.")
            return
            
        member_details = self.members_tree.item(selected_item)['values']
        initial_data = {"Name": member_details[1], "Email": member_details[2], "Phone": member_details[3]}
        self.create_form_window("Edit Member", initial_data, lambda entries, win: self.edit_member_action(entries, win, member_details[0]))

    def open_issue_book_window(self):
        self.create_form_window("Issue Book", {"Book ID": "", "Member ID": ""}, self.issue_book_action)

    def open_return_book_window(self):
       self.create_form_window("Return Book", {"Loan ID": ""}, self.return_book_action)

    def open_search_book_window(self):
        self.create_form_window("Search Book", {"Title or Author": ""}, self.search_book_action)

    # --- MODIFIED: Form window uses grid for better layout ---
    def create_form_window(self, title, fields, action_callback):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("450x350")
        win.transient(self.root) # Keep window on top
        win.grab_set() # Modal
        
        form_frame = ttk.Frame(win, padding="20")
        form_frame.pack(expand=True, fill="both")

        entries = {}
        for i, (label_text, initial_value) in enumerate(fields.items()):
            label = ttk.Label(form_frame, text=label_text)
            label.grid(row=i, column=0, sticky="w", padx=5, pady=8)
            
            entry = ttk.Entry(form_frame, width=40)
            entry.grid(row=i, column=1, sticky="ew", padx=5, pady=8)
            entry.insert(0, initial_value)
            entries[label_text] = entry
        
        form_frame.grid_columnconfigure(1, weight=1)

        submit_btn = ttk.Button(form_frame, text="Submit", command=lambda: action_callback(entries, win))
        submit_btn.grid(row=len(fields), column=0, columnspan=2, pady=20)

    # --- Form Action Callbacks ---
    def add_book_action(self, entries, window):
        try:
            data = (entries["Title"].get().strip(), entries["Author"].get().strip(), entries["Genre"].get().strip(), 
                    int(entries["Publication Year"].get()), int(entries["Quantity"].get()))
            if not all(data[0:3]): messagebox.showerror("Input Error", "Title and Author cannot be empty."); return
            query = "INSERT INTO books (title, author, genre, publication_year, quantity) VALUES (%s, %s, %s, %s, %s)"
            if self.execute_query(query, data):
                messagebox.showinfo("Success", "Book added successfully!"); self.list_all_books(); self.update_dashboard_stats(); window.destroy()
        except ValueError: messagebox.showerror("Input Error", "Year and Quantity must be valid numbers.")

    def edit_book_action(self, entries, window, book_id):
        try:
            data = (entries["Title"].get().strip(), entries["Author"].get().strip(), entries["Genre"].get().strip(), 
                    int(entries["Publication Year"].get()), int(entries["Quantity"].get()), book_id)
            if not all(data[0:3]): messagebox.showerror("Input Error", "Title and Author cannot be empty."); return
            query = "UPDATE books SET title=%s, author=%s, genre=%s, publication_year=%s, quantity=%s WHERE book_id=%s"
            if self.execute_query(query, data):
                messagebox.showinfo("Success", "Book updated successfully!"); self.list_all_books(); self.update_dashboard_stats(); window.destroy()
        except ValueError: messagebox.showerror("Input Error", "Year and Quantity must be valid numbers.")

    def add_member_action(self, entries, window):
        data = (entries["Name"].get().strip(), entries["Email"].get().strip(), entries["Phone"].get().strip())
        if not all(data): messagebox.showerror("Input Error", "All fields are required."); return
        query = "INSERT INTO members (name, email, phone) VALUES (%s, %s, %s)"
        if self.execute_query(query, data):
            messagebox.showinfo("Success", "Member added successfully!"); self.list_all_members(); self.update_dashboard_stats(); window.destroy()

    def edit_member_action(self, entries, window, member_id):
        data = (entries["Name"].get().strip(), entries["Email"].get().strip(), entries["Phone"].get().strip(), member_id)
        if not all(data[0:3]): messagebox.showerror("Input Error", "All fields are required."); return
        query = "UPDATE members SET name=%s, email=%s, phone=%s WHERE member_id=%s"
        if self.execute_query(query, data):
            messagebox.showinfo("Success", "Member updated successfully!"); self.list_all_members(); window.destroy()

    def issue_book_action(self, entries, window):
        try:
            book_id, member_id = int(entries["Book ID"].get()), int(entries["Member ID"].get())
            book_data = self.execute_read_query("SELECT quantity FROM books WHERE book_id = %s", (book_id,))
            if not book_data or book_data[0]['quantity'] <= 0:
                messagebox.showwarning("Warning", "Book is not available or does not exist."); return

            loan_date, due_date = date.today(), date.today() + timedelta(days=14)
            issue_query = "INSERT INTO loans (book_id, member_id, loan_date, due_date) VALUES (%s, %s, %s, %s)"
            update_qty_query = "UPDATE books SET quantity = quantity - 1 WHERE book_id = %s"

            if self.execute_query(issue_query, (book_id, member_id, loan_date, due_date)) and \
               self.execute_query(update_qty_query, (book_id,)):
                messagebox.showinfo("Success", "Book issued successfully!"); self.list_borrowed_books(); self.update_dashboard_stats(); window.destroy()
        except ValueError: messagebox.showerror("Input Error", "Book ID and Member ID must be valid numbers.")

    def return_book_action(self, entries, window):
        try:
            loan_id = int(entries["Loan ID"].get())
            loan_data = self.execute_read_query("SELECT book_id, return_date, due_date FROM loans WHERE loan_id = %s", (loan_id,))
            if not loan_data: messagebox.showwarning("Warning", "Invalid Loan ID."); return
            if loan_data[0]['return_date'] is not None: messagebox.showinfo("Info", "This book has already been returned."); return

            # Check for fine
            due_date = loan_data[0]['due_date']
            if due_date < date.today():
                days_overdue = (date.today() - due_date).days
                fine = days_overdue * 1 # Fine rate
                messagebox.showinfo("Fine Due", f"This book is {days_overdue} day(s) overdue.\nFine due: ₹{fine:.2f}")

            book_id = loan_data[0]['book_id']
            update_loan_query = "UPDATE loans SET return_date = %s WHERE loan_id = %s"
            update_qty_query = "UPDATE books SET quantity = quantity + 1 WHERE book_id = %s"
            if self.execute_query(update_loan_query, (date.today(), loan_id)) and \
               self.execute_query(update_qty_query, (book_id,)):
                messagebox.showinfo("Success", "Book returned successfully!"); self.list_borrowed_books(); self.update_dashboard_stats(); window.destroy()
        except ValueError: messagebox.showerror("Input Error", "Loan ID must be a number.")

    def search_book_action(self, entries, window):
        search_term = entries["Title or Author"].get().strip()
        query = "SELECT book_id, title, author, genre, publication_year, quantity FROM books WHERE title LIKE %s OR author LIKE %s"
        data = (f"%{search_term}%", f"%{search_term}%")
        results = self.execute_read_query(query, data)
        
        if not results:
            messagebox.showinfo("No Results", f"No books found for '{search_term}'.")
        else:
            self.clear_treeview(self.books_tree)
            for book in results:
                self.books_tree.insert("", "end", values=list(book.values()))
        window.destroy()

# --- Main Execution ---
if __name__ == '__main__':
    db_connection = create_connection(
        "localhost", 
        "root",         # Your MySQL username
        "123456789",       # Your MySQL password
        "library_db"
    )

    # ThemedTk is used instead of tk.Tk()
    root = ThemedTk(theme="arc") 
    app = LibraryApp(root, db_connection)
    
    def on_closing():
        if messagebox.askokcancel("Quit", "Do you want to exit the application?"):
            db_connection.close()
            print("Database connection closed.")
            root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()