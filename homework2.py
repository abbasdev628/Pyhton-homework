# 1. kart = “5382-1739-9201-9017” bank kartı məlumatını daşıyan variablein ilk 8 nömrəsini ulduzlanmış şəkildə print edin.

# card = "5382-1739-9201-9017"
# say = 0
# netice = []
# for simvol in card:
#     if simvol.isdigit() and say<8:
#         netice.append("*")
#         say+=1
#     else:
#         netice.append(simvol)

# print("".join(netice))

# 2. 15 ədədinin 4-ə bölünməsindən çıxan qalığın kubunu tapın

# result = (15%4)**3
# print(result)

# 3. 256.91872 ədədinin nöqtədən sonrakı və əvvəlki 2-ci ədədə qədər yuvarlaqlaşdırın. (2 fərqli cavab almalısınız)
#     1. 34 ədədinin əvvəlinə string metodlarının köməyilə 3 sıfır əlavə edin

# eded = 256.91872
# yuvarlaq1 = round(eded , 2)
# print(yuvarlaq1)

# yuvarlaq2 = round(eded , -2)
# print(yuvarlaq2)

# 4. Verilen floatın tam hissəsinin neçə ədəddən ibarət olduğunu göstərən program hazırlayın.
# Bunun üçün input və print funksiyalarından istifadə edin.

# eded = input("Float eded daxil edin: ")
# tam_hisse = eded.split(".")[0]
# print(len(tam_hisse))


# 5. Verilen websaytın əvvəlindəki https://www və sonundakı .az hissələrini silən 
# və istifadəçiyə göstərən program hazırlayın. (input və print ilə)


# sayt = input("websayt unvanini daxil edin: ")
# clear_sayt = sayt.removeprefix("https://www.").removeprefix("https://www").removesuffix(".az")
# print(clear_sayt)


# 6. İstifadəçinin girdiyi ədədin həm 7 həm 3 həm də 8-ə eyni anda bölünüb bölünmədiyini istifadəçiyə bildirən kod yazın.

# eded = int(input("Bir tam eded daxil edin: "))
# if eded % 7 ==0 and eded % 3 ==0 and eded % 8 ==0:
#     print(f"{eded} ededi 7e 3e ve 8e tam bolunur")

# else:
#     print(f"{eded} ededi her 3ne de bolunmur")    

# 7. 7. Verilen şəxsiyyət vəsiqəsinin düzgünlüyünü yoxlayan kod yazın. Şəxsiyyət vəsiqəsi:
#     1. Şəxsiyyət vəsiqəsi 10 characterdən ibarət olmalıdır. 
#     2. Bunun ilk 3 hərfi hərhansı bir ölkənin qısaltması olmalıdır. Misal AZE, TUR, USA. Həmin qısaltmalar böyük hərflə yazılan ingilis şriftləridir. 
#     3. Daha sonrakı 7 character isə ancaq rəqəmlərdən ibarət olmalıdır

# vesiqe = input("Sexsiyyet vesiqesini daxil edin: ").strip()
# uc_hisse = vesiqe[:3]
# yeddi_hisse = vesiqe[3:]

# if (
#     len(vesiqe) == 10
#     and uc_hisse.isalpha()
#     and uc_hisse.isupper()
#     and uc_hisse.isascii()
#     and yeddi_hisse.isdigit()
# ):
#     print("Sexsiyyet vesiqesi duzgundur.")
# else:
#     print("Sexsiyyet vesiqesi yanlisdir!")


# 8. Bank sistemi hazılayrsınız və istifadəçinin aldığı kredit miqdarına görə ödəyəcəyi yekun borcu hesablamalsınız. Faizlər aşağıdakı kimidir:
#     1. 2000 AZN altına kredit verilmir
#     2. 2000 - 10000 AZN arası 5 faiz
#     3. 10000 - 50000 AZN arası 4 faiz
#     4. 50000 - 200000 AZN arası 3 faiz
#     5. 200000 - 500000 AZN arası 2 faiz
#     6. 500000 AZN yuxarısında kredit verilmir

# meblegh = float(input("Istediyiniz kredit meblegini yazin(AZN): "))

# if meblegh < 2000:
#     print("2000 AZN`den ashagi kredit verilmir")
# elif meblegh <= 10000:
#     faiz = 5
#     yekun_borc = meblegh + (meblegh*faiz/100)
#     print(f"Faiz: {faiz}% | Yekun borc: {yekun_borc:.2f} AZN")
# elif meblegh <= 50000:
#     faiz = 4
#     yekun_borc = meblegh+(meblegh*faiz/100)
#     print(f"Faiz: {faiz}% | Yekun borc: {yekun_borc:.2f} AZN" )
# elif meblegh <= 200_000:
#     faiz = 3
#     yekun_borc = meblegh+(meblegh*faiz/100)
#     print(f"Faiz: {faiz}% | Yekun borc: {yekun_borc:.2f} AZN")
# elif meblegh <= 500_000:
#     faiz = 2
#     yekun_borc = meblegh+(meblegh*faiz/100)
#     print(f"Faiz: {faiz}% | Yekun borc: {yekun_borc:.2f} AZN")
# else:
#     print("500_000den yuxari kredit verilmir")



