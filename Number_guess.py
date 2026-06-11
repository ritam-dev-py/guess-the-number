import random
m=random.randint(1,501)
attempts=0
while True:
    n=int(input("enter your guessed number->"))
    attempts += 1
    if n>m :
        print('your number is too high')
    elif n<m:
        print('your number is too low')
    else:
        print('YOU WON!')
        print('attempts:',attempts)
        break
input('press enter to exit')
