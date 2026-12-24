from tkinter import *
from db_script import conn
from tkinter import messagebox

def product_entry():

    def submit_product():
        pro_name=product_name.get().strip()
        pro_category=product_category.get().strip()
        pro_description=product_description.get().strip()
        pro_price=product_price.get().strip()

        if len(pro_name)==0 or len(pro_price)==0 or len(pro_category)==0 or len(pro_description)==0:
            messagebox.showwarning("Warning!","All fields are compulsary")
        else:
            mycursor=conn.cursor()
            insert='''
                INSERT INTO ff1_product_info(product_name,product_category,product_description,price)
                VALUES(%s,%s,%s,%s)
            '''
            p3=(pro_name,pro_category,pro_description,pro_price)
            mycursor.execute(insert,p3)
            conn.commit()

            mycursor.execute("SELECT * FROM ff1_product_info")
            for p in mycursor.fetchall():
                print(p)
            product_name.delete(0,END)
            product_category.delete(0,END)
            product_description.delete(0,END)
            product_price.delete(0,END)


            messagebox.showinfo("Product Entry","New Record Added")

    product_window=Tk()
    product_window.title("Product Entry Form")
    product_window.geometry("890x720+230+5")
    product_window.overrideredirect(True)

    pro_window=Frame(product_window)
    pro_window.place(relx=0.5,rely=0.5,anchor=CENTER)

    l11=Label(pro_window,text="Product Entry Form",font=("Times New Roman",24,"bold"))
    l11.grid(row=0,column=0,padx=20,pady=20,columnspan=2)

    l12=Label(pro_window,text="Product Name: ",font=("Times New Roman",16,"bold"))
    l12.grid(row=1,column=0,sticky=W)
    product_name=Entry(pro_window,font=("Times New Roman",16))
    product_name.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l14=Label(pro_window,text="Product Category: ",font=("Times New Roman",16,"bold"))
    l14.grid(row=2,column=0,sticky=W)
    product_category=Entry(pro_window,font=("Times New Roman",16))
    product_category.grid(row=2,column=1,padx=10,pady=10,sticky=W)

    l15=Label(pro_window,text="Product Description: ",font=("Times New Roman",16,"bold"))
    l15.grid(row=3,column=0,sticky=W)
    product_description=Entry(pro_window,font=("Times New Roman",16))
    product_description.grid(row=3,column=1,padx=10,pady=10,sticky=W)

    l13=Label(pro_window,text="Product Price: ",font=("Times New Roman",16,"bold"))
    l13.grid(row=4,column=0,sticky=W)
    product_price=Entry(pro_window,font=("Times New Roman",16))
    product_price.grid(row=4,column=1,padx=10,pady=10,sticky=W)


    b11=Button(pro_window,text="Submit",font=("Times New Roman",20,"bold"),command=submit_product)
    b11.grid(row=5,column=0,padx=10,pady=10)
    b12=Button(pro_window,text="Back",font=("Times New Roman",20,"bold"),command=product_window.destroy)
    b12.grid(row=5,column=1,padx=10,pady=10)
    
    pro_window.mainloop()
