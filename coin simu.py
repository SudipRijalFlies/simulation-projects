import random 
import time
import matplotlib.pyplot as plt
plt.ion()

choices=["heads","tails"]
updates_per_sec=20
update_time=1/updates_per_sec

x_coordinates=[0]
y_coordinates=[0]
heads_count=0
tails_count=0
max_count=0

try:
    while True:
        plt.clf()
        status=random.choice(choices)
        if status=="heads":
            heads_count+=1
        else:
            tails_count+=1
        x_coordinates.append(heads_count)
        y_coordinates.append(tails_count)
        plt.plot(x_coordinates,y_coordinates)
        plt.xlabel("heads")
        plt.ylabel("tails")
        plt.title("ctrl+C in terminal to stop...")
        plt.grid(True)
        max_count=max(heads_count,tails_count)+1
        plt.plot([0,max_count],[0,max_count],'r--')
        plt.pause(update_time)
except KeyboardInterrupt:
    print("stopped by ctrl+c")
    plt.close('all')
finally:
    plt.ioff()