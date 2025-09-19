from dataaccess.product import init_db, add_product, delete_product, get_products
from controller.product_controller import get_expired_products, get_total_price

# آماده سازی دیتابیس
init_db()

# اضافه کردن محصولات تستی
add_product({"ID": 1, "title": "شیر", "brand": "کاله", "price": 10000, "expire_date": "2025-09-10"})
add_product({"ID": 2, "title": "پنیر", "brand": "میهن", "price": 20000, "expire_date": "2025-12-31"})
add_product({"ID": 3, "title": "کره", "brand": "کاله", "price": 15000, "expire_date": "2025-08-01"})

# تست گرفتن همه کالاها
print("همه کالاها:")
for p in get_products():
    print(p)

# تست کالاهای تاریخ مصرف گذشته
print("\nکالاهای تاریخ مصرف گذشته:")
for p in get_expired_products():
    print(p)

# تست جمع کل مبلغ
print("\nجمع کل مبلغ:")
print(get_total_price())

# تست حذف کالا
delete_product(2)
print("\nبعد از حذف کالا با ID=2:")
for p in get_products():
    print(p)
