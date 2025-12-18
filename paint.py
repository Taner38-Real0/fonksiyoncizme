import turtle   # yazı modülü
def basla(x,y):
    kalem.goto(x,y)  #tıkladığı yere gitme komutu!
    kalem.down()
def bitir(x,y):
    kalem.up()
def kirmizi():
    kalem.color("red")
def siyah():
    kalem.color("black")
def pembe():
    kalem.color("violet")
def sil():
    kalem.clear()
def kalemartır():
    kalem.pensize(kalem.pensize(+2))
def kalemazalt():
    kalem.pensize(kalem.pensize(-2))

ekran=turtle.Screen()       #her zaman sonuna parantez aç kapa
ekran.bgcolor("white")

kalem=turtle.Turtle()
kalem.color("violet")
kalem.pensize(20)
kalem.shape("circle")
ekran.listen()

#ekran.onclick(basla)
kalem.onrelease(bitir)
kalem.ondrag(basla)
ekran.onkeypress(kirmizi,"1")
ekran.onkeypress(siyah,"2")
ekran.onkeypress(pembe,"0")
ekran.onkeypress(sil,"q")
ekran.onkeypress(kalemartır,"a")
ekran.onkeypress(kalemazalt,"z")

turtle.goto(-950,-450)
turtle.write("1= Kırmızı 2= Siyah 0=Pembe q=siler  a=büyütür  z=küçültür")



turtle.done()  #her zaman en aşağıda olmalı
