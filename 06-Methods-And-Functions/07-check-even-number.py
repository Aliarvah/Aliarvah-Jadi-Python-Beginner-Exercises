# تمرین بررسی زوج یا فرد بودن عدد
# موضوع: تعریف تابع، شرط if و استفاده از return
# دوره آموزش پایتون جادی
# Python - Check Even Number

def is_even(number):  # تعریف تابع برای بررسی زوج یا فرد بودن عدد
    if number % 2 == 0:  # بررسی باقی‌مانده تقسیم عدد بر ۲
        return True  # اگر باقی‌مانده صفر باشد، عدد زوج است
    elif number % 2 != 0:  # بررسی فرد بودن عدد
        return False  # اگر باقی‌مانده صفر نباشد، عدد فرد است

x = int(input("ye adad vared konide : "))  # دریافت عدد از کاربر
print(is_even(x))  # نمایش نتیجه تابع