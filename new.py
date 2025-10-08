
s = 0
ile = 0
while True:
   liczba = input()
   if liczba == "stop":
       break
   ile += 1
   s += float(liczba)
print(s/ile)