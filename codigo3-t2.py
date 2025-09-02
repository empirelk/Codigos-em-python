# codigo principal
import time

for i in range(50):


    vresto = i % 2

    if (vresto == 0):
        print("contador é: ", i, "é par")
    else:
        print("contador é: ", i, "é impar")

time.sleep(0.05)


