# 1.Istifadəçi sizə "5 salam" şəklində solda ədəd, ortada, boşluq, sağda isə bir input verəcək.
# Buna əsasən sağdakı yazını istifadəçinin qeyd etdiyi ədəd qədər yazıb, istifadəçiyə qaytarın.
# Örnək yuxaridakı inputun outputu salam salam salam salam salam 

# question = input("Eded ve deyer daxil edin: ")
# question = question.split()
# # print(question)
# output = [question[1] for i in range(0 , int(question[0]))]
# print(output) #------ 1ci variant kimi
# print(" ".join(output)) # -------- 2ci variant kimi



# 2.İstifadəçinin girdiyi cümlədəki sözləri tərsinə çevirilmiş şəkildə istifadəçiyə qaytarın. Örnək:
# Input:     This is an example!
# Output:    sihT si na !elpmaxe


# sentence = "Mən hər gün Pyhton öyrənirəm"
# sentence = sentence.split()
# reverse = [word[::-1] for word in sentence]
# print(" ".join(reverse))



# 3. [2384, 12385, 13226, 653, 12362423] list içərisindəki ədədlərin key olduğu və 
# value-ların həmin ədədlərin rəqəm sayı olduğu bir dictionary hazırlayın

# summa = [2384, 12385, 13226, 653, 12362423]
# result = {n: len(str(n)) for n in summa}
# print(result)


# 4. -100-dən müsbət 100-ə qədər ədədlər arasında 7-yə bölünən ədədlərin 3-ə vurulmasından ibarət bir list qurun. 
# Bunun üçün range və list comprehensions istifadə edin.


# for i in range(-100 , 100):
    # print(i)

# result = [i*3 for i in range(-100 , 100)if i%7 ==0]
# print(result)



# 5.
# user_info = {
#     'firstname': 'Elvin',
#     'lastname': 'Huseynov',
#     'username': 'elivin_h_ov',
#     'password': '12345',
#     'birthday': '19-08-1997'
# }


# Istifadəçi sizə bir input vasitəsilə bunun kimi bir məlumat girəcək:
# `input: firstname Elcin, username elchina, birthday 18-08-2000`
# Bu inputa əsasən yuxarıdakı dictionary-ni update edin ve istifadəçiye gosterin. Misal yuxarıdakı inputa əsasən dictionary son halı aşağıdakı kimi olacaq.


# user_info = {
#     'firstname': 'Elcin',
#     'lastname': 'Huseynov',
#     'username': 'elchina',
#     'password': '12345',
#     'birthday': '18-08-2000'
# }




# user_info = {
#     'firstname': 'Elvin',
#     'lastname': 'Huseynov',
#     'username': 'elivin_h_ov',
#     'password': '12345',
#     'birthday': '19-08-1997'
# }

# user_info.update({
#         "firstname" : "Elcin",
#         "lastname" : "Huseynov",
#         "username" : "elcina",
#         "password" : "12345",
#         "birthday" : "18-08-2000"})

# print(user_info)
