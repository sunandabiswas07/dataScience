# Your favourite team participated in the recent FIFA World Cup, and in
# the group stages, they won 
# A games, drew B games, and lost C games.
# How many points did your team score? 
# A win is awarded 3 points, a draw awarded 1 point, and a loss 0 points.

A = int(input("no. of games won:"))
B = int(input("no. of games drawn:"))
C = int(input("no. of games lost:"))
total_points =(A * 3)+(B * 1)+(C * 0) 
print(total_points)
