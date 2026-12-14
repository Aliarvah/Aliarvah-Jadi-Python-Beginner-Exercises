import os

chapters = [
    "01-Command-Line",
    "02-Python-Installation",
    "03-First-Program",
    "04-Data-Types",
    "05-Numbers",
    "06-Variables",
    "07-Strings",
    "08-String-Methods",
    "09-String-Formatting",
    "10-Lists",
    "11-Dictionaries",
    "12-Tuples",
    "13-Sets",
    "14-Booleans",
    "15-File-IO"
]

for chapter in chapters:
    os.makedirs(chapter, exist_ok=True)

    with open(os.path.join(chapter, "README.md"), "w", encoding="utf-8") as file:
        file.write(f"# {chapter}\n\n")
        file.write("تمرین‌های این بخش از دوره مقدماتی پایتون جادی.\n")

print("All chapters created successfully!")