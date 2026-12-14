# دریافت ورودی‌ها
n= int(input("add marahel 1<=n<=20 : "))
x= int(input("add jado 1<=x,=1000 : "))
# بررسی محدوده ورودی‌ها
if 1 <= n <= 20 and 1 <= x <= 1000:

    # اجرای عملیات به تعداد n مرحله
    for i in range(n):

        if x % 2 != 0:
            x = x * 2 - 1
        else:
            x = x // 2

    print(x)