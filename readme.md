## What is this
This project performs a structural analysis of a truss system using the finite element method (FEM). It calculates the displacements and forces in the truss members based on given node coordinates, loads, and constraints.

## Point to be noted
- This code is made as a part of a class assignment and may not be optimized for performance or accuracy.
- I do not understand structural engineering deeply, so the implementation may have inaccuracies or simplifications.
- This code may not handle all cases and may lead to errors for complex truss systems. Please review and modify the code as necessary for your specific use case.
- I have provided 4 trusses and their connections in the `_connections.py` file. You can modify this file to analyze different truss configurations. 
![trusses](https://i.ibb.co/rGKCQJb4/IMG-0912.jpg)
- Truss 1 and Truss 4 are part of the assignment's test cases while 2&3 are additional examples I created.

## How to use
1. Ensure you have Python installed on your system.
2. Clone the repository or download the code files.
3. Install the required libraries if you haven't already:
    ```bash
    pip install pandas numpy
    ```
4. Rename any of the provided truss CSV files (e.g., `truss1.csv`, `truss2.csv`, etc.) to `truss.csv` or create your own.
If creating your own truss, prepare your input data in a CSV file named `truss.csv` with the following columns:
    - `Node`: Node number
    - `coordinate_x`: X coordinate of the node (can be an expression)
    - `coordinate_y`: Y coordinate of the node (can be an expression)
    - `load_x`: Load applied in the X direction at the node
    - `load_y`: Load applied in the Y direction at the node
    - `constraint`: Constraint type at the node ( B stands for both directions constrained, H for X direction constrained, V for Y direction constrained, and N for no constraint)
5. Define the connections between nodes in the `_connections.py` file as a set of tuples.
6. Run the script:
    ```bash
    python3 __main__.py
    ```
7. The output will display the calculated displacements for each degree of freedom in the truss system. u means x and v means y.