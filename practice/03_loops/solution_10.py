wait_time = 5
retries = 0
while(retries<5):
    wait_time *= 2
    retries += 1

print(wait_time)
print(retries)