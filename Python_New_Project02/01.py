import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# داده‌های نمونه
products = [
    {"ID": 1, "title": "شیر", "brand": "کاله", "price": 10000, "expire_date": "2025-09-15"},
    {"ID": 2, "title": "پنیر", "brand": "میهن", "price": 20000, "expire_date": "2025-09-20"},
    {"ID": 3, "title": "کره", "brand": "کاله", "price": 15000, "expire_date": "2025-09-10"},
]

# بررسی وجود پنجره اصلی قبل از ایجاد
if 'Window' not in globals():
    Window = tk.Tk()
    Window.title("برنامه مدیریت کالاها")
    Window.geometry("500x400")

# لیست نمایش کالاهای تاریخ مصرف گذشته
expired_list_label = tk.Label(Window, text="کالاهای تاریخ مصرف گذشته:")
expired_list_label.pack(pady=5)

expired_list = tk.Listbox(Window, width=60)
expired_list.pack(pady=5)

# تابع برای نمایش کالاهای تاریخ مصرف گذشته
def show_expired_products():
    today = datetime.today()
    expired_list.delete(0, tk.END)  # پاک کردن لیست قبل
    for p in products:
        expire_date = datetime.strptime(p["expire_date"], "%Y-%m-%d")
        if expire_date < today:
            expired_list.insert(tk.END, f'{p["title"]} ({p["brand"]}) - تاریخ انقضا: {p["expire_date"]}')

# تابع برای محاسبه جمع کل مبلغ
def calculate_total():
    total = sum(p["price"] for p in products)
    messagebox.showinfo("جمع کل مبلغ", f"جمع کل مبلغ: {total} تومان")

# دکمه جمع کل مبلغ
total_button = tk.Button(Window, text="محاسبه جمع کل مبلغ", command=calculate_total)
total_button.pack(pady=10)

# وقتی برنامه باز شد، کالاهای تاریخ مصرف گذشته نمایش داده شود
show_expired_products()

Window.mainloop()
