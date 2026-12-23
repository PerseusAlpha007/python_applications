from tkinter import *
from tkinter import ttk
from db_script import conn

def customer_list():
    cust_list=Tk()
    cust_list.title("Customer Record")
    l=Label(cust_list,text="Customer record",font=("Times New Roman",24,"bold"))
    l.grid(row=0,column=0,padx=10,pady=10,columnspan=2)

    mycols=["customer_id","customer_name","gender","customer_contact","customer_city"]
    tree3=ttk.Treeview(cust_list,columns=mycols,show="headings",height=5)

    tree3.column("customer_id",anchor=CENTER)
    tree3.column("customer_name",anchor=CENTER)
    tree3.column("gender",anchor=CENTER)
    tree3.column("customer_contact",anchor=CENTER)
    tree3.column("customer_city",anchor=CENTER)

    tree3.heading("customer_id",text="customer_id")
    tree3.heading("customer_name",text="customer_name")
    tree3.heading("gender",text="Gender")
    tree3.heading("customer_contact",text="customer_contact")
    tree3.heading("customer_city",text="cutomer_city")

    tree3.grid(row=1,column=0,columnspan=2,padx=15,pady=15)

    mycursor=conn.cursor()
    mycursor.execute("SELECT * FROM ff1_customer_info")
    for c in mycursor.fetchall():
        tree3.insert("",END,values=c)

    b=Button(cust_list,text="Exit",font=("Times New Roman",20,"bold"),command=cust_list.destroy,bg="Maroon",padx=10)
    b.grid(row=2,column=0,columnspan=2)

    cust_list.mainloop()