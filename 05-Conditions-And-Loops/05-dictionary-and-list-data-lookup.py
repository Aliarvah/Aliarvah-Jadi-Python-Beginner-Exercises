# تمرین جست‌وجوی اطلاعات افراد
# موضوع: کار با لیست، دیکشنری تو در تو، حلقه for و شرط if
# دوره آموزش پایتون جادی
# Python - List and Nested Dictionary

# ساخت لیستی از نام افراد موردنظر
names = ["ali", "amir" , "reza" , "saeed" ,"arsalan" , "paniz"]

# ساخت دیکشنری اطلاعات افراد شامل سن و قد
people = {
    'ali' :{"sen" : 20 ,"ghad" : 170},
    'amir' :{"sen" : 18 ,"ghad" : 198} ,
    'reza' :{"sen" : 52 ,"ghad" : 160},
    'paniz' :{"sen" : 30 ,"ghad" : 186},
    'mamad': {"sen" : 23 ,"ghad" : 153} ,
    'masod':{"sen" : 18 ,"ghad" : 149} ,
    'hosein':{"sen" : 21 ,"ghad" : 176} ,
}

# بررسی نام تک‌تک افراد موجود در لیست
for name in names :

    # بررسی وجود نام در دیکشنری people
    if name in people:

        # نمایش نام، سن و قد فرد در صورت وجود
        print(f"I Have {name} and sen{people[name]["sen"]} and ghad {people[name]["ghad"]}")

    # اگر نام فرد در دیکشنری وجود نداشت
    else:
        print(f"I Dont Have {name} in Date ")