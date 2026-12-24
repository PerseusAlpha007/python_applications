
from tkinter import *
from tkinter import ttk
from db_script import conn

def product_list():

    pro_list = Tk()
    pro_list.title("Product Records")
    pro_list.geometry("1000x600+180+80")
    pro_list.configure(bg="#F1F5F9")
    pro_list.resizable(False, False)

    # Main Frame

    main_frame = Frame(
        pro_list,
        bg="#FFFFFF",
        padx=25,
        pady=25
    )
    main_frame.pack(padx=30, pady=30, fill=BOTH, expand=True)

    # Heading

    l = Label(
        main_frame,
        text="Product Records",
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
        "product_id",
        "product_name",
        "pro_category",
        "pro_description",
        "product_price"
    ]

    tree2 = ttk.Treeview(
        main_frame,
        columns=mycols,
        show="headings",
        height=8
    )

    # Column Width

    tree2.column("product_id", anchor=CENTER, width=90)
    tree2.column("product_name", anchor=CENTER, width=170)
    tree2.column("pro_category", anchor=CENTER, width=150)
    tree2.column("pro_description", anchor=CENTER, width=260)
    tree2.column("product_price", anchor=CENTER, width=120)

    # Column Headings

    tree2.heading("product_id", text="Product ID")
    tree2.heading("product_name", text="Product Name")
    tree2.heading("pro_category", text="Category")
    tree2.heading("pro_description", text="Description")
    tree2.heading("product_price", text="Product Price")

    tree2.pack(padx=10, pady=15, fill=X)

    # Database Records

    mycursor = conn.cursor()
    mycursor.execute("SELECT * FROM ff1_product_info")

    for p in mycursor.fetchall():
        tree2.insert("", END, values=p)

    # Exit Button

    b = Button(
        main_frame,
        text="Exit",
        font=("Segoe UI", 12, "bold"),
        command=pro_list.destroy,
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

    pro_list.mainloop()
