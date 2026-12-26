# 1-dən 100-ə kimi olan bütün ədədlərin toplamını tapın (1+2+3+...+99+100)
a=0
for i in range(1 , 101):
    a+=i

print(a)



# 2.   100000-dən aşağı doğru gedərək 9999-a bölünən ilk ədədi konsolda göstərin.

for i in range(100_000 , 1 , -1):
    if i%9999==0:
        print(f"9999a bolunen ilk eded: {i}")
        break


# 3. 'Men her gun Python oyrenirem' bu stringin saitlər çıxarılmış vəziyyətini konsolda göstərin.

sentence = "Men her gun Pyhton oyrenirem"
saitler = "aıoueəiöü"
result = ""
for herf in sentence:
    if herf not in saitler:
        result += herf

print(result)