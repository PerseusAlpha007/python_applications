
from tkinter import *

def purchase_order_entry():

    purchase_window = Tk()
    purchase_window.title("Purchase Order Form")
    purchase_window.geometry("890x720+230+5")
    purchase_window.configure(bg="#F1F5F9")
    purchase_window.resizable(False, False)

    pur_window = Frame(
        purchase_window,
        bg="#FFFFFF",
        padx=40,
        pady=30
    )
    pur_window.place(relx=0.5, rely=0.5, anchor=CENTER)

    # Heading

    l31 = Label(
        pur_window,
        text="Purchase Order Entry",
        font=("Segoe UI", 25, "bold"),
        bg="#FFFFFF",
        fg="#243B53"
    )
    l31.grid(row=0, column=0, columnspan=2, padx=20, pady=(5, 30))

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

    # Supplier ID

    l32 = Label(pur_window, text="Supplier ID:", **label_style)
    l32.grid(row=1, column=0, sticky=W, pady=12)

    supplier_id = Entry(pur_window, **entry_style)
    supplier_id.grid(row=1, column=1, padx=15, pady=12)

    # Product ID

    l33 = Label(pur_window, text="Product ID:", **label_style)
    l33.grid(row=2, column=0, sticky=W, pady=12)

    product_id = Entry(pur_window, **entry_style)
    product_id.grid(row=2, column=1, padx=15, pady=12)

    # Product Quantity

    l34 = Label(pur_window, text="Product Quantity:", **label_style)
    l34.grid(row=3, column=0, sticky=W, pady=12)

    product_qty = Entry(pur_window, **entry_style)
    product_qty.grid(row=3, column=1, padx=15, pady=12)

    # Purchase Amount

    l35 = Label(pur_window, text="Purchase Amount:", **label_style)
    l35.grid(row=4, column=0, sticky=W, pady=12)

    purchase_amount = Entry(pur_window, **entry_style)
    purchase_amount.grid(row=4, column=1, padx=15, pady=12)

    # Submit Button

    b31 = Button(
        pur_window,
        text="Submit",
        font=("Segoe UI", 12, "bold"),
        bg="#DCEFE4",
        fg="#176B3A",
        activebackground="#C5E5D1",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2"
    )
    b31.grid(row=5, column=0, padx=10, pady=(25, 5))

    # Back Button

    b32 = Button(
        pur_window,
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
        command=purchase_window.destroy
    )
    b32.grid(row=5, column=1, padx=10, pady=(25, 5))

    purchase_window.mainloop()

