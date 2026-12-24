
from tkinter import *
from tkinter import ttk
from db_script import conn

def customer_list():

    cust_list = Tk()
    cust_list.title("Customer Record")
    cust_list.geometry("1000x600+180+80")
    cust_list.configure(bg="#F1F5F9")
    cust_list.resizable(False, False)

    # Main Frame

    main_frame = Frame(
        cust_list,
        bg="#FFFFFF",
        padx=25,
        pady=25
    )
    main_frame.pack(padx=30, pady=30, fill=BOTH, expand=True)

    # Heading

    l = Label(
        main_frame,
        text="Customer Records",
        font=("Segoe UI", 25, "bold"),
        bg="#FFFFFF",
        fg="#243B53"
    )
    l.pack(pady=(5, 25))

    # Treeview Styling

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Treeview",
        font=("Segoe UI", 11),
        rowheight=35,
        background="#F8FAFC",
        foreground="#243B53",
        fieldbackground="#F8FAFC"
    )

    style.configure(
        "Treeview.Heading",
        font=("Segoe UI", 11, "bold"),
        background="#DCE8F3",
        foreground="#243B53",
        padding=10
    )

    style.map(
        "Treeview",
        background=[("selected", "#C9DDF2")],
        foreground=[("selected", "#243B53")]
    )

    # Columns

    mycols = [
        "customer_id",
        "customer_name",
        "gender",
        "customer_contact",
        "customer_city"
    ]

    tree3 = ttk.Treeview(
        main_frame,
        columns=mycols,
        show="headings",
        height=8
    )

    tree3.column("customer_id", width=100, anchor=CENTER)
    tree3.column("customer_name", width=190, anchor=CENTER)
    tree3.column("gender", width=120, anchor=CENTER)
    tree3.column("customer_contact", width=180, anchor=CENTER)
    tree3.column("customer_city", width=160, anchor=CENTER)

    tree3.heading("customer_id", text="Customer ID")
    tree3.heading("customer_name", text="Customer Name")
    tree3.heading("gender", text="Gender")
    tree3.heading("customer_contact", text="Contact")
    tree3.heading("customer_city", text="Customer City")

    tree3.pack(padx=10, pady=15, fill=X)

    # Database Records

    mycursor = conn.cursor()
    mycursor.execute("SELECT * FROM ff1_customer_info")

    for c in mycursor.fetchall():
        tree3.insert("", END, values=c)

    # Exit Button

    b = Button(
        main_frame,
        text="Exit",
        font=("Segoe UI", 12, "bold"),
        command=cust_list.destroy,
        bg="#FCE8E8",
        fg="#B42318",
        activebackground="#F5CACA",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2"
    )
    b.pack(pady=(20, 5))

    cust_list.mainloop()
