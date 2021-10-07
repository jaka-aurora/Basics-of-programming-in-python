def show_info():
    return "I'm Utils.Info"

def subtract(a,b):
    c = a-b
    return c

def average(a,b,c):
    add = a+b+c
    ls = [a,b,c]
    avg = add/len(ls)
    return avg

def calc_consumption(f,c,d):
    fl = f/100
    used = round(d*fl,2)
    spent = round(used*c,2)
    print("Fuel consumed:",used,"liters")
    print("Cost:",spent,"€")
    return ""
