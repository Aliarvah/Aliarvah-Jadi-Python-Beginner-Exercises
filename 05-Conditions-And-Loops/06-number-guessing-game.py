# تمرین بازی حدس عدد
# موضوع: حلقه while، شرط‌های if و elif و ماژول random
# دوره آموزش پایتون جادی
# Python - Number Guessing Game

from random import *  # وارد کردن ابزارهای تولید اعداد تصادفی

javab = randint(1, 100)  # تولید یک عدد تصادفی بین ۱ تا ۱۰۰
adad = 0  # مقدار اولیه حدس بازیکن
joon = 20  # تعداد فرصت‌های بازیکن

while adad != javab:  # تا زمانی که حدس بازیکن درست نشده، بازی ادامه دارد
    adad = int(input("hatse khod ra vared konid : "))  # دریافت حدس بازیکن

    if adad > javab:  # اگر حدس بازیکن بزرگ‌تر از جواب باشد
        joon = joon - 1  # یک فرصت از بازیکن کم می‌شود
        print(f"adad man kochik tare jonet = {joon}")  # نمایش راهنمایی و فرصت باقی‌مانده

    elif adad < javab:  # اگر حدس بازیکن کوچک‌تر از جواب باشد
        joon = joon - 1  # یک فرصت از بازیکن کم می‌شود
        print(f"javab man bozorg tare jonet = {joon}")  # نمایش راهنمایی و فرصت باقی‌مانده

    elif adad == javab:  # اگر حدس بازیکن درست باشد
        print("woooow afarin")  # اعلام برنده شدن بازیکن

    if joon == 0 and adad != javab:  # بررسی تمام شدن فرصت‌ها
        print("bakhti badbakht XDDDDD")  # اعلام باخت بازیکن
        break  # خروج از حلقه و پایان بازی