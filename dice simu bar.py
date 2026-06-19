import random
import matplotlib.pyplot as plt
import numpy as np
updates_per_second=100
update_time=1/updates_per_second
count={}
colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']
possibilities=list(range(1,7))
for i in possibilities:
    count[i]=0
print("the choices are",possibilities)
plt.ion()
fig, ax = plt.subplots()
try:
    while True:
        current_roll=random.randrange(1,7)
        count[current_roll]+=1
        ax.clear()
        count_list=list(count.values())
        count_element=list(count.keys())
        ax.bar(count_element,count_list,color=colors)
        plt.pause(update_time)
except KeyboardInterrupt:
    print("stopped by ctrl+c")
    plt.close('all')
finally:
    plt.ioff()