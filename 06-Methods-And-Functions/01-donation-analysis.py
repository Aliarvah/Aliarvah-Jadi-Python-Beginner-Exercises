# تمرین تحلیل کمک‌های مالی
# موضوع: استفاده از دیکشنری، تابع، حلقه for و شرط if
# دوره آموزش پایتون جادی
# Python - Donation Analysis

doneyt = {
    "ali": 200,
    "amir": 20,
    "arman": 35,
    "farshad": 40
}

def don_analiz(don):  # تعریف تابع برای تحلیل کمک‌های مالی
    esm = ''  # ذخیره نام فردی که بیشترین کمک را کرده است
    jam = 0  # مجموع تمام کمک‌های مالی
    tedad = 0  # تعداد افراد کمک‌کننده
    max_dono = 0  # بیشترین مبلغ کمک مالی

    for name, dono in don.items():  # پیمایش نام افراد و مبلغ کمک آن‌ها
        jam = jam + dono  # اضافه کردن مبلغ به مجموع کمک‌ها
        tedad = tedad + 1  # افزایش تعداد افراد

        if dono > max_dono:  # بررسی بیشتر بودن مبلغ از بیشترین کمک قبلی
            esm = name  # ذخیره نام فرد
            max_dono = dono  # به‌روزرسانی بیشترین مبلغ کمک

    myangin = jam // tedad  # محاسبه میانگین کمک‌های مالی

    return myangin, jam, esm  # برگرداندن میانگین، مجموع و نام فرد

myangin, jam, max_dono = don_analiz(doneyt)  # دریافت خروجی‌های تابع

print(f"bishtarin dono {max_dono}")  # نمایش نام فردی که بیشترین کمک را کرده
print(f"jam dono {jam}")  # نمایش مجموع کمک‌ها
print(f"myangin dono {myangin}")  # نمایش میانگین کمک‌ها