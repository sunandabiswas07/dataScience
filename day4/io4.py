# # Input: 10 20
# x, y = map(int, input("Enter two numbers: ").split())

A, B, C = map(int, input("no. of games won,drawn,lost: ").split())
total_points = (A * 3)+(B * 1)+(C * 0)
print(total_points)