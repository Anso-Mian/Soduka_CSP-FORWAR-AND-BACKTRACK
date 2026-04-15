# This program finds a path from start to target on a grid
# It shows how different search algorithms work step by step

import matplotlib.pyplot as plt  # For showing the grid visually
import numpy as np  # For creating the grid (table of numbers)
import collections  # For queue (BFS) and deque
import heapq  # For priority queue (UCS algorithm)

class AIPathfinder:
    def __init__(self, grid_size=10):
        # grid_size: how big is our map (10 means 10x10 squares)
        self.grid_size = grid_size
        self.grid = np.zeros((grid_size, grid_size))  # Create empty 10x10 grid with zeros
        
        # These are the 6 directions we can move:
        # Up, Right, Down, Diagonal-Down-Right, Left, Diagonal-Up-Left
        self.moves = [(-1, 0), (0, 1), (1, 0), (1, 1), (0, -1), (-1, -1)]
        
        # Starting position (row, column)
        self.start = (7, 7)
        
        # Target position we want to reach
        self.target = (8, 1)
        
        # Create a wall (obstacle) in the grid
        # -1 means blocked, can't pass through
        self.grid[2:8, 5] = -1  # Wall from row 2 to 8 in column 5

    def is_valid(self, position):
        # Check if a position is inside the grid and not a wall
        row, col = position
        return 0 <= row < self.grid_size and 0 <= col < self.grid_size and self.grid[row, col] != -1

    def visualize(self, current_position, frontier_list, explored_list, algorithm_name, path=None):
        """Show the grid on screen with all the information"""
        plt.clf()  # Clear previous frame
        
        # Draw the grid with colors
        plt.imshow(self.grid, cmap='Pastel1', origin='upper')
        
        # Show numbers in each cell
        for row in range(self.grid_size):
            for col in range(self.grid_size):
                plt.text(col, row, str(int(self.grid[row, col])), va='center', ha='center', color='black', alpha=0.3)

        # Draw explored cells (already visited) in yellow
        if explored_list:
            ex_r, ex_c = zip(*explored_list)
            plt.scatter(ex_c, ex_r, color='yellow', marker='s', s=200, alpha=0.5)
            
        # Draw frontier cells (waiting to visit) in orange
        if frontier_list:
            f_coords = [n[1] if isinstance(n, tuple) and len(n) == 2 else n for n in frontier_list]
            f_nodes = [n for n in f_coords if isinstance(n, tuple)]
            if f_nodes:
                fr_r, fr_c = zip(*f_nodes)
                plt.scatter(fr_c, fr_r, color='orange', marker='o', s=100)

        # Draw the final path in green
        if path:
            p_r, p_c = zip(*path)
            plt.plot(p_c, p_r, color='green', linewidth=4)

        # Mark start position with green S
        plt.text(self.start[1], self.start[0], 'S', color='white', weight='bold', ha='center', va='center', bbox=dict(facecolor='green'))
        
        # Mark target position with blue T
        plt.text(self.target[1], self.target[0], 'T', color='white', weight='bold', ha='center', va='center', bbox=dict(facecolor='blue'))
        
        # Show title with algorithm name
        plt.title(f"AI PATH VISUALIZER - {algorithm_name} - 24F-0785, 24F-0779")
        
        # Small pause to create animation effect
        plt.pause(0.01)

    def get_path(self, parent_map, target_node):
        # Build the path by following parent pointers backwards
        path = []
        current = target_node
        while current is not None:
            path.append(current)
            current = parent_map.get(current)
        return path[::-1]  # Reverse to get path from start to target

    # --- SEARCH ALGORITHMS ---

    def bfs(self): 
        # BFS = Breadth-First Search
        # Explores all neighbors at current distance before going deeper
        # Uses a queue (first-in, first-out)
        
        queue = collections.deque([self.start])  # Queue stores positions to visit
        parent_map = {self.start: None}  # Remember how we got to each position
        explored = []  # Keep track of visited positions
        
        plt.figure(figsize=(7,7))  # Create new window for visualization
        
        while queue:
            current = queue.popleft()  # Get next position from front of queue
            
            # Check if we reached the target
            if current == self.target:
                self.visualize(current, queue, explored, "BFS", self.get_path(parent_map, self.target))
                plt.show(); return
            
            # If not visited yet, mark as explored
            if current not in explored:
                explored.append(current)
                
                # Check all possible moves
                for dr, dc in self.moves:
                    neighbor = (current[0]+dr, current[1]+dc)
                    if self.is_valid(neighbor) and neighbor not in parent_map:
                        parent_map[neighbor] = current  # Remember how we got here
                        queue.append(neighbor)  # Add to queue to visit later
                
                self.visualize(current, queue, explored, "BFS")

    def dfs(self, depth_limit=None): 
        # DFS = Depth-First Search
        # Goes as deep as possible along one path before trying others
        # Uses a stack (last-in, first-out)
        
        stack = [(self.start, 0)]  # Stack stores (position, depth) pairs
        parent_map = {self.start: None}
        explored = []
        
        plt.figure(figsize=(7,7))
        
        while stack:
            current, depth = stack.pop()  # Get position from top of stack
            
            # Check if we reached target
            if current == self.target:
                self.visualize(current, stack, explored, "DFS/DLS", self.get_path(parent_map, self.target))
                plt.show(); 
                return True
            
            # If not visited, explore it
            if current not in explored:
                if depth_limit is None or depth < depth_limit:
                    explored.append(current)
                    
                    # Try moves in reverse order (so original order is used)
                    for dr, dc in reversed(self.moves):
                        neighbor = (current[0]+dr, current[1]+dc)
                        if self.is_valid(neighbor) and neighbor not in parent_map:
                            parent_map[neighbor] = current
                            stack.append((neighbor, depth + 1))
                    
                    self.visualize(current, stack, explored, "DFS/DLS")
        
        plt.close(); return False

    def ucs(self): 
        # UCS = Uniform Cost Search
        #  shortest path by cosFindst (all moves cost 1)
        # Uses priority queue (always processes lowest cost first)
        
        pq = [(0, self.start)]  # Priority queue: (cost, position)
        parent_map = {self.start: None}
        cost_map = {self.start: 0}  # Track cost to reach each position
        explored = []
        
        plt.figure(figsize=(7,7))
        
        while pq:
            cost, current = heapq.heappop(pq)  # Get position with lowest cost
            
            if current == self.target:
                self.visualize(current, [n[1] for n in pq], explored, "UCS", self.get_path(parent_map, self.target))
                plt.show(); return
            
            if current not in explored:
                explored.append(current)
                
                # Check all neighbors
                for dr, dc in self.moves:
                    neighbor = (current[0]+dr, current[1]+dc)
                    new_cost = cost + 1  # Each move costs 1
                    
                    # Update if we found a cheaper path
                    if self.is_valid(neighbor) and (neighbor not in cost_map or new_cost < cost_map[neighbor]):
                        cost_map[neighbor] = new_cost
                        parent_map[neighbor] = current
                        heapq.heappush(pq, (new_cost, neighbor))
                
                self.visualize(current, [n[1] for n in pq], explored, "UCS")

    def iddfs(self): 
        # IDDFS = Iterative Deepening Depth-First Search
        # Runs DFS with increasing depth limits
        # Combines benefits of BFS and DFS
        
        # Try depth 0, then 1, then 2, etc.
        for depth in range(self.grid_size * self.grid_size):
            print(f"Searching at depth limit: {depth}")
            if self.dfs(depth_limit=depth): return

    def bidirectional(self): 
        # Bidirectional Search
        # Searches from both start and target simultaneously
        # Stops when both searches meet in the middle
        
        # Forward queue (from start)
        forward_queue = collections.deque([self.start])
        
        # Backward queue (from target)
        backward_queue = collections.deque([self.target])
        
        # Parent maps for both directions
        forward_parent = {self.start: None}
        backward_parent = {self.target: None}
        
        # Explored sets
        forward_explored = []
        backward_explored = []
        
        plt.figure(figsize=(7,7))
        
        # Keep searching until one queue is empty
        while forward_queue and backward_queue:
            
            # Step 1: Expand forward search
            current_forward = forward_queue.popleft()
            forward_explored.append(current_forward)
            
            for dr, dc in self.moves:
                neighbor = (current_forward[0]+dr, current_forward[1]+dc)
                if self.is_valid(neighbor) and neighbor not in forward_parent:
                    forward_parent[neighbor] = current_forward
                    forward_queue.append(neighbor)
                    
                    # Check if forward met backward
                    if neighbor in backward_parent:
                        path = self.get_path(forward_parent, neighbor) + self.get_path(backward_parent, neighbor)[::-1][1:]
                        self.visualize(neighbor, list(forward_queue)+list(backward_queue), forward_explored+backward_explored, "Bidirectional", path)
                        plt.show(); return
            
            # Step 2: Expand backward search
            current_backward = backward_queue.popleft()
            backward_explored.append(current_backward)
            
            for dr, dc in self.moves:
                neighbor = (current_backward[0]+dr, current_backward[1]+dc)
                if self.is_valid(neighbor) and neighbor not in backward_parent:
                    backward_parent[neighbor] = current_backward
                    backward_queue.append(neighbor)
                    
                    # Check if backward met forward
                    if neighbor in forward_parent:
                        path = self.get_path(forward_parent, neighbor) + self.get_path(backward_parent, neighbor)[::-1][1:]
                        self.visualize(neighbor, list(forward_queue)+list(backward_queue), forward_explored+backward_explored, "Bidirectional", path)
                        plt.show(); return
            
            # Update visualization
            self.visualize(current_forward, list(forward_queue)+list(backward_queue), forward_explored+backward_explored, "Bidirectional")

def menu():
    # Create pathfinder object
    pf = AIPathfinder()
    
    # Keep showing menu until user exits
    while True:
        print("\nAI Pathfinder Menu\n")
        print("1. BFS  2. DFS  3. UCS  4. DLS  5. IDDFS  6. Bidirectional  7. Exit")
        choice = input("Select Algorithm: ")
        
        if choice == '1': 
            pf.bfs()
        elif choice == '2': 
            pf.dfs()
        elif choice == '3': 
            pf.ucs()
        elif choice == '4': 
            depth = int(input("Enter depth limit for DLS: "))
            pf.dfs(depth_limit=depth)  # DLS = Depth-Limited Search with limit 5
        elif choice == '5': 
            pf.iddfs()
        elif choice == '6': 
            pf.bidirectional()
        elif choice == '7': 
            break

# This runs when we execute the file
if __name__ == "__main__":
    menu()