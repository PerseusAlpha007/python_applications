from tkinter import *

def supplier_entry():
    supplier_window=Tk()

    supplier_window.title("Supplier Entry Form")

    l21=Label(supplier_window,text="Supplier Entry Form",fon=("Times New Roman",24,"bold"))
    l21.grid(row=0,column=0,padx=20,pady=20,columnspan=2)

    l22=Label(supplier_window,text="Supplier Name: ",font=("Times New Roman",16,"bold"))
    l22.grid(row=1,column=0,sticky=W)
    supplier_name=Entry(supplier_window,font=("Times New Roman",16))
    supplier_name.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l23=Label(supplier_window,text="Supplier Contact No: ",font=("Times New Roman",16,"bold"))
    l23.grid(row=2,column=0,sticky=W)
    Supplier_contact=Entry(supplier_window,font=("Times New Roman",16))
    Supplier_contact.grid(row=2,column=1,padx=10,pady=10,sticky=W)

    l24=Label(supplier_window,text="Supplier Email: ",font=("Times New Roman",16,"bold"))
    l24.grid(row=3,column=0,sticky=W)
    Supplier_Email=Entry(supplier_window,font=("Times New Roman",16))
    Supplier_Email.grid(row=3,column=1,padx=10,pady=10,sticky=W)

    l25=Label(supplier_window,text="transport Info: ",font=("Times New Roman",16,"bold"))
    l25.grid(row=4,column=0,sticky=W)
    Transport_info=Entry(supplier_window,font=("Times New Roman",16))
    Transport_info.grid(row=4,column=1,padx=10,pady=10,sticky=W)

    b21=Button(supplier_window,text="Submit",font=("Times New Roman",16,"bold"))
    b21.grid(row=5,column=0,padx=10,pady=10,columnspan=2)





    supplier_window.mainloop()