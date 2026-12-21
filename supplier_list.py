from tkinter import *
from db_script import conn
from tkinter import ttk

def supplier_list():

    supp_list=Tk()
    supp_list.title("Supplier Record")

    # heading
    h1=Label(supp_list,text="Supplier List",font=("Times New Roman",24,"bold"))
    h1.grid(row=0,columm=0)

    # treeview declaration