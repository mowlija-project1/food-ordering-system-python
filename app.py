import tkinter as tk
from tkinter import messagebox

# MENU DATA
menu = {
    "Pizza": 200,
    "Coffee": 20,
    "Cappuccino": 150,
    "Pasta": 80,
    "Ice Cream": 50,
    "Burger": 100
}

orders = {}

# ADD ITEM FUNCTION
def add_item():
    item = listbox.get(tk.ACTIVE)
    qty = qty_entry.get()

    if not qty.isdigit():
        messagebox.showerror("Error", "Enter valid quantity")
        return

    qty = int(qty)

    if item in orders:
        orders[item] += qty
    else:
        orders[item] = qty

    update_order()

# UPDATE ORDER DISPLAY
def update_order():
    order_text.delete(1.0, tk.END)
    total = 0

    for item, qty in orders.items():
        price = menu[item] * qty
        order_text.insert(tk.END, f"{item} x{qty} = {price}\n")
        total += price

    total_label.config(text=f"Total: ₹{total}")

# REMOVE ITEM FUNCTION
def remove_item():
    item = listbox.get(tk.ACTIVE)

    if item in orders:
        del orders[item]
        update_order()
    else:
        messagebox.showwarning("Warning", "Item not in order")

# APPLY COUPON
def apply_coupon():
    code = coupon_entry.get()
    total = 0

    for item, qty in orders.items():
        total += menu[item] * qty

    if code == "Mowli20":
        discount = total * 0.2
        total -= discount
        messagebox.showinfo("Success", "20% Discount Applied!")
    else:
        messagebox.showerror("Error", "Invalid Coupon")

    total_label.config(text=f"Total: ₹{int(total)}")

# WINDOW
root = tk.Tk()
root.title("Food Ordering App")
root.geometry("450x600")
root.configure(bg="#f5f5f5")

# TITLE
title = tk.Label(root, text="Food Ordering System", font=("Arial", 16, "bold"), bg="#f5f5f5")
title.pack(pady=10)

# MENU LIST
listbox = tk.Listbox(root, font=("Arial", 12), height=8)
for item in menu:
    listbox.insert(tk.END, item)
listbox.pack(pady=10)

# QUANTITY
qty_label = tk.Label(root, text="Enter Quantity:", bg="#f5f5f5")
qty_label.pack()

qty_entry = tk.Entry(root)
qty_entry.pack(pady=5)

# BUTTONS
add_btn = tk.Button(root, text="Add Item", width=15, bg="green", fg="white", command=add_item)
add_btn.pack(pady=5)

remove_btn = tk.Button(root, text="Remove Item", width=15, bg="red", fg="white", command=remove_item)
remove_btn.pack(pady=5)

# ORDER DISPLAY
order_text = tk.Text(root, height=10, width=40)
order_text.pack(pady=10)

# COUPON
coupon_label = tk.Label(root, text="Enter Coupon Code:", bg="#f5f5f5")
coupon_label.pack()

coupon_entry = tk.Entry(root)
coupon_entry.pack(pady=5)

coupon_btn = tk.Button(root, text="Apply Coupon", command=apply_coupon)
coupon_btn.pack(pady=5)

# TOTAL
total_label = tk.Label(root, text="Total: ₹0", font=("Arial", 14, "bold"), bg="#f5f5f5")
total_label.pack(pady=10)

# RUN APP
root.mainloop()
