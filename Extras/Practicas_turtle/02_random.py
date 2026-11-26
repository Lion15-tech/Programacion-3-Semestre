import turtle as t
from random import random

for i in range(50):
    pasos = int(random() * 100)
    angulo = int(random() * 360)
    t.right(angulo)
    t.fd(pasos)

t.mainloop()
