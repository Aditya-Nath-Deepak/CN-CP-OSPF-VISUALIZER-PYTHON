import networkx as nx

def create_custom_network():
    """
    Prompts the user to create a custom network graph step-by-step.
    Nodes are automatically numbered starting from 1.
    """
    # --- 1. Get Number of Nodes ---
    while True:
        try:
            num_nodes = int(input("Enter the total number of nodes (e.g., 5): "))
            if num_nodes < 2:
                print("You need at least 2 nodes to make a network.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    
    # Create the graph and add nodes (from 1 to num_nodes)
    G = nx.Graph()
    nodes = list(range(1, num_nodes + 1))
    G.add_nodes_from(nodes)
    print(f"Success! Created {num_nodes} nodes: {nodes}")

    # --- 2. Get Links (Edges) and their Costs ---
    while True:
        try:
            num_links = int(input(f"How many links (cables) do you want to add?: "))
            if num_links < 1:
                print("You need at least 1 link to find a path.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    
    print("\n--- Add Your Links ---")
    print("Use the format: [Node 1] [Node 2] [Cost]")
    print(f"Example: 1 2 10  (Nodes must be between 1 and {num_nodes})")

    for i in range(num_links):
        while True:
            link_str = input(f"Add Link {i + 1}: ") # e.g., "1 2 10"
            parts = link_str.split()
            
            if len(parts) != 3:
                print("Invalid format. Please enter 3 numbers separated by spaces.")
                continue
            
            try:
                # Get the 3 parts
                u = int(parts[0]) # from_node
                v = int(parts[1]) # to_node
                cost = int(parts[2])

                # Check if inputs are valid
                if u not in nodes or v not in nodes:
                    print(f"Error: Nodes must be between 1 and {num_nodes}.")
                    continue
                if cost < 0:
                    print("Error: Cost cannot be negative for Dijkstra's algorithm.")
                    continue
                
                # If all checks pass, add the link and break the loop
                G.add_edge(u, v, cost=cost)
                print(f"  > Added link: {u} <-> {v} (Cost: {cost})")
                break 
            
            except ValueError:
                print("Invalid input. All 3 parts must be whole numbers.")

    # --- 3. Get Start and End Nodes ---
    print("\n--- Set Path ---")
    while True:
        try:
            start_node = int(input(f"Enter the START node (1-{num_nodes}): "))
            end_node = int(input(f"Enter the END node (1-{num_nodes}): "))
            
            if start_node not in nodes or end_node not in nodes:
                print(f"Error: Nodes must be between 1 and {num_nodes}.")
                continue
            if start_node == end_node:
                print("Error: Start and end node cannot be the same.")
                continue
            
            break # Success
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    print(f"Great! We will find the shortest path from {start_node} to {end_node}.")
    return G, start_node, end_node