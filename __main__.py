# read a csv file
import pandas as pd
from math import sqrt, atan2, degrees
import numpy as np
import math
from _connections import connections

E = float(input("Enter Modulus of Elasticity (in GPa): "))*(10**9)  # Pa
A = float(input("Enter Cross-Sectional Area (in m^2): "))  # m^2

# Read the CSV file
df = pd.read_csv("truss.csv")

# Evaluate mathematical expressions like '5*(3**1/2)'
def evaluate_expression(val):
    try:
        return eval(str(val))  # safely evaluates the expression
    except:
        return val

# Apply to coordinate_x and coordinate_y columns
df["coordinate_x"] = df["coordinate_x"].apply(evaluate_expression)
df["coordinate_y"] = df["coordinate_y"].apply(evaluate_expression)

coords = {row.Node: (row.coordinate_x, row.coordinate_y) for _, row in df.iterrows()}
loads = {row.Node: (row.load_x, row.load_y) for _, row in df.iterrows()}
supports = {row.Node: row.constraint for _, row in df.iterrows()}

members = []

for i in connections:
    alpha = degrees(atan2(coords[i[1]][1] - coords[i[0]][1], coords[i[1]][0] - coords[i[0]][0]))
    length = sqrt((coords[i[1]][1] - coords[i[0]][1])**2 + (coords[i[1]][0] - coords[i[0]][0])**2)
    members.append({
        "start_node": i[0],
        "end_node": i[1],
        "length": length,
        "angle": alpha
    })  

# print(members)

element_stiffness_matrix = []

for member in members:
    L = member["length"]
    alpha = member["angle"]
    c = np.cos(np.radians(alpha))
    s = np.sin(np.radians(alpha))
    if math.fabs(c)<1e-6:
        c=0
    if math.fabs(s)<1e-6:
        s=0
    _ = np.array([[ c*c,  c*s, -c*c, -c*s],
                          [ c*s,  s*s, -c*s, -s*s],
                          [-c*c, -c*s,  c*c,  c*s],
                          [-c*s, -s*s,  c*s,  s*s]])
    k = ((E*A)/L) * _
    element_stiffness_matrix.append({
        "member": (member["start_node"], member["end_node"]),
        "stiffness_matrix": k
    })

# print(element_stiffness_matrix[0]['stiffness_matrix'])

# create an empty matrix of order 2*number of nodes
num_nodes = len(df)
global_stiffness_matrix = np.zeros((2*num_nodes, 2*num_nodes))

for element in element_stiffness_matrix:
    member = element["member"]
    k = element["stiffness_matrix"]
    dof_map = [
        2*(member[0]-1), 2*(member[0]-1)+1,
        2*(member[1]-1), 2*(member[1]-1)+1
    ]
    for i in range(4):
        for j in range(4):
            global_stiffness_matrix[dof_map[i], dof_map[j]] += k[i, j]

displacements = np.array([[0] for _ in range(2*num_nodes)], dtype=object)

for index, row in df.iterrows():
    if row.constraint == 'H':
        displacements[2*index+0, 0] = 0
        displacements[2*index+1, 0] = f"v{index+1}"
    elif row.constraint == 'V':
        displacements[2*index+0, 0] = f"u{index+1}"
        displacements[2*index+1, 0] = 0
    elif row.constraint == 'B':
        displacements[2*index+0, 0] = 0
        displacements[2*index+1, 0] = 0
    elif row.constraint == 'N':
        displacements[2*index+0, 0] = f"u{index+1}"
        displacements[2*index+1, 0] = f"v{index+1}"


forces = np.array([[0] for _ in range(2*num_nodes)], dtype=object)
                  
for index, row in df.iterrows():
    if row["load_x"] != 0:
        forces[2*index+0] = row["load_x"]
    if row["load_y"] != 0:
        forces[2*index+1] = row["load_y"]

# print("Global Stiffness Matrix:")
# print(global_stiffness_matrix)
# print(displacements)
# print(forces)

# for whatever row is 0 in displacements, we need to remove that row and corresponding column from global_stiffness_matrix and forces
indices_to_remove = [i for i in range(2*num_nodes) if displacements[i, 0] == 0]
reduced_stiffness_matrix = np.delete(global_stiffness_matrix, indices_to_remove, axis=0)
reduced_stiffness_matrix = np.delete(reduced_stiffness_matrix, indices_to_remove, axis=1)
reduced_forces = np.delete(forces, indices_to_remove, axis=0)
reduced_displacements = np.delete(displacements, indices_to_remove, axis=0)
# print("Reduced Stiffness Matrix:")
# print(reduced_stiffness_matrix)
# print("Reduced Forces:")
# print(reduced_forces)
# print("Reduced Displacements:")
# print(reduced_displacements)

# Now we can solve for the unknown displacements
out = (np.dot(np.linalg.inv(reduced_stiffness_matrix), reduced_forces))

for idx, i in enumerate(reduced_displacements):
    print(f"{i[0]}: {f'{out[idx][0]}'.replace('e', ' * 10^')} m")