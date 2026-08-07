#Quran Ayah Tracker with Python#

total_ayat = 0
answer = "yes"

while answer == "yes":
    count = input("how many new ayat you did you memorize ?: ")

    if count.isdigit():
        total_ayat = total_ayat + int(count)
    else:
        print("Please enter a valid number !! ")

    answer = input("Did you memorize any new ayat? (yes / no): ").strip()
print(f"total ayat you memorized is {total_ayat}")  

