from tkinter import *

def customer_entry():
    customer_window=Tk()

    customer_window.title("Customer Entry Form")

    #Labels And Entries

    l41=Label(customer_window,text="Customer Entry Form",font=("Times New Roman",24,"bold"))
    l41.grid(row=0,column=0,padx=20,pady=20,columnspan=2)

    l42=Label(customer_window,text="Customer Name: ",font=("Times New Roman",16,"bold"))
    l42.grid(row=1,column=0,sticky=W)
    customer_name=Entry(customer_window,font=("Times New Roman",16))
    customer_name.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l43=Label(customer_window,text="Customer City: ",font=("Times New Roman",16,"bold"))
    l43.grid(row=2,column=0,sticky=W)
    customer_city=Entry(customer_window,font=("Times New Roman",16))
    customer_city.grid(row=2,column=1,padx=10,pady=10,sticky=W)

    l44=Label(customer_window,text="Total Bill: ",font=("Times New Roman",16,"bold"))
    l44.grid(row=5,column=0,sticky=W)
    total_bill=Entry(customer_window,font=("Times New Roman",16))
    total_bill.grid(row=5,column=1,padx=10,pady=10,sticky=W)

    #Button
    l45=Label(customer_window,text="Gender:",font=("Times New Roman",16,"bold"))
    l45.grid(row=3,column=0,sticky=W)
    rb41=Radiobutton(customer_window,text="Male",font=("Times New Roman",16,"bold"),value="Male")
    rb41.grid(row=4,column=0)
    rb41=Radiobutton(customer_window,text="Female",font=("Times New Roman",16,"bold"),value="Female")
    rb41.grid(row=4,column=1)

    b41=Button(customer_window,text="Submit",font=("Times new roman",16,"bold"))
    b41.grid(row=6,column=0,padx=10,pady=10,columnspan=2)

    customer_window.mainloop()
