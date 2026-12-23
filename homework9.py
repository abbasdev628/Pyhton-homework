# 1. Aşağıdakı kodda sual işarələrinin yerini doldurun. Örnək outputa nəzər yetirərək nəticənin həmin formada alınmasına diqqət edin.
    
#     ```python
#     animal = input('Ferma admin paneline xos geldiniz. Axtardiginiz heyvani daxil edin: ')
#     farm = ('inek', 'keci', 'at', 'at', 'at', 'keci', 'at', 'qoyun', 'at', 'keci', 'at', 'toyuq', 'inek', 'keci', 'at', 'toyuq', 'inek', 'toyuq', 'inek', 'toyuq', 'keci', 'toyuq', 'qoyun', 'keci', 'keci', 'qoyun', 'at', 'qoyun', 'inek', 'at', 'keci', 'qoyun', 'inek', 'keci', 'qoyun', 'inek', 'toyuq', 'at', 'toyuq', 'keci', 'inek', 'toyuq', 'at', 'toyuq', 'at', 'keci', 'qoyun', 'keci', 'keci', 'inek')
#     qiymetler = {'at': 1200, 'inek': 900, 'toyuq': 50, 'keci': 300, 'qoyun': 150}
#     text = f"""
#     Axtarilan Heyvan: {???????}
#     Fermadaki {???????} sayi:  {???????}
#     Diger heyvanlara olan faizi: {???????}
#     {???????} umumi qiymeti: {???????} AZN
#     """
#     print(text)



# animal = (
#     input("Ferma admin paneline xos geldiniz. Axtardiginiz heyvani daxil edin: ")
#     .strip()
#     .lower()
# )

# farm = (
#     "inek",
#     "keci",
#     "at",
#     "at",
#     "at",
#     "keci",
#     "at",
#     "qoyun",
#     "at",
#     "keci",
#     "at",
#     "toyuq",
#     "inek",
#     "keci",
#     "at",
#     "toyuq",
#     "inek",
#     "toyuq",
#     "inek",
#     "toyuq",
#     "keci",
#     "toyuq",
#     "qoyun",
#     "keci",
#     "keci",
#     "qoyun",
#     "at",
#     "qoyun",
#     "inek",
#     "at",
#     "keci",
#     "qoyun",
#     "inek",
#     "keci",
#     "qoyun",
#     "inek",
#     "toyuq",
#     "at",
#     "toyuq",
#     "keci",
#     "inek",
#     "toyuq",
#     "at",
#     "toyuq",
#     "at",
#     "keci",
#     "qoyun",
#     "keci",
#     "keci",
#     "inek",
# )

# qiymetler = {
#     "at": 1200,
#     "inek": 900,
#     "toyuq": 50,
#     "keci": 300,
#     "qoyun": 150,
# }

# say = farm.count(animal)
# faiz = (say / len(farm)) * 100
# umumi_qiymet = say * qiymetler[animal]

# text = f"""
# Axtarilan Heyvan: {animal}
# Fermadaki {animal} sayi:  {say}
# Diger heyvanlara olan faizi: {faiz:.2f}%
# {animal} umumi qiymeti: {umumi_qiymet} AZN
# """
# print(text)
