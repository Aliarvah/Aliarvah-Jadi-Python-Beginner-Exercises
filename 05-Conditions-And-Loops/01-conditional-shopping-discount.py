# تمرین فروشگاه مشروط
# موضوع: استفاده از شرط‌های if و elif و else
# دوره آموزش پایتون جادی
# Python Conditional Shopping Discount

# دریافت مبلغ خرید از کاربر

# دریافت مبلغ خرید از کاربر
mablagh_kharid = int(input("Mablagh kharid khod ra vared konid: "))

# بررسی شرایط تخفیف
if mablagh_kharid > 50000:
    mablagh_kharid = mablagh_kharid * 0.8
    print("Kharid ba 20% takhfif:", mablagh_kharid)

elif mablagh_kharid >= 20000:
    mablagh_kharid = mablagh_kharid * 0.9
    print("Kharid ba 10% takhfif:", mablagh_kharid)

else:
    print("Kharid bedone takhfif:", mablagh_kharid)


