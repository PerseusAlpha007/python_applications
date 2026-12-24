
from tkinter import *
from db_script import conn
from tkinter import messagebox

def supplier_entry():

    def submit_supplier():
        supp_name = supplier_name.get().strip()
        supp_gstin = supplier_gstin.get().strip()
        supp_contact = supplier_contact.get().strip()
        supp_email = supplier_email.get().strip()
        trans_info = transport_info.get().strip()

        if len(supp_name)==0 or len(supp_gstin)==0 or len(supp_contact)==0 or len(supp_email)==0 or len(trans_info)==0:
            messagebox.showwarning("Warning!", "All fields are compulsory")
        else:
            mycursor = conn.cursor()
            insert = '''
                INSERT INTO ff1_supplier_info(supplier_name,supplier_gstin,supplier_contact,supplier_Email,transport_name)
                VALUES(%s,%s,%s,%s,%s)
            '''
            supp_entry = (supp_name, supp_gstin, supp_contact, supp_email, trans_info)
            mycursor.execute(insert, supp_entry)
            conn.commit()

            mycursor.execute("SELECT * FROM ff1_supplier_info")
            for i in mycursor.fetchall():
                print(i)

            supplier_name.delete(0, END)
            supplier_gstin.delete(0, END)
            supplier_contact.delete(0, END)
            supplier_email.delete(0, END)
            transport_info.delete(0, END)

            messagebox.showinfo("Supplier Entry", "New Record Added.")

    # Main Window

    supplier_window = Tk()
    supplier_window.title("Supplier Entry Form")
    supplier_window.geometry("890x720+230+5")
    supplier_window.configure(bg="#F1F5F9")
    supplier_window.resizable(False, False)

    supp_window = Frame(
        supplier_window,
        bg="#FFFFFF",
        padx=40,
        pady=30
    )
    supp_window.place(relx=0.5, rely=0.5, anchor=CENTER)

    # Heading

    l21 = Label(
        supp_window,
        text="Supplier Entry Form",
        font=("Segoe UI", 25, "bold"),
        bg="#FFFFFF",
        fg="#243B53"
    )
    l21.grid(row=0, column=0, padx=20, pady=(5, 30), columnspan=2)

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

    # Supplier Name

    l22 = Label(supp_window, text="Supplier Name:", **label_style)
    l22.grid(row=1, column=0, sticky=W, pady=12)

    supplier_name = Entry(supp_window, **entry_style)
    supplier_name.grid(row=1, column=1, padx=15, pady=12)

    # Supplier Contact

    l23 = Label(supp_window, text="Supplier Contact No:", **label_style)
    l23.grid(row=2, column=0, sticky=W, pady=12)

    supplier_contact = Entry(supp_window, **entry_style)
    supplier_contact.grid(row=2, column=1, padx=15, pady=12)

    # Supplier Email

    l24 = Label(supp_window, text="Supplier Email:", **label_style)
    l24.grid(row=3, column=0, sticky=W, pady=12)

    supplier_email = Entry(supp_window, **entry_style)
    supplier_email.grid(row=3, column=1, padx=15, pady=12)

    # Supplier GSTIN

    l25 = Label(supp_window, text="Supplier GSTIN:", **label_style)
    l25.grid(row=4, column=0, sticky=W, pady=12)

    supplier_gstin = Entry(supp_window, **entry_style)
    supplier_gstin.grid(row=4, column=1, padx=15, pady=12)

    # Transport Info

    l26 = Label(supp_window, text="Transport Info:", **label_style)
    l26.grid(row=5, column=0, sticky=W, pady=12)

    transport_info = Entry(supp_window, **entry_style)
    transport_info.grid(row=5, column=1, padx=15, pady=12)

    # Submit Button

    b21 = Button(
        supp_window,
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
        command=submit_supplier
    )
    b21.grid(row=6, column=0, padx=10, pady=(25, 5))

    # Back Button

    b22 = Button(
        supp_window,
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
        command=supplier_window.destroy
    )
    b22.grid(row=6, column=1, padx=10, pady=(25, 5))

    supplier_window.mainloop()
