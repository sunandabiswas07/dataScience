# Chef has gone to see a movie. Chef has X (X≥100) rupees with him.

# The movie ticket itself costs 100, and Chef must buy one movie ticket to be able to see the movie.

# With the money leftover, Chef will buy as many popcorn buckets as possible. 
# A single popcorn bucket costs 50 rupees. 
# How many popcorn buckets will Chef be able to buy?

x= int(input("the amt of money chef has: "))
leftover= x - 100 
popcorn = leftover // 50
print(popcorn)