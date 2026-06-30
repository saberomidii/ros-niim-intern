import time
percentNum = 0

print("updating")
while percentNum <= 100:
	print(percentNum,"%")
	time.sleep(0.25)
	percentNum += 1
print("finished")

