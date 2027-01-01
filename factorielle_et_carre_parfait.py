def factorielle (n):
    res = 1
    for i in range(1, n+1):
     res = res * i
    return res
print(factorielle(5))
print(factorielle(0))
print(factorielle(5))

def est_carre_parfait(nombre):
   i = 0

   while i * i <= nombre:

      if i * i == nombre:
            return True

      i += 1

   return False


print(est_carre_parfait(49))
print(est_carre_parfait(30))


