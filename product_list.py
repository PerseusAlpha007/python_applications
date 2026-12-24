from tkinter import *
from tkinter import ttk
from db_script import conn

def product_list():
    pro_list=Tk()
    pro_list.title("Product Recods")
    pro_list.geometry("890x720+230+5")
    pro_list.overrideredirect(True)

    p_list=Frame(pro_list)
    p_list.place(relx=0.5,rely=0.5,anchor=CENTER)

    l=Label(p_list,text="Product Records",font=("Times New Roman",24,"bold"))
    l.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    mycols=["product_id","product_name","pro_category","pro_description","product_price"]
    tree2=ttk.Treeview(p_list,columns=mycols,show="headings",height=5)

    # create column
    tree2.column("product_id",anchor=CENTER,width=80)
    tree2.column("product_name",anchor=CENTER,width=150)
    tree2.column("pro_category",anchor=CENTER)
    tree2.column("pro_description",anchor=CENTER)
    tree2.column("product_price",anchor=CENTER,width=100)

    # create column headings
    tree2.heading("product_id",text="product_id")
    tree2.heading("product_name",text="product_name")
    tree2.heading("pro_category",text="pro_category")
    tree2.heading("pro_description",text="pro_description")
    tree2.heading("product_price",text="product_price")

    tree2.grid(row=1,column=0,columnspan=2,padx=15,pady=15)

    mycursor=conn.cursor()
    mycursor.execute("SELECT * FROM ff1_product_info")
    for p in mycursor.fetchall():
        tree2.insert("",END,values=p)

    b=Button(p_list,text="Exit",font=("Times New Roman",20,"bold"),command=pro_list.destroy,bg="Maroon")
    b.grid(row=2,column=0,columnspan=2,padx=10,pady=10)

    p_list.mainloop()