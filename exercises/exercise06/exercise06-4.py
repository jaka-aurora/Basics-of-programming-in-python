# 6.4. 
# Five judges are used in the ski jumping. 
# Write a program that asks for rating points for one jump 
# and prints the sum of the style points 
# with the minimum and maximum style points deducted from the sum.

a = float(input("Enter ski jump rating points: "))
b = float(input("Enter ski jump rating points: "))
c = float(input("Enter ski jump rating points: "))
d = float(input("Enter ski jump rating points: "))
e = float(input("Enter ski jump rating points: "))

def judge(a=a,b=b,c=c,d=d,e=e):
    points = [a,b,c,d,e]
    sum = float(a + b + c + d + e)
    total = float(sum - max(points) - min(points))
    return round(total,1)

print(judge())