import tkinter as tk
from tkinter import messagebox
from dataaccess.product import init_db, add_product
from controller.product_controller import get_expired_products, get_total_price
from utils.helpers import is_valid_date, format_currency

# آماده سازی دیتابیس
init_db()

# توابع GUI
def add_new_product():
    try:
        product_id = int(entry_id.get())
        title = entry_title.get()
        brand = entry_brand.get()
        price = int(entry_price.get())
        expire_date = entry_expire.get()

        if not is_valid_date(expire_date):
            messagebox.showerror("خطا", "تاریخ معتبر نیست! فرمت: YYYY-MM-DD")
            return

        product = {
            "ID": product_id,
            "title": title,
            "brand": brand,
            "price": price,
            "expire_date": expire_date
        }
        add_product(product)
        messagebox.showinfo("موفق", "کالا اضافه شد!")
        clear_entries()
    except ValueError:
        messagebox.showerror("خطا", "لطفاً اطلاعات را صحیح وارد کنید!")

def clear_entries():
    entry_id.delete(0, tk.END)
    entry_title.delete(0, tk.END)
    entry_brand.delete(0, tk.END)
    entry_price.delete(0, tk.END)
    entry_expire.delete(0, tk.END)

def show_expired():
    expired_list.delete(0, tk.END)
    for p in get_expired_products():
        expired_list.insert(tk.END, f"{p['title']} ({p['brand']}) - تاریخ انقضا: {p['expire_date']}")

def show_total():
    total = get_total_price()
    messagebox.showinfo("جمع کل مبلغ", format_currency(total))

# ساخت پنجره اصلی
Window = tk.Tk()
Window.title("مدیریت کالاها")
Window.geometry("600x500")

# فیلدها
tk.Label(Window, text="ID محصول").pack()
entry_id = tk.Entry(Window)
entry_id.pack()

tk.Label(Window, text="اسم کالا").pack()
entry_title = tk.Entry(Window)
entry_title.pack()

tk.Label(Window, text="برند کالا").pack()
entry_brand = tk.Entry(Window)
entry_brand.pack()

tk.Label(Window, text="قیمت").pack()
entry_price = tk.Entry(Window)
entry_price.pack()

tk.Label(Window, text="تاریخ انقضا (YYYY-MM-DD)").pack()
entry_expire = tk.Entry(Window)
entry_expire.pack()

# دکمه‌ها
tk.Button(Window, text="اضافه کردن کالا", command=add_new_product).pack(pady=5)
tk.Button(Window, text="کالاهای تاریخ مصرف گذشته", command=show_expired).pack(pady=5)
tk.Button(Window, text="جمع کل مبلغ", command=show_total).pack(pady=5)

# لیست نمایش کالاهای تاریخ گذشته
expired_list = tk.Listbox(Window, width=70)
expired_list.pack(pady=10)

Window.mainloop()
