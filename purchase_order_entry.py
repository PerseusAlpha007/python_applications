from tkinter import *
from tkinter import ttk
from db_script import conn

def purchase_order_entry():

    def show_product(event):
        print(selected_product_id.get())
        mycursor=conn.cursor()
        prod_id = selected_product_id.get()
        query="SELECT * FROM ff1_product_info WHERE product_id = %s"
        mycursor.execute(query,(prod_id,))
        selected_product=mycursor.fetchone()
        print(mycursor.fetchone())
        product.delete(0,END)
        product.insert(0,selected_product)

    mycursor=conn.cursor()
    product_id=[]
    mycursor.execute("SELECT * FROM ff1_product_info")
    for p in mycursor.fetchall():
        product_id.append(p[0])

    def show_supplier(event):
        pass

    # print(product_id)

    selected_product_id=StringVar()

    purchase_window=Tk()
    purchase_window.title("Purchase Order Form")
    purchase_window.geometry("890x720+220+5")
    # purchase_window.overrideredirect(True)

    # purchase_window=Frame(purchase_window)
    # purchase_window.place(relx=0.5,rely=0.5,anchor=CENTER)

    l31=Label(purchase_window,text="Purchase Order Entry",font=("Times New Roman",24,"bold"))
    l31.grid(row=0,column=0,columnspan=4,padx=20,pady=20)

    l33=Label(purchase_window,text="Product ID: ",font=("Times New Roman",16,"bold"))
    l33.grid(row=1,column=0,padx=10,pady=10,sticky=W)
    prod=ttk.Combobox(purchase_window,values=product_id,font=("Times New Roman",16,"bold"))
    prod.grid(row=1,column=1,sticky=W)
    prod.bind("<<ComboboxSelected>>",show_product)

    l34=Label(purchase_window,text="Supplier ID: ",font=("Times New Roman",16,"bold"))
    l34.grid(row=2,column=0,padx=10,pady=10,sticky=W)
    supp=ttk.Combobox(purchase_window,values=[1,2,3],font=("Times New Roman",16,"bold"),textvariable=selected_product_id)
    supp.grid(row=2,column=1,sticky=W)
    supp.bind("<<ComboboxSelected>>",show_supplier)
    
    l38=Label(purchase_window,text="Product Name: ",font=("Times New Roman",16,"bold"))
    l38.grid(row=1,column=2,padx=10,pady=10,sticky=W)
    product=Entry(purchase_window,font=("Times New Roman",16,"bold"),borderwidth=3)
    product.grid(row=1,column=3,padx=5,pady=5)

    l39=Label(purchase_window,text="Supplier Name: ",font=("Times New Roman",16,"bold"))
    l39.grid(row=2,column=2,padx=10,pady=10,sticky=W)
    supplier=Entry(purchase_window,font=("Times New Roman",16,"bold"),borderwidth=3)
    supplier.grid(row=2,column=3,padx=5,pady=5)

    b31=Button(purchase_window,text="Submit",font=("Times New Roman",20,"bold"),command=purchase_order_entry)
    b31.grid(row=3,column=1,padx=10,pady=10)
    b32=Button(purchase_window,text="Back",font=("Times New Roman",20,"bold"),command=purchase_window.destroy)
    b32.grid(row=3,column=3,padx=10,pady=10)

    purchase_window.mainloop()
