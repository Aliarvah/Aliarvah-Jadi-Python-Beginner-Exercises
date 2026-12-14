import os

chapters = [
    "01-Introduction",
    "02-Installation",
    "03-Data-Structures",
    "04-Comparison-Operators",
    "05-Conditions-And-Loops",
    "06-Methods-And-Functions",
    "07-OOP",
    "08-Modules-And-Packages",
    "09-Error-Handling",
    "10-Decorators",
    "11-Generators",
    "12-Advanced-Modules",
    "13-Web-Scraping",
    "14-Image-Processing",
    "15-Data-Files",
    "16-Web-Modules",
    "17-Advanced-Data-Structures",
    "18-Final-Project",
    "19-Bonus"
]

for chapter in chapters:
    os.makedirs(chapter, exist_ok=True)

print("All chapter folders created successfully!")