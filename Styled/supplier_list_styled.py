
from tkinter import *
from db_script import conn
from tkinter import ttk

def supplier_list():

    supp_list = Tk()
    supp_list.title("Supplier Records")
    supp_list.geometry("1100x600+130+80")
    supp_list.configure(bg="#F1F5F9")
    supp_list.resizable(False, False)

    # Main Frame

    main_frame = Frame(
        supp_list,
        bg="#FFFFFF",
        padx=25,
        pady=25
    )
    main_frame.pack(padx=30, pady=30, fill=BOTH, expand=True)

    # Heading

    h1 = Label(
        main_frame,
        text="Supplier Records",
        font=("Segoe UI", 25, "bold"),
        bg="#FFFFFF",
        fg="#243B53"
    )
    h1.pack(pady=(5, 25))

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
        "supplier_id",
        "supplier_name",
        "supplier_GSTIN",
        "supplier_contact",
        "supplier_Email",
        "Transport_name"
    ]

    tree1 = ttk.Treeview(
        main_frame,
        columns=mycols,
        show="headings",
        height=8
    )

    # Column Width

    tree1.column("supplier_id", anchor=CENTER, width=80)
    tree1.column("supplier_name", anchor=CENTER, width=180)
    tree1.column("supplier_GSTIN", anchor=CENTER, width=150)
    tree1.column("supplier_contact", anchor=CENTER, width=150)
    tree1.column("supplier_Email", anchor=CENTER, width=190)
    tree1.column("Transport_name", anchor=CENTER, width=170)

    # Column Headings

    tree1.heading("supplier_id", text="Supplier ID")
    tree1.heading("supplier_name", text="Supplier Name")
    tree1.heading("supplier_GSTIN", text="Supplier GSTIN")
    tree1.heading("supplier_contact", text="Contact")
    tree1.heading("supplier_Email", text="Email")
    tree1.heading("Transport_name", text="Transport Name")

    tree1.pack(padx=10, pady=15, fill=X)

    # Fetch Data From MySQL

    mycursor = conn.cursor()
    mycursor.execute("SELECT * FROM ff1_supplier_info")

    for s in mycursor.fetchall():
        tree1.insert("", END, values=s)

    # Exit Button

    exit_btn = Button(
        main_frame,
        text="Exit",
        command=supp_list.destroy,
        font=("Segoe UI", 12, "bold"),
        bg="#FCE8E8",
        fg="#B42318",
        activebackground="#F5CACA",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2"
    )
    exit_btn.pack(pady=(20, 5))

    supp_list.mainloop()
