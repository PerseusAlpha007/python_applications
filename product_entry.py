from tkinter import *

def product_entry():
    product_window=Tk()
    product_window.title("Product Entry Form")

    l11=Label(product_window,text="Product Entry Form",font=("Times New Roman",24,"bold"))
    l11.grid(row=0,column=0,padx=20,pady=20,columnspan=2)

    l12=Label(product_window,text="Product Name: ",font=("Times New Roman",16,"bold"))
    l12.grid(row=1,column=0,sticky=W)
    product_name=Entry(product_window,font=("Times New Roman",16))
    product_name.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l13=Label(product_window,text="Product Price: ",font=("Times New Roman",16,"bold"))
    l13.grid(row=2,column=0,sticky=W)
    product_price=Entry(product_window,font=("Times New Roman",16))
    product_price.grid(row=2,column=1,padx=10,pady=10,sticky=W)

    l14=Label(product_window,text="Product Category: ",font=("Times New Roman",16,"bold"))
    l14.grid(row=3,column=0,sticky=W)
    product_price=Entry(product_window,font=("Times New Roman",16))
    product_price.grid(row=3,column=1,padx=10,pady=10,sticky=W)

    b11=Button(product_window,text="Submit",font=("Times New Roman",16,"bold"))
    b11.grid(row=4,column=0,padx=10,pady=10,columnspan=2)
    
    product_window.mainloop()
