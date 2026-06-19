import random
import time
import matplotlib.pyplot as plt
updates_per_sec=20
update_time=1/updates_per_sec
colors = {
    1: "red",
    2: "blue",
    3: "green",
    4: "orange",
    5: "purple",
    6: "black"
}

possibilities=list(range(1,7))
x_coordinate=[0]
combination={}
phases=0
count={}

print("choices are",possibilities)
for j in range(1,7):
    count[j]=0
    combination[j]=[0]
try:
    while True:
        current_sample=int(random.choice(possibilities))
        print(current_sample)
        count[current_sample]+=1
        for l in range(1,7):
            combination[l].append(count[l])
        phases+=1
        x_coordinate.append(phases)
        for k in range(1,7):
            plt.plot(x_coordinate,combination[k],color=colors[k])
        plt.grid(True)
        plt.pause(update_time)
except KeyboardInterrupt:
    print("stopped by ctrl+c")
    plt.close('all')
finally:
    plt.ioff()