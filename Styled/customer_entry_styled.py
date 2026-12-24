
from tkinter import *
from tkinter import messagebox
from db_script import conn

def customer_entry():

    def submit_customer():
        cust_name = customer_name.get().strip()
        cust_gender = cg.get().strip()
        cust_contact = customer_contact.get().strip()
        cust_city = customer_city.get().strip()

        if len(cust_name)==0 or len(cust_gender)==0 or len(cust_contact)==0 or len(cust_city)==0:
            messagebox.showwarning("Warning!", "All fields are compulsory")
        else:
            mycursor = conn.cursor()
            insert = '''
                INSERT INTO ff1_customer_info(customer_name,gender,customer_contact,customer_city)
                VALUES(%s,%s,%s,%s)
            '''
            c = (cust_name, cust_gender, cust_contact, cust_city)
            mycursor.execute(insert, c)
            conn.commit()

            mycursor.execute("SELECT * FROM ff1_customer_info")
            for c in mycursor.fetchall():
                print(c)

            customer_name.delete(0, END)
            cg.set("Male")
            customer_contact.delete(0, END)
            customer_city.delete(0, END)

            messagebox.showinfo("Customer Entry", "New Record Added.")

    # Main Window

    customer_window = Tk()
    customer_window.title("Customer Entry Form")
    customer_window.geometry("890x720+230+5")
    customer_window.configure(bg="#F1F5F9")
    customer_window.resizable(False, False)

    cust_window = Frame(
        customer_window,
        bg="#FFFFFF",
        padx=40,
        pady=30
    )
    cust_window.place(relx=0.5, rely=0.5, anchor=CENTER)

    cg = StringVar(value="Male")

    # Heading

    l41 = Label(
        cust_window,
        text="Customer Entry Form",
        font=("Segoe UI", 25, "bold"),
        bg="#FFFFFF",
        fg="#243B53"
    )
    l41.grid(row=0, column=0, padx=20, pady=(5, 30), columnspan=2)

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

    # Customer Name

    l42 = Label(cust_window, text="Customer Name:", **label_style)
    l42.grid(row=1, column=0, sticky=W, pady=12)

    customer_name = Entry(cust_window, **entry_style)
    customer_name.grid(row=1, column=1, padx=15, pady=12)

    # Gender

    l45 = Label(cust_window, text="Gender:", **label_style)
    l45.grid(row=2, column=0, sticky=W, pady=12)

    gender_frame = Frame(cust_window, bg="#FFFFFF")
    gender_frame.grid(row=2, column=1, sticky=W, padx=15, pady=12)

    rb41 = Radiobutton(
        gender_frame,
        text="Male",
        font=("Segoe UI", 11),
        value="Male",
        variable=cg,
        bg="#FFFFFF",
        fg="#334E68",
        activebackground="#FFFFFF",
        selectcolor="#E6F0FA"
    )
    rb41.pack(side=LEFT, padx=(0, 15))

    rb42 = Radiobutton(
        gender_frame,
        text="Female",
        font=("Segoe UI", 11),
        value="Female",
        variable=cg,
        bg="#FFFFFF",
        fg="#334E68",
        activebackground="#FFFFFF",
        selectcolor="#E6F0FA"
    )
    rb42.pack(side=LEFT, padx=10)

    rb43 = Radiobutton(
        gender_frame,
        text="Prefer not to say",
        font=("Segoe UI", 11),
        value="Prefer not to say",
        variable=cg,
        bg="#FFFFFF",
        fg="#334E68",
        activebackground="#FFFFFF",
        selectcolor="#E6F0FA"
    )
    rb43.pack(side=LEFT, padx=10)

    # Customer Contact

    l46 = Label(cust_window, text="Customer Contact:", **label_style)
    l46.grid(row=3, column=0, sticky=W, pady=12)

    customer_contact = Entry(cust_window, **entry_style)
    customer_contact.grid(row=3, column=1, padx=15, pady=12)

    # Customer City

    l43 = Label(cust_window, text="Customer City:", **label_style)
    l43.grid(row=4, column=0, sticky=W, pady=12)

    customer_city = Entry(cust_window, **entry_style)
    customer_city.grid(row=4, column=1, padx=15, pady=12)

    # Submit Button

    b41 = Button(
        cust_window,
        text="Submit",
        font=("Segoe UI", 12, "bold"),
        command=submit_customer,
        bg="#DCEFE4",
        fg="#176B3A",
        activebackground="#C5E5D1",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2"
    )
    b41.grid(row=5, column=0, padx=10, pady=(25, 5))

    # Back Button

    b42 = Button(
        cust_window,
        text="Back",
        font=("Segoe UI", 12, "bold"),
        command=customer_window.destroy,
        bg="#FCE8E8",
        fg="#B42318",
        activebackground="#F5CACA",
        relief=FLAT,
        bd=0,
        width=15,
        pady=9,
        cursor="hand2"
    )
    b42.grid(row=5, column=1, padx=10, pady=(25, 5))

    customer_window.mainloop()
