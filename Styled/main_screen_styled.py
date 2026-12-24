
from tkinter import *
from product_entry_styled import *
from supplier_entry_styled import *
from purchase_order_entry_styled import *
from product_list_styled import *
from supplier_list_styled import *
from purchase_order_list import *
from customer_entry_styled import *
from customer_list_styled import *

# Entry Functions

def product_entry_form():
    product_entry()

def supplier_entry_form():
    supplier_entry()

def purchase_order_entry_form():
    purchase_order_entry()

def customer_entry_form():
    customer_entry()

# Display Functions

def product_list_display():
    product_list()

def supplier_list_display():
    supplier_list()

def purchase_order_list_display():
    purchase_list()

def customer_list_display():
    customer_list()


# Main Window

main_window = Tk()
main_window.title("Fashion Frenzy Management")
main_window.geometry("890x720+230+5")
main_window.configure(bg="#F1F5F9")
main_window.resizable(False, False)

window = Frame(main_window, bg="#FFFFFF", padx=35, pady=25)
window.place(relx=0.5, rely=0.5, anchor=CENTER)

# Heading

l1 = Label(
    window,
    text="Fashion Frenzy",
    font=("Segoe UI", 27, "bold"),
    bg="#FFFFFF",
    fg="#243B53"
)
l1.grid(row=0, column=0, columnspan=2, pady=(5, 30))


# Section Headings

l2 = Label(
    window,
    text="Entry Forms",
    font=("Segoe UI", 17, "bold"),
    bg="#FFFFFF",
    fg="#334E68"
)
l2.grid(row=1, column=0, pady=10)

l3 = Label(
    window,
    text="Display Lists",
    font=("Segoe UI", 17, "bold"),
    bg="#FFFFFF",
    fg="#334E68"
)
l3.grid(row=1, column=1, pady=10)


# Button Styling Function

def style_button(btn):
    btn.configure(
        font=("Segoe UI", 12, "bold"),
        width=19,
        height=2,
        bg="#E6F0FA",
        fg="#243B53",
        activebackground="#C9DDF2",
        activeforeground="#243B53",
        relief=FLAT,
        bd=0,
        cursor="hand2"
    )

    btn.bind("<Enter>", lambda e: btn.config(bg="#D5E6F7"))
    btn.bind("<Leave>", lambda e: btn.config(bg="#E6F0FA"))


# Entry Buttons

b1 = Button(window, text="Product Entry", command=product_entry_form)
b1.grid(row=2, column=0, padx=20, pady=12)
style_button(b1)

b2 = Button(window, text="Supplier Entry", command=supplier_entry_form)
b2.grid(row=3, column=0, padx=20, pady=12)
style_button(b2)

b3 = Button(window, text="Purchase Order", command=purchase_order_entry_form)
b3.grid(row=4, column=0, padx=20, pady=12)
style_button(b3)

b8 = Button(window, text="Customer Entry", command=customer_entry_form)
b8.grid(row=5, column=0, padx=20, pady=12)
style_button(b8)


# Display Buttons

b4 = Button(window, text="Product Record", command=product_list_display)
b4.grid(row=2, column=1, padx=20, pady=12)
style_button(b4)

b5 = Button(window, text="Supplier Record", command=supplier_list_display)
b5.grid(row=3, column=1, padx=20, pady=12)
style_button(b5)

b6 = Button(window, text="Purchase Record", command=purchase_order_list_display)
b6.grid(row=4, column=1, padx=20, pady=12)
style_button(b6)

b7 = Button(window, text="Customer Records", command=customer_list_display)
b7.grid(row=5, column=1, padx=20, pady=12)
style_button(b7)


# Exit Button

exit_btn = Button(
    window,
    text="Exit",
    command=main_window.destroy,
    font=("Segoe UI", 12, "bold"),
    bg="#FCE8E8",
    fg="#B42318",
    activebackground="#F5CACA",
    relief=FLAT,
    bd=0,
    padx=45,
    pady=10,
    cursor="hand2"
)

exit_btn.grid(row=6, column=0, columnspan=2, pady=(25, 5))


window.mainloop()
