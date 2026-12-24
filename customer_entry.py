from tkinter import *
from tkinter import messagebox
from db_script import conn

def customer_entry():

    def submit_customer():
        cust_name=customer_name.get().strip()
        cust_gender=cg.get().strip()
        cust_contact=customer_contact.get().strip()
        cust_city=customer_city.get().strip()

        if len(cust_name)==0 or len(cust_gender)==0 or len(cust_contact)==0 or len(cust_city)==0:
            messagebox.showwarning("Warning!","All fields are compulsary")
        else:
            mycursor=conn.cursor()
            insert='''
                INSERT INTO ff1_customer_info(customer_name,gender,customer_contact,customer_city)
                VALUES(%s,%s,%s,%s)
            '''
            c=(cust_name,cust_gender,cust_contact,cust_city)
            mycursor.execute(insert,c)
            conn.commit()
            mycursor.execute("SELECT * FROM ff1_customer_info")
            for c in mycursor.fetchall():
                print(c)

            customer_name.delete(0,END)
            cg.set("")
            customer_contact.delete(0,END)
            customer_city.delete(0,END)

            messagebox.showinfo("Customer Entry","New Record Added.")

    customer_window=Tk()
    customer_window.title("Customer Entry Form")
    customer_window.geometry("890x720+230+5")
    customer_window.overrideredirect(True)

    cust_window=Frame(customer_window)
    cust_window.place(relx=0.5,rely=0.5,anchor=CENTER)

    cg=StringVar(value="Male")

    #Labels And Entries

    l41=Label(cust_window,text="Customer Entry Form",font=("Times New Roman",24,"bold"))
    l41.grid(row=0,column=0,padx=20,pady=20,columnspan=2)

    l42=Label(cust_window,text="Customer Name: ",font=("Times New Roman",16,"bold"))
    l42.grid(row=1,column=0,sticky=W)
    customer_name=Entry(cust_window,font=("Times New Roman",16))
    customer_name.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l46=Label(cust_window,text="Customer Contact: ",font=("Times New Roman",16,"bold"))
    l46.grid(row=4,column=0,sticky=W)
    customer_contact=Entry(cust_window,font=("Times New Roman",16))
    customer_contact.grid(row=4,column=1,padx=10,pady=10,sticky=W)

    l43=Label(cust_window,text="Customer City: ",font=("Times New Roman",16,"bold"))
    l43.grid(row=5,column=0,sticky=W)
    customer_city=Entry(cust_window,font=("Times New Roman",16))
    customer_city.grid(row=5,column=1,padx=10,pady=10,sticky=W)

    #Button

    l45=Label(cust_window,text="Gender:",font=("Times New Roman",16,"bold"))
    l45.grid(row=2,column=0,sticky=W)
    rb41=Radiobutton(cust_window,text="Male",font=("Times New Roman",16,"bold"),value="Male",variable=cg)
    rb41.grid(row=3,column=0,padx=(0,90))
    rb42=Radiobutton(cust_window,text="Female",font=("Times New Roman",16,"bold"),value="Female",variable=cg)
    rb42.grid(row=3,column=0,padx=(120,10))
    rb43=Radiobutton(cust_window,text="Prefer not to say",font=("Times New Roman",16,"bold"),value="Prefer not to say",variable=cg)
    rb43.grid(row=3,column=1,sticky=W)

    b41=Button(cust_window,text="Submit",font=("Times new roman",20,"bold"),command=submit_customer)
    b41.grid(row=6,column=0,padx=10,pady=10)
    b42=Button(cust_window,text="Back",font=("Times New Roman",20,"bold"),command=customer_window.destroy)
    b42.grid(row=6,column=1,padx=10,pady=10)

    cust_window.mainloop()
