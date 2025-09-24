import math
a=int(input("zadaj mi stranu a:"))
b=int(input("zadaj mi stranu b:"))
c=int(input("zadaj mi stranu c:"))
if a+b>c and a+c>b and b+c>a:
    print("je to trojuholník")
    if (a**2+b**2==c**2) or (a**2+c**2==b**2) or (c**2+b**2==a**2):
        print("je pravouhlý")
    if (a==b==c):
        print("je rovnostranný")
        #testujem ci je rovnoramenny
    if (a==b and a!=c) or (a==c and b!=c) or (b==c and c!=a):
        print("je rovnoramenný")
o=a+b+c
#polovickny obvod
po=o/2
S= (po*(po-a)*(po-b)*(po-c))**0.5
va=S*2/a
vb=S*2/b
vc=S*2/c
pol_vpis=S/po
pol_opis= (a*b*c)/4*S
#pocitame uhly
alpha=round(math.degrees(math.acos((b**2+c**-a**2)/(2*b*c))),2)
beta = round(math.degrees(math.acos((a**2+c**2-b**2)/(2*a*c))),2)
gama=round(math.degrees(math.acos((a**2+b**2-c**2)/(2*a*b))),2)
#pol_opis2= a/2*math.sin* alpha
print("obvod je:",o)
print("obsah je",S)
print("vysky su:",va,vb, vc)
print("polomer vpisanej je:", pol_vpis)
print("polomer opisanej je:", pol_opis)
print ("uhly sú", alpha, beta, gama)
#obvod, obsah, uhly, výšky, taznice, polomer vpisanej, opisanej kruznice, stredne prriecky, typ trojuhol. rovnostranny atd