arr = [1, 2, 3, 4, 5]
target = 5

pairs = []

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):

        if arr[i] + arr[j] == target:

            pair = [arr[i], arr[j]]

            if pair not in pairs:
                pairs.append(pair)

print(pairs)