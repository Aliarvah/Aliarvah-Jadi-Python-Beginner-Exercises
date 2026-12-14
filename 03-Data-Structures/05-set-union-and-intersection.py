# تمرین جادوگر شهر پایتون
# موضوع: اجتماع و اشتراک مجموعه‌ها
# دوره آموزش پایتون جادی
# Python Set - Union and Intersection

# ساخت دو مجموعه
SetA = {1, 2, 3, 4}
SetB = {3, 4, 5, 6}

# پیدا کردن اجتماع دو مجموعه
u = SetA.union(SetB)

# پیدا کردن اشتراک دو مجموعه
i = SetA.intersection(SetB)

# نمایش نتایج در دو خط
print(u)
print(i)