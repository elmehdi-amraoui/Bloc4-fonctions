
def prix_course(conpteur,heure):
    if conpteur < 0 or heure < 0 or heure > 23 :
        return "une erreur se produite !!!"
    elif heure >= 20 or heure < 6:
        return conpteur * 1.5
    else :
        return conpteur
prix_course( 10 , 19)
prix_course( 10 , 20)
prix_course( 10 , 5)
# prix = prix_course(10,20)
# prix = prix_course(10,5)
# prix = prix_course( 10 , 19)
# prix = prix_course(10,20)
# prix = prix_course(10,5)
# print(f"{prix} DH.")
assert prix_course(10,19) == 10
# rs1, rs2 = prix_course(10,19)
# print("all is good ")
# assert prix_course(10,20) == 15.0
# assert prix_course(10,5) == 15.0

