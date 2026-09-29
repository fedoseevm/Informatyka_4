with open('dane/dron_przyklad.txt', 'r') as file:
    dronePositions = [[0, 0]]
    for line in file:
        a, b = list(map(int, line.split()))
        dronePositions.append([dronePositions[-1][0] + a, dronePositions[-1][1] + b])

n = len(dronePositions)
wynikB = "b) "
# for i in range(1, n - 1):
#     for preIndex in range(0, i):
#         for postIndex in range(i + 1, n):
#             avgX = (dronePositions[postIndex][0] + dronePositions[preIndex][0]) / 2
#             avgY = (dronePositions[postIndex][1] + dronePositions[preIndex][1]) / 2
#             if avgX == dronePositions[i][0] and avgY == dronePositions[i][1]:
#                 wynikB += f"({dronePositions[preIndex][0]}, {dronePositions[preIndex][1]}), ({int(avgX)}, {int(avgY)}), ({dronePositions[postIndex][0]}, {dronePositions[postIndex][1]})"
#                 break

for i in range(n - 1):
    for j in range(i + 2, n):
        avgX = (dronePositions[i][0] + dronePositions[j][0]) / 2
        avgY = (dronePositions[i][1] + dronePositions[j][1]) / 2
        if [avgX, avgY] in dronePositions:
            wynikB += f"({dronePositions[i][0]}, {dronePositions[i][1]}), ({int(avgX)}, {int(avgY)}), ({dronePositions[j][0]}, {dronePositions[j][1]})"
            break


dronePositions.pop(0)
dronePositions.pop(-1)
print(dronePositions)
counter = 0
for position in dronePositions:
    if position[0] < 5000 and position[1] < 5000:
        counter += 1
wynikA = "a) " + str(counter)

print(wynikA)
print(wynikB)