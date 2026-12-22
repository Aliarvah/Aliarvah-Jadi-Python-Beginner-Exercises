# تمرین مجموع مربع دو عدد
# موضوع: تعریف تابع، پارامترها، توان و استفاده از return
# دوره آموزش پایتون جادی
# Python - Sum of Squares

def sum_of_squares(adad_1, adad_2):  # تعریف تابع برای محاسبه مجموع مربع دو عدد
    adad_1 = adad_1 ** 2  # محاسبه مربع عدد اول
    adad_2 = adad_2 ** 2  # محاسبه مربع عدد دوم
    ghavab = adad_1 + adad_2  # جمع مربع دو عدد
    return ghavab  # برگرداندن نتیجه محاسبه

x = int(input("adad aval : "))  # دریافت عدد اول از کاربر
y = int(input("adad dovom : "))  # دریافت عدد دوم از کاربر

z = sum_of_squares(x, y)  # ارسال دو عدد به تابع و دریافت نتیجه
print(z)  # نمایش مجموع مربع دو عدد