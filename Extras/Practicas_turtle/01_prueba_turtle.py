from turtle import * 
import time

for steps in range(50):
    for c in ('blue', 'red', 'green'):
        color(c)
        forward(steps)
        right(30)

home()
color('red')
fillcolor('yellow')
begin_fill()
while True:
    forward(200)
    left(170)
    if abs(pos()) < 1:
        break
end_fill()
time.sleep(5)