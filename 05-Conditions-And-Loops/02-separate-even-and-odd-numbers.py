# تمرین جداسازی اعداد زوج و فرد
# موضوع: استفاده از حلقه for و شرط if برای جداسازی اعداد
# دوره آموزش پایتون جادی
# Python - Separate Even and Odd Numbers

# ساخت لیست اعداد اولیه

list_adad = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ساخت دو لیست خالی
Z = []
F = []

# بررسی تک‌تک اعداد
for adad in list_adad:

    # اگر عدد زوج بود
    if adad % 2 == 0:
        Z.append(adad)

    # اگر عدد فرد بود
    else:
        F.append(adad)

# نمایش لیست‌ها
print("Adad Zoje:", Z)
print("Adad Fard:", F)
