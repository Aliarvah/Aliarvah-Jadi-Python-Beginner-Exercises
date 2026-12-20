# تمرین بازی حدس عدد با استفاده از توابع
# موضوع: تعریف تابع، پارامترها، مقدار بازگشتی و حلقه while
# دوره آموزش پایتون جادی
# Python - Number Guessing Game with Functions

import random  # وارد کردن ماژول random برای تولید عدد تصادفی


def welcome():  # تابع نمایش پیام خوش‌آمدگویی
    print("khosh omadi be bazi ma")
    print("az 1 ta 100 ye adad hats bezan")


def your_number():  # تابع دریافت عدد حدس زده شده از کاربر
    N = int(input("send your number : "))
    return N  # برگرداندن عدد وارد شده


def moghayese(random_number, nuumber):  # تابع مقایسه عدد کاربر با عدد تصادفی
    if random_number > nuumber:  # اگر عدد کامپیوتر بزرگ‌تر باشد
        print("no no no your number so low")

    elif random_number < nuumber:  # اگر عدد کامپیوتر کوچک‌تر باشد
        print("noooooo your number so up")

    elif random_number == nuumber:  # اگر دو عدد برابر باشند
        print("yeeeeeeeeeeeeeees you win")


def win(cumputer, number):  # تابع بررسی برنده شدن کاربر
    x = cumputer == number
    return x  # برگرداندن نتیجه مقایسه


def finish():  # تابع نمایش پیام پایان بازی
    print("this is finish game")


C_num = random.randint(1, 100)  # تولید عدد تصادفی بین ۱ تا ۱۰۰
print(C_num)  # نمایش عدد تصادفی (برای آزمایش برنامه)

num = None  # مقدار اولیه حدس کاربر

welcome()  # اجرای تابع خوش‌آمدگویی

while not win(C_num, num):  # تکرار بازی تا زمانی که کاربر برنده نشده
    num = your_number()  # دریافت حدس جدید از کاربر
    moghayese(C_num, num)  # مقایسه حدس کاربر با عدد تصادفی

finish()  # نمایش پیام پایان بازی