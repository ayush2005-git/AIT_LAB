
jug_4 = 0
jug_3 = 0
print("Starting the jug problem. Goal is 2 liters in the 4L jug.")
print(f"Initial State: ({jug_4}, {jug_3})")

# Step 1: Fill the 4-liter jug 
print("\nAction: Fill the 4L jug.")
jug_4 = 4
print(f"Current State: ({jug_4}, {jug_3})")

# Step 2: Pour from 4L jug into 3L jug
print("\nAction: Pour from 4L jug to 3L jug.")
jug_4 = 1  
jug_3 = 3
print(f"Current State: ({jug_4}, {jug_3})")

# Step 3: Empty the 3-liter jug 
print("\nAction: Empty the 3L jug.")
jug_3 = 0
print(f"Current State: ({jug_4}, {jug_3})")

#Step 4: Pour the 1 liter from the 4L jug into the 3L jug
print("\nAction: Pour the content of 4L jug into 3L jug.")
jug_3 = jug_4 
jug_4 = 0
print(f"Current State: ({jug_4}, {jug_3})")

#Step 5: Fill the 4-liter jug again
print("\nAction: Fill the 4L jug.")
jug_4 = 4
print(f"Current State: ({jug_4}, {jug_3})")

#Step 6: Top up the 3L jug from the 4L jug
print("\nAction: Pour from 4L jug to 3L jug until 3L jug is full.")
# The 3L jug has 1 liter, so it needs 2 more.
jug_4 -= 2  
jug_3 += 2 
print(f"Current State: ({jug_4}, {jug_3})")

# Final Check
print("\n Checking the result")
if jug_4 == 2:
    print("SUCCESS! The 4-liter jug now has exactly 2 liters.")
else:
    print("Goal not reached.")
