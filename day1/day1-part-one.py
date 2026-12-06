with open("day1/input.txt", "r", encoding="utf-8") as input:
    listId = [int(id.strip()) for id in input if id.strip()]

listId.sort()

idAppears = []
counter = 0
for i in range(len(listId)):
    if listId[i] == listId[i-1] or i == 0:
        counter += 1

        if i == len(listId) - 1:
            info = {
                "appears": counter,
                "id": listId[i]
            }
            idAppears.append(info)

    else:
        info = {
            "appears": counter,
            "id": listId[i - 1]
        }
        idAppears.append(info)

        counter = 1


idAppears.sort(key=lambda item: item["appears"], reverse=True)


print(f"The three most common IDs are: {idAppears[0]['id']}, {idAppears[1]['id']} and {idAppears[2]['id']}")

multiplying = idAppears[0]['id'] * idAppears[1]['id'] * idAppears[2]['id']

print(f"Multiplying together the three IDs we get: {multiplying}")