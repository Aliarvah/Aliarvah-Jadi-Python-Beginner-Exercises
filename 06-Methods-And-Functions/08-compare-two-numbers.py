# تمرین مقایسه دو عدد
# موضوع: تعریف تابع، دریافت ورودی داخل تابع و استفاده از return
# دوره آموزش پایتون جادی
# Python - Compare Two Numbers

def is_greater():  # تعریف تابع برای مقایسه دو عدد
    a = int(input("adad aval : "))  # دریافت عدد اول
    b = int(input("adad dovom : "))  # دریافت عدد دوم

    if a > b:  # بررسی بزرگ‌تر بودن عدد اول از عدد دوم
        return True  # اگر عدد اول بزرگ‌تر باشد، True برمی‌گرداند
    elif a <= b:  # اگر عدد اول کوچک‌تر یا مساوی باشد
        return False  # مقدار False برمی‌گرداند

print(is_greater())  # اجرای تابع و نمایش نتیجه