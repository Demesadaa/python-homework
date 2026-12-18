# #task 1
sentence = "Python is an interesting programming language"

print(len(sentence))       # 1
print(sentence[:10])       # 2
print(sentence[-10:])      # 3

sentence = sentence.replace("interesting", "powerful")
print(sentence)            # 4

print(sentence.upper())   # 5
print(sentence.lower())   # 6

# task 2 
name = input("შეიყვანე სახელი: ").strip()
surname = input("შეიყვანე გვარი: ").strip()
age = input("შეიყვანე ასაკი: ").strip()
city = input("შეიყვანე ქალაქი: ").strip()
favorite_language = input("შეიყვანე საყვარელი პროგრამირების ენა: ").strip()
hobby = input("შეიყვანე ჰობი: ").strip()


print(f"========== MY PROFILE ==========\nName:{name} {surname}\nAge: {age}\nCity: {city}\nFavorite programming language: {favorite_language}\nHobby: {hobby}")




