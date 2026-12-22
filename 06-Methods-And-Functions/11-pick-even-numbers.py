# تمرین انتخاب اعداد زوج
# موضوع: تابع، *args، حلقه for، شرط if و تاپل
# دوره آموزش پایتون جادی
# Python - Pick Even Numbers

def pick_evens(*args):  # تعریف تابع برای پیدا کردن اعداد زوج
    x = ()  # ساخت تاپل خالی
    for i in args:  # پیمایش اعداد دریافتی
        x = tuple(x)  # تبدیل متغیر به تاپل
        if i % 2 == 0:  # بررسی زوج بودن عدد
            x = list(x)  # تبدیل تاپل به لیست
            x.append(i)  # اضافه کردن عدد زوج به لیست
    return x  # برگرداندن نتیجه

adadha = ()  # ساخت تاپل برای ذخیره اعداد
a = True  # متغیر کنترل حلقه

while a:
    y = input("adad ha ra vared kon : ")  # دریافت ورودی از کاربر
    if y.isdigit():
        z = list(adadha)  # تبدیل تاپل به لیست
        z.append(int(y))  # اضافه کردن عدد به لیست
        adadha = tuple(z)  # تبدیل لیست به تاپل
    elif y == "":
        a = False  # توقف حلقه در صورت ورودی خالی
    else:
        a = False  # توقف حلقه در صورت ورودی غیرعددی

print(adadha)  # نمایش اعداد واردشده
print(pick_evens(*adadha))  # نمایش اعداد زوج