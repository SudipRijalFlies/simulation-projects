import time
import random
import matplotlib.pyplot as plt
import math
plt.ion()
update_time=0.5
max_values=100
slope=0.5
if slope>0:
    if slope>1:
        step_x=1/slope
        step_y=1
    elif slope<1:
        step_y=slope/1
        step_x=1
elif slope<0:
    if abs(slope)>1:
        step_y=-1
        step_x=1*slope
    elif abs(slope)<1:
        step_x=-1
        step_y=1*slope
print("the slope will be tan inverse of",step_y/step_x,"with an angle of",math.degrees(math.atan(step_y/step_x)))
def check_prime(x):
    if x<=1:
        return False
    for i in range(2,x):
        if x%i==0:
            return False
    return True

initial_x=random.randint(1,max_values)
initial_y=random.randint(1,max_values)
plot_x=initial_x+1
plot_y=initial_y+1
try:
    while True:
        plt.clf()
        if check_prime(int(plot_x))==check_prime(int(plot_y))==True:
            update_time=update_time*0.8
            plt.scatter(int(plot_x),int(plot_y),color="red")
        else:
            plt.scatter(int(plot_x),int(plot_y),color="green")
        step_x=step_x*(plot_x-initial_x)/abs(plot_x-initial_x)
        step_y=step_y*(plot_y-initial_y)/abs(plot_y-initial_y)
        if not (0 < plot_x + step_x <= max_values):
            step_x *= -1
        if not (0 < plot_y + step_y <= max_values):
            step_y *= -1
        plot_x += step_x
        plot_y += step_y
        plot_x=plot_x+step_x
        plot_y=plot_y+step_y
        plt.xlim(0,max_values)
        plt.ylim(0,max_values)
        plt.grid(True)
        plt.pause(update_time)
except KeyboardInterrupt:
    print("control + C from keyboard")
    plt.close(all)
finally:
    plt.ioff()

        