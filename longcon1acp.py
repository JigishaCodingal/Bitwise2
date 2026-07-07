num = int(input("Enter a number: "))

count = 0
max_count = 0

while num > 0:
    if num & 1:          # check last bit
        count += 1
        if count > max_count:
            max_count = count
    else:
        count = 0        # reset if bit is 0
    
    num = num >> 1       # right shift

print("Longest consecutive 1's:", max_count)