from tkinter import *
from db_script import conn
from tkinter import messagebox

def supplier_entry():

    def submit_supplier():
        supp_name=supplier_name.get().strip()
        supp_gstin=supplier_gstin.get().strip()
        supp_contact=supplier_contact.get().strip()
        supp_email=supplier_email.get().strip()
        trans_info=transport_info.get().strip()

        if len(supp_name)==0 or len(supp_gstin)==0 or len(supp_contact)==0 or len(supp_email)==0 or len(trans_info)==0:
            messagebox.showwarning("Warning!","All fields are compulsary")
        else:
            mycursor=conn.cursor()
            insert='''
                INSERT INTO ff1_supplier_info(supplier_name,supplier_gstin,supplier_contact,supplier_Email,transport_name)
                VALUES(%s,%s,%s,%s,%s)
            '''
            supp_entry=(supp_name,supp_gstin,supp_contact,supp_email,trans_info)
            mycursor.execute(insert,supp_entry)
            conn.commit()

            mycursor.execute("SELECT * FROM ff1_supplier_info")
            for i in mycursor.fetchall():
                print(i)
            supplier_name.delete(0,END)
            supplier_gstin.delete(0,END)
            supplier_contact.delete(0,END)
            supplier_email.delete(0,END)
            transport_info.delete(0,END)

            messagebox.showinfo("Supplier Entry","New Record Added.")


    supplier_window=Tk()

    supplier_window.title("Supplier Entry Form")
    supplier_window.geometry("890x720+230+5")
    supplier_window.overrideredirect(True)

    supp_window=Frame(supplier_window)
    supp_window.place(relx=0.5,rely=0.5,anchor=CENTER)


    l21=Label(supp_window,text="Supplier Entry Form",fon=("Times New Roman",24,"bold"))
    l21.grid(row=0,column=0,padx=20,pady=20,columnspan=2)

    l22=Label(supp_window,text="Supplier Name: ",font=("Times New Roman",16,"bold"))
    l22.grid(row=1,column=0,sticky=W)
    supplier_name=Entry(supp_window,font=("Times New Roman",16))
    supplier_name.grid(row=1,column=1,padx=10,pady=10,sticky=W)

    l23=Label(supp_window,text="Supplier Contact No: ",font=("Times New Roman",16,"bold"))
    l23.grid(row=2,column=0,sticky=W)
    supplier_contact=Entry(supp_window,font=("Times New Roman",16))
    supplier_contact.grid(row=2,column=1,padx=10,pady=10,sticky=W)

    l24=Label(supp_window,text="Supplier Email: ",font=("Times New Roman",16,"bold"))
    l24.grid(row=3,column=0,sticky=W)
    supplier_email=Entry(supp_window,font=("Times New Roman",16))
    supplier_email.grid(row=3,column=1,padx=10,pady=10,sticky=W)

    l25=Label(supp_window,text="Supplier GSTIN: ",font=("Times New Roman",16,"bold"))
    l25.grid(row=4,column=0,sticky=W)
    supplier_gstin=Entry(supp_window,font=("Times New Roman",16))
    supplier_gstin.grid(row=4,column=1,padx=10,pady=10,sticky=W)

    l26=Label(supp_window,text="Transport Info: ",font=("Times New Roman",16,"bold"))
    l26.grid(row=5,column=0,sticky=W)
    transport_info=Entry(supp_window,font=("Times New Roman",16))
    transport_info.grid(row=5,column=1,padx=10,pady=10,sticky=W)

    b21=Button(supp_window,text="Submit",font=("Times New Roman",20,"bold"),command=submit_supplier)
    b21.grid(row=6,column=0,padx=10,pady=10)

    b22=Button(supp_window,text="Back",font=("Times New Roman",20,"bold"),command=supplier_window.destroy)
    b22.grid(row=6,column=1,padx=10,pady=10)

    supp_window.mainloop()