__project__: "matrix"
__description__: "design a matrix"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2023/02/21 01:42 a.m."
__software__: "Python"
__site__: "Hecho en México"

print("."*80,"\n\n"," "*24,"D E S I G N    M A T R I Z"," "*16,"\n")

# Get rows:
rows = input(">>> Number of rows : ")
while rows.isdigit() == False:
    print("Get digit only...")
    rows = input(">>> Number of rows : ")

# Get columns:
columns = input(">>> Number of columns : ")
while columns.isdigit() == False:
    print("Get digit only...")
    columns = input(">>> Number of columns : ")

# converter to integer:
rows = int(rows)
columns = int(columns)

# declared empty list:
matrix = []

# create elements with "0" each one:
[ matrix.append([0] * columns) for i in range(rows) ]
print(" "*30,*matrix)

# request value for each new element:
for r in range(rows):
    for c in range(columns):

        matrix[r][c] = input(">>> row : %d, column : %d, >>> " % (r,c))
        while matrix[r][c].isdigit() == False:
            print("Get digit only...")
            matrix[r][c] = input(">>> row : %d, column : %d, >>> " % (r,c))
            #matrix[r][c] = int(input(f'Element, row : {r} column : {c}, >>> '))
        print(" "*30,*matrix)

# Print Pretty :
[ print(matrix[p]) for p in range(rows) ]
