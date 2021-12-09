# 6.4. 
# Five judges are used in the ski jumping. 
# Write a program that asks for rating points for one jump 
# and prints the sum of the style points 
# with the minimum and maximum style points deducted from the sum.

def new_point():
    points = [0,0,0,0,0]
    for x in range(len(points)):
        try:
            new_point = float(input("Enter ski jump rating points: "))
        except ValueError:
            print("Points can only be a number")
        points[x] = new_point
    return points

def total_score():
    points = new_point()
    total = float(sum(points))
    score = float(total - max(points)- min(points))
    return round(score,1)
    
print(total_score())