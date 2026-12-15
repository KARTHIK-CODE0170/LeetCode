arr = []
x = 10 ** 5 + 1
for i in range(0,x):
    arr.append(i)
i = 2
while i * i <= x :
    if arr[i] == i:
        j = i * i
        while j < x:
            arr[j] = i
            j += i
    i += 1

# print(arr)
class Solution:
    def smallestValue(self, n: int) -> int:
        i = n
        while arr[i] != i:
            sumi = 0
            j = i
            while j > 1:
                sumi += arr[j]
                j = j//arr[j]
            if sumi == i:
                break
            i = sumi
        return i
            