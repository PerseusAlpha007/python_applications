from tkinter import *
from db_script import conn
from tkinter import ttk

def supplier_list():

    supp_list=Tk()
    supp_list.title("Supplier Record")
    supp_list.geometry("890x720+230+5")
    supp_list.overrideredirect(True)
    
    s_list=Frame(supp_list)
    s_list.place(relx=0.5,rely=0.5,anchor=CENTER)

    # heading
    h1=Label(s_list,text="Supplier List",font=("Times New Roman",24,"bold"))
    h1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

    # treeview declaration
    mycols=["supplier_id","supplier_name","supplier_GSTIN","supplier_contact","supplier_Email","Transport_name"]
    tree1=ttk.Treeview(s_list,columns=mycols,show="headings",height=5)

    #create headings

    tree1.column("supplier_id",anchor=CENTER,width=70)
    tree1.column("supplier_name",anchor=CENTER,width=180)
    tree1.column("supplier_GSTIN",anchor=CENTER,width=150)
    tree1.column("supplier_contact",anchor=CENTER,width=150)
    tree1.column("supplier_Email",anchor=CENTER,width=150)
    tree1.column("Transport_name",anchor=CENTER,width=150)

    #create heading heading
    tree1.heading("supplier_id",text="supplier_id")
    tree1.heading("supplier_name",text="supplier_name")
    tree1.heading("supplier_GSTIN",text="supplier_gstin")
    tree1.heading("supplier_contact",text="supplier_contact")
    tree1.heading("supplier_Email",text="supplier_Email")
    tree1.heading("Transport_name",text="transport_name")

    tree1.grid(row=1,column=0,padx=15,pady=15)

    # fetch data from MySQl
    mycursor=conn.cursor()
    mycursor.execute("SELECT * FROM ff1_supplier_info")

    for s in mycursor.fetchall():
        tree1.insert("",END,values=s)

    Button(s_list,text="Exit",command=supp_list.destroy,font=("Times New Roman",20,"bold")).grid(row=2,column=0)

    s_list.mainloop()