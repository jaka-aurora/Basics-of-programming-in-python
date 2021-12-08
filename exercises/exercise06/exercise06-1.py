# 6.1.
# Make a function time that converts seconds (sent as parameter) into text form of hours:minutes:seconds. 
# For example, for the number 10000, the following text is returned: "02:46:40"
# Test the functionality of your program with at least five different values.

import time

#sec = int(input("How many seconds: "))

def sec_hms(sec):
    hms = time.strftime('%H:%M:%S', time.gmtime(sec))
    return str(sec) + "s" + " " + "equals" + " " + hms

print(sec_hms(60))
print(sec_hms(600))
print(sec_hms(6000))
print(sec_hms(100))
print(sec_hms(300))