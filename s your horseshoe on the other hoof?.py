n = list(map(int, input().split()))
n.sort()
y = len(n)-1
for i in range(len(n) - 1):
	if n[i] != n[i+1]:
		y -= 1
print(y)
