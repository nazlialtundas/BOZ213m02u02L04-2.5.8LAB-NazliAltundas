#m02u02l04
# Anagram Kontrolü

str_1 = input("Enter the first string: ")
str_2 = input("Enter the second string: ")

str_1 = str_1.replace(" ", "").lower()
str_2 = str_2.replace(" ", "").lower()

if str_1 == "" or str_2 == "":
    print("Anagram değil...")

elif sorted(str_1) == sorted(str_2):
    print("Anagram")

else:
    print("Anagram değil...")
