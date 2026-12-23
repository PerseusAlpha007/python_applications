from tkinter import *
from product_entry import *
from supplier_entry import *
from purchase_order_entry import *
from product_list import *
from supplier_list import *
from purchase_order_list import *
from customer_entry import *
from customer_list import *

#Entry Fuctions

def product_entry_form():
    product_entry()

def supplier_entry_form():
    supplier_entry()

def purchase_order_entry_form():
    purchase_order_entry()

def customer_entry_form():
    customer_entry()

#Display Functions
def product_list_display():
    product_list()

def supplier_list_display():
    supplier_list()

def purchase_order_list_display():
    purchase_list()

def customer_list_display():
    customer_list()

main_window=Tk()

main_window.title("Fashion Frenzy Management")
main_window.geometry("890x720+230+18")

main_window.overrideredirect()
l1=Label(main_window,text="Fashion Frenzy",font=("Times New Roman",24,"bold"))
l1.grid(row=0,column=0,columnspan=3,padx=20,pady=20)

#Entry Buttons

l2=Label(main_window,text="Entry Forms",font=("Times New Roman",20,"bold"))
l2.grid(row=1,column=0)

b1=Button(main_window,text="Product Entry",font=("Times New Roman",16,"bold"),command=product_entry_form,)
b1.grid(row=2,column=0,padx=20,pady=20)

b2=Button(main_window,text="Supplier Entry",font=("Times New Roman",16,"bold"),command=supplier_entry_form)
b2.grid(row=3,column=0,padx=20,pady=20)

b3=Button(main_window,text="Purchase Order",font=("Times New Roman",16,"bold"),command=purchase_order_entry_form)
b3.grid(row=4,column=0,padx=20,pady=20)

b8=Button(main_window,text="Customer Entry",font=("Times New Roman",16,"bold"),command=customer_entry_form)
b8.grid(row=5,column=0,padx=20,pady=20)

#Display Buttons

l3=Label(main_window,text="Diplay Lists",font=("Times New Roman",20,"bold"))
l3.grid(row=1,column=1)

b4=Button(main_window,text="Product Record",font=("Times New Roman",16,"bold"),command=product_list_display)
b4.grid(row=2,column=1,padx=20,pady=20)

b5=Button(main_window,text="Supplier Record",font=("Times New Roman",16,"bold"),command=supplier_list_display)
b5.grid(row=3,column=1,padx=20,pady=20)

b6=Button(main_window,text="Purchase Record",font=("Times New Roman",16,"bold"),command=purchase_order_list_display)
b6.grid(row=4,column=1,padx=20,pady=20)

b7=Button(main_window,text="Customer Records",font=("Times New Roman",16,"bold"),command=customer_list_display)
b7.grid(row=5,column=1,padx=20,pady=20)

main_window.mainloop()