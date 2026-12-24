from tkinter import *

def purchase_order_entry():

    purchase_window=Tk()
    purchase_window.title("Purchase Order Form")
    purchase_window.geometry("890x720+230+5")
    purchase_window.overrideredirect(True)

    pur_window=Frame(purchase_window)
    pur_window.place(relx=0.5,rely=0.5,anchor=CENTER)

    l31=Label(pur_window,text="Purchase Order Entry",font=("Times New Roman",24,"bold"))
    l31.grid(row=0,column=0,columnspan=2,padx=20,pady=20)

    l32=Label(pur_window,text="Supplier ID: ",font=("Times New Roman",16,"bold"))
    l32.grid(row=1,column=0,sticky=W)
    product_qty=Entry(pur_window,font=("Times New Roman",16))
    product_qty.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l33=Label(pur_window,text="Product ID: ",font=("Times New Roman",16,"bold"))
    l33.grid(row=2,column=0,sticky=W)
    product_id=Entry(pur_window,font=("Times New Roman",16))
    product_id.grid(row=2,column=1,padx=10,pady=10,sticky=W)

    l34=Label(pur_window,text="Product Quantity: ",font=("Times New Roman",16,"bold"))
    l34.grid(row=3,column=0,sticky=W)
    product_qty=Entry(pur_window,font=("Times New Roman",16))
    product_qty.grid(row=3,column=1,padx=10,pady=10,sticky=W)

    l34=Label(pur_window,text="Purchase Amount: ",font=("Times New Roman",16,"bold"))
    l34.grid(row=4,column=0,sticky=W)
    product_qty=Entry(pur_window,font=("Times New Roman",16))
    product_qty.grid(row=4,column=1,padx=10,pady=10,sticky=W)

    b31=Button(pur_window,text="Submit",font=("Times New Roman",20,"bold"))
    b31.grid(row=5,column=0,padx=10,pady=10)
    b32=Button(pur_window,text="Back",font=("Times New Roman",20,"bold"),command=purchase_window.destroy)
    b32.grid(row=5,column=1,padx=10,pady=10)

    pur_window.mainloop()