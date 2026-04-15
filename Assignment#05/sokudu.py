import sys
import os
from copy import deepcopy

def print_board(assignment):
    """Helper function to print the Sudoku grid"""
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("-" * 21)
        row_str = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row_str += "| "
            val = assignment.get((r, c), ".")
            row_str += f"{val} "
        print(row_str)
    print("\n")

class SudokuCSP:
    def __init__(self, board):
        # board is a 9x9 2D list
        self.variables = [(r, c) for r in range(9) for c in range(9)]
        self.domains = {}
        self.neighbors = {}
        self.backtrack_calls = 0
        self.backtrack_failures = 0
        
        # Initialize domains
        for r, c in self.variables:
            if board[r][c] != 0:
                self.domains[(r, c)] = [board[r][c]]
            else:
                self.domains[(r, c)] = list(range(1, 10))
                
        # Initialize neighbors (row, col, 3x3 subgrid)
        for r, c in self.variables:
            self.neighbors[(r, c)] = set()
            for i in range(9):
                if i != c: self.neighbors[(r, c)].add((r, i))
                if i != r: self.neighbors[(r, c)].add((i, c))
            
            # 3x3 block
            br, bc = 3 * (r // 3), 3 * (c // 3)
            for i in range(br, br + 3):
                for j in range(bc, bc + 3):
                    if (i, j) != (r, c):
                        self.neighbors[(r, c)].add((i, j))

    def is_consistent(self, var, val, assignment):
        for neighbor in self.neighbors[var]:
            if neighbor in assignment and assignment[neighbor] == val:
                return False
        return True

    def ac3(self):
        """AC-3 constraint propagation"""
        queue = [(xi, xj) for xi in self.variables for xj in self.neighbors[xi]]
        
        while queue:
            xi, xj = queue.pop(0)
            if self.revise(xi, xj):
                if len(self.domains[xi]) == 0:
                    return False # Domain wiped out
                for xk in self.neighbors[xi]:
                    if xk != xj:
                        queue.append((xk, xi))
        return True

    def revise(self, xi, xj):
        revised = False
        for x in self.domains[xi][:]:
            # If no value y in domain of xj satisfies constraint (x != y)
            if all(x == y for y in self.domains[xj]):
                self.domains[xi].remove(x)
                revised = True
        return revised

    def forward_check(self, var, val, assignment, domains):
        """Reduces domains of unassigned neighbors"""
        for neighbor in self.neighbors[var]:
            if neighbor not in assignment:
                if val in domains[neighbor]:
                    domains[neighbor].remove(val)
                    if len(domains[neighbor]) == 0:
                        return False # Early failure detected
        return True

    def select_unassigned_variable(self, assignment):
        # Minimum Remaining Values (MRV) heuristic
        unassigned = [v for v in self.variables if v not in assignment]
        return min(unassigned, key=lambda var: len(self.domains[var]))

    def backtrack(self, assignment):
        self.backtrack_calls += 1
        
        if len(assignment) == len(self.variables):
            return assignment # Solved
            
        var = self.select_unassigned_variable(assignment)
        
        for val in self.domains[var]:
            if self.is_consistent(var, val, assignment):
                assignment[var] = val
                
                # Create a deep copy of domains for forward checking state restoration
                local_domains = deepcopy(self.domains)
                self.domains[var] = [val]
                
                # Apply forward checking
                if self.forward_check(var, val, assignment, self.domains):
                    result = self.backtrack(assignment)
                    if result:
                        return result
                        
                # Backtrack: Remove assignment and restore domains
                del assignment[var]
                self.domains = local_domains
                
        self.backtrack_failures += 1
        return None

def solve_sudoku(filename):
    # Read board from file
    board = []
    with open(filename, 'r') as f:
        for line in f:
            if line.strip():
                board.append([int(char) for char in line.strip()])
                
    csp = SudokuCSP(board)
    
    # Initial AC3 to reduce domains before search
    csp.ac3()
    
    # Establish initial assignments based on starting grid
    assignment = {}
    for var in csp.variables:
        if len(csp.domains[var]) == 1:
            assignment[var] = csp.domains[var][0]
            
    solution = csp.backtrack(assignment)
    
    print(f"Results for {filename}:")
    print(f"Backtrack Calls: {csp.backtrack_calls}")
    print(f"Backtrack Failures: {csp.backtrack_failures}")
    if solution:
        print(f"Solution for {filename}:")
        print_board(solution)
    else:
        print(f"No solution found for {filename}\n")
    return solution



if __name__ == "__main__":
    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    files_to_test = ["easy.txt", "medium.txt", "hard.txt", "veryhard.txt"]
    
    for file in files_to_test:
        file_path = os.path.join(script_dir, file)
        try:
            solve_sudoku(file_path)
        except FileNotFoundError:
            print(f"Could not find {file} at {file_path}. Make sure it is in the same folder as this script!\n")