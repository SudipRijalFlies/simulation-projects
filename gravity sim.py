import matplotlib.pyplot as plt
import math
plt.ion()
updates_per_sec=120
update_time=dt=1/updates_per_sec
G=7500
init_planet_x=300
init_planet_y=0
planet_mass=10
sun_mass= 10000
init_vx=0
init_vy=500
final_vx=0
final_vy=0
final_planet_x=0
final_planet_y=0
try:
    while True:
        plt.clf()
        r=math.sqrt(init_planet_x**2 + init_planet_y**2)
        A=-G*sun_mass/(r**2)
        relative_angle=math.atan2(init_planet_y,init_planet_x)
        Ax=A*math.cos(relative_angle)
        Ay=A*math.sin(relative_angle)
        final_vx=init_vx+Ax*dt
        final_vy=init_vy+Ay*dt
        final_planet_x=init_planet_x+final_vx*dt
        final_planet_y=init_planet_y+final_vy*dt
        plt.xlim(-500,500)
        plt.ylim(-500,500)
        plt.grid(True)
        plt.scatter(0,0,color="#D5B60A",s=500)
        plt.scatter(final_planet_x,final_planet_y,color="brown",s=100)
        plt.draw()
        plt.pause(dt)
        init_planet_x=final_planet_x
        init_planet_y=final_planet_y
        init_vx=final_vx
        init_vy=final_vy
except KeyboardInterrupt:
    print("Stopped by keyboard...")
    plt.close("all")
    plt.ioff()

finally:
    plt.ioff()