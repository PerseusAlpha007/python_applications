
from tkinter import *
from db_script import conn
from tkinter import messagebox

def product_entry():

    def submit_product():
        pro_name = product_name.get().strip()
        pro_category = product_category.get().strip()
        pro_description = product_description.get().strip()
        pro_price = product_price.get().strip()

        if len(pro_name)==0 or len(pro_price)==0 or len(pro_category)==0 or len(pro_description)==0:
            messagebox.showwarning("Warning!", "All fields are compulsory")
        else:
            mycursor = conn.cursor()
            insert = '''
                INSERT INTO ff1_product_info(product_name,product_category,product_description,price)
                VALUES(%s,%s,%s,%s)
            '''
            p3 = (pro_name, pro_category, pro_description, pro_price)
            mycursor.execute(insert, p3)
            conn.commit()

            mycursor.execute("SELECT * FROM ff1_product_info")
            for p in mycursor.fetchall():
                print(p)

            product_name.delete(0, END)
            product_category.delete(0, END)
            product_description.delete(0, END)
            product_price.delete(0, END)

            messagebox.showinfo("Product Entry", "New Record Added")

    # Main Window

    product_window = Tk()
    product_window.title("Product Entry Form")
    product_window.geometry("890x720+230+5")
    product_window.configure(bg="#F1F5F9")
    product_window.resizable(False, False)

    pro_window = Frame(
        product_window,
        bg="#FFFFFF",
        padx=40,
        pady=30
    )
    pro_window.place(relx=0.5, rely=0.5, anchor=CENTER)

    # Heading

    l11 = Label(
        pro_window,
        text="Product Entry Form",
        font=("Segoe UI", 25, "bold"),
        bg="#FFFFFF",
        fg="#243B53"
    )
    l11.grid(row=0, column=0, padx=20, pady=(5, 30), columnspan=2)

    # Label Styling

    label_style = {
        "font": ("Segoe UI", 12, "bold"),
        "bg": "#FFFFFF",
        "fg": "#334E68"
    }

    # Entry Styling

    entry_style = {
        "font": ("Segoe UI", 12),
        "width": 27,
        "bd": 1,
        "relief": SOLID,
        "bg": "#F8FAFC",
        "fg": "#243B53",
        "insertbackground": "#243B53"
    }

    # Product Name

    l12 = Label(pro_window, text="Product Name:", **label_style)
    l12.grid(row=1, column=0, sticky=W, pady=12)

    product_name = Entry(pro_window, **entry_style)
    product_name.grid(row=1, column=1, padx=15, pady=12)

    # Product Category

    l14 = Label(pro_window, text="Product Category:", **label_style)
    l14.grid(row=2, column=0, sticky=W, pady=12)

    product_category = Entry(pro_window, **entry_style)
    product_category.grid(row=2, column=1, padx=15, pady=12)

    # Product Description

    l15 = Label(pro_window, text="Product Description:", **label_style)
    l15.grid(row=3, column=0, sticky=W, pady=12)

    product_description = Entry(pro_window, **entry_style)
    product_description.grid(row=3, column=1, padx=15, pady=12)

    # Product Price

    l13 = Label(pro_window, text="Product Price:", **label_style)
    l13.grid(row=4, column=0, sticky=W, pady=12)

    product_price = Entry(pro_window, **entry_style)
    product_price.grid(row=4, column=1, padx=15, pady=12)

    # Submit Button

    b11 = Button(
        pro_window,
        text="Submit",
        font=("Segoe UI", 12, "bold"),
        bg="#DCEFE4",
        fg="#176B3A",
        activebackground="#C5E5D1",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2",
        command=submit_product
    )
    b11.grid(row=5, column=0, padx=10, pady=(25, 5))

    # Back Button

    b12 = Button(
        pro_window,
        text="Back",
        font=("Segoe UI", 12, "bold"),
        bg="#FCE8E8",
        fg="#B42318",
        activebackground="#F5CACA",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2",
        command=product_window.destroy
    )
    b12.grid(row=5, column=1, padx=10, pady=(25, 5))

    product_window.mainloop()
