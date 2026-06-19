import random
import time
import math
import sys
from decimal import Decimal, getcontext
getcontext().prec=100
pi=0
inside_num=0
total_iterations=0
updates_per_second=100000
update_time=1/updates_per_second
actual_value=Decimal("3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679")
max_dimension=1000000
min_dimension=0
radius=(max_dimension+min_dimension)/2
try:
    while abs(pi-actual_value)>Decimal(1e-12):
        current_x=random.randrange(min_dimension,max_dimension)
        current_y=random.randrange(min_dimension,max_dimension)
        dx=current_x-radius
        dy=current_y-radius
        if dx*dx+dy*dy<=radius*radius:
            inside_num+=1
        total_iterations+=1
        pi=Decimal(4)*Decimal(inside_num)/Decimal(total_iterations)
        diff=abs(pi-actual_value)
        print(f"\rTotal iterations:{total_iterations} | Inside circle:{inside_num} | current value of pi is :{pi:.10f} | dicrepency:{diff:.10f}",end="\r",flush=True)
        sys.stdout.flush()
        time.sleep(update_time)
    else:
        print("the actual value was reached.")
except KeyboardInterrupt:
    print("stopped by ctrl+C")