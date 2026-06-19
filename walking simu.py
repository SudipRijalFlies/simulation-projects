import random
import time
import sys
import matplotlib.pyplot as plt
plt.ion()
updates_per_sec=100
updates_time=1/updates_per_sec
x_max=20
x_min=0
y_max=20
y_min=0
total_iteration=0
max_visits=0
most_freq_coord=(0,0)
past_x1=x_max//2
past_y1=y_max//2
past_x2=x_max//2
past_y2=y_max//2
past_x3=x_max//2
past_y3=y_max//2
initial_x=x_max//2
initial_y=y_max//2
status="static"
movement_choices=["left","right","upward","downward"]
weights=[0.19,0.21,0.5,0.1]
current_x=x_max//2
current_y=y_max//2
coordinates=[0]
coordinates_count={0}
grid=[[0 for i in range(y_max+1)] for j in range(x_max+1)]
def movement_math(a):
    global past_x1,past_x2,past_x3,past_y1,past_y2,past_y3,initial_x,initial_y,current_x,current_y
    past_y3=past_y2
    past_y2=past_y1
    past_y1=initial_y
    initial_y=current_y
    past_x3=past_x2
    past_x2=past_x1
    past_x1=initial_x
    initial_x=current_x
    if a=="left":
        current_x=current_x-1
        current_y=current_y
    elif a=="right":
        current_x=current_x+1
        current_y=current_y
    elif a=="upward":
        current_x=current_x
        current_y=current_y+1
    elif a=="downward":
        current_x=current_x
        current_y=current_y-1 
    current_x = max(min(current_x, x_max), x_min)
    current_y = max(min(current_y, y_max), y_min)
    grid[current_x][current_y]+=1
try:    
    while True:
        no_of_visited=0
        plt.clf()
        if current_x-initial_x==0 and current_y-initial_y==0:
            status="static"
            weights=[0.25,0.25,0.25,0.25]
            next=random.choices(movement_choices, weights=weights, k=1)[0]### it is taking list and not value adding[0] selects 0th value which will be the single value in the list
            movement_math(next)
        elif current_x-initial_x>0 and current_y-initial_y==0:
            status="x_positive"
            weights=[0.05,0.6,0.13,0.17]
            next=random.choices(movement_choices, weights=weights, k=1)[0]
            movement_math(next)
        elif current_x-initial_x==0 and current_y-initial_y>0:
            status="y_positive"
            weights=[0.13,0.17,0.6,0.05]
            next=random.choices(movement_choices, weights=weights, k=1)[0]
            movement_math(next)
        elif current_x-initial_x<0 and current_y-initial_y==0:
            status="x_negative"
            weights=[0.6,0.05,0.17,0.13]
            next=random.choices(movement_choices, weights=weights, k=1)[0]
            movement_math(next)
        elif current_x-initial_x==0 and current_y-initial_y<0:
            status="y_negative"
            weights=[0.17,0.13,0.05,0.6]
            next=random.choices(movement_choices, weights=weights, k=1)[0]
            movement_math(next)
        for x in range(x_max+1):
            for y in range(y_max+1):
                if grid[x][y]>max_visits:
                    max_visits=grid[x][y]
                    most_freq_coord=(x,y)
                if grid[x][y]>0:
                    no_of_visited=no_of_visited+1    
        total_iteration=total_iteration+1
        plt.xlim(0,x_max)
        plt.ylim(0,y_max)
        plt.xticks(ticks=range(0,x_max+1,1),labels=[])
        plt.yticks(ticks=range(0,y_max+1,1),labels=[])
        plt.scatter(current_x,current_y,color="#0B3C5D", marker='s',s=30)
        plt.scatter(initial_x,initial_y,color="#1D5F85",marker='s',s=30)
        plt.scatter(past_x1,past_y1,color="#4A90C2",marker='s',s=30)
        plt.scatter(past_x2,past_y2,color="#A7C7E7",marker='s',s=30)
        plt.scatter(past_x3,past_y3,color="#E3F2FD",marker='s',s=30)
        sys.stdout.write(
        f"\rTotal Iterations: {total_iteration} | "
        f"Visited: {no_of_visited} | "
        f"Yet to visit: {(x_max+1)*(y_max+1)-no_of_visited} | "
        f"Most visited: {most_freq_coord} ({max_visits})     "
        )
        sys.stdout.flush()
        plt.grid(True)
        plt.pause(updates_time)        
except KeyboardInterrupt:
    print("stopped by ctrl+c")
    plt.close('all')
finally:
    plt.ioff()