#  question 1
# a vaut None parce que la fonction ne retourne aucune valeur à affecter à a 
# question 2
def double(x):
    return x * 2
def prix_et_remise(prix):
    return prix, prix * 0.2
A, B= prix_et_remise(100)
print(A, B)
# assert double(1) == 0
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")
# question 3
def mention(note):
    return print("bonne moyenne")
mention()
