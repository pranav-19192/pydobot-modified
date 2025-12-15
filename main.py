from pydobot import Dobot

try:
    dobot = Dobot(
        port='/dev/ttyACM0',
        verbose=True
    )
except Exception as e:
    print(e)
    
x, y, z, _, j1, j2, j3, j4 = dobot.pose()
print(x, y, z, j1, j2, j3, j4)

dobot.move_to(
    x,
    y,
    z,
    0,
    wait=True
)


dobot.close()