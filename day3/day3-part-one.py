with open("day3/input.txt", "r", encoding="utf-8") as input:
    rows = [forest.strip() for forest in input if forest.strip()]

matrix = []
for row in rows:
    columns = [caractere for caractere in row if caractere in '.#']
    matrix.append(columns)


counter=0
for i in range(len(matrix)-1):
    for j in range(len(matrix[i])-1):
        if matrix[i][j] == '#':
            for n in range(1, len(matrix[i][j:])):
                if i+n < len(matrix):
                    if matrix[i][j+n] == '#':
                        if matrix[i+n][j] == '#' and matrix[i+n][j+n] == '#':
                            counter += 1
                            #print(f"Square found at: ({i},{j}), ({i+n},{j}), ({i},{j+n}), ({i+n},{j+n})")
                            #opcional line if you want to see the coordinates of the squares found, not recommended for large inputs as it will print a lot of lines

print(f"The number of squares formed by trees in the forest is: {counter}")