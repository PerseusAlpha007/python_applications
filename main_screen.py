from tkinter import *
from product_entry import *
from supplier_entry import *
from purchase_order_entry import *

def product_entry_form():
    product_entry()

def supplier_entry_form():
    supplier_entry()

def purchase_order_entry_form():
    purchase_order_entry()
    
main_window=Tk()

main_window.title("Fashion Frenzy Management")

l1=Label(main_window,text="Fashion Frenzy",font=("Times New Roman",24,"bold"))
l1.grid(row=0,column=0,columnspan=3,padx=20,pady=20)

b1=Button(main_window,text="Product Entry",font=("Times New Roman",16,"bold"),command=product_entry_form)
b1.grid(row=1,column=0,padx=20,pady=20)

b2=Button(main_window,text="Supplier Entry",font=("Times New Roman",16,"bold"),command=supplier_entry_form)
b2.grid(row=1,column=1,padx=20,pady=20)

b3=Button(main_window,text="Purchase Order",font=("Times New Roman",16,"bold"),command=purchase_order_entry_form)
b3.grid(row=1,column=2,padx=20,pady=20)

main_window.mainloop()