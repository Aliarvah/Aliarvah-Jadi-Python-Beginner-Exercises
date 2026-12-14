# تمرین دیکشنری حاوی میوه
# موضوع: ساخت، ویرایش و حذف عناصر دیکشنری
# دوره آموزش پایتون جادی
# Python Dictionary - Update and Delete


# ساخت دیکشنری قیمت میوه‌ها
fruit_prices = {
    "apple": 1500,
    "banana": 1000,
    "orange": 1200
}

# تغییر قیمت موز به 1100
fruit_prices["banana"] = 1100

# حذف سیب از دیکشنری
del fruit_prices["apple"]

# نمایش دیکشنری نهایی
print(fruit_prices)