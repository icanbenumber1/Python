import random
import pyglet
score=0
error=0
while True:
    if score<10:
        a=random.randint(1,10)
        b=random.randint(1,10)
    elif score>=10 and score<15:
        a=random.randint(10, 100)
        b=random.randint(1, 10)
    elif score>=15 and score<20:
        a=random.randint(10, 100)
        b=random.randint(1, 15)
    elif score>=20:
        a=random.randint(10, 100)
        b=random.randint(10, 20)
    print(a, "*", b, "=", end=" ")
    c=int(input())
    if c==a*b:
        music=pyglet.resource.media("yes.mp3")
        music.play()
        print("Correct")
        score+=1
    else:
        music=pyglet.resource.media("no.mp3")
        music.play()
        print("Wrong")
        error+=1
    if error==3:
        music=pyglet.resource.media("over.mp3")
        music.play()
        print("Game over")
        break
      
