import networkx as nx

def get_4_router_network():
    """Returns the 4-router graph from your C++ project."""
    G = nx.Graph()
    
    # Add nodes (using numbers 0-3 for this example)
    G.add_nodes_from([0, 1, 2, 3])
    
    # Add edges with 'cost' as the weight
    G.add_edge(0, 1, cost=10)
    G.add_edge(0, 2, cost=20)
    G.add_edge(1, 3, cost=15)
    G.add_edge(1, 2, cost=2)
    G.add_edge(2, 3, cost=25)
    
    # We'll start at node 0 and find the path to node 3
    return G, 0, 3

def get_7_node_network():
    """Returns the 7-node graph from your .docx image."""
    G = nx.Graph()
    # Using letters for nodes as in the image
    G.add_nodes_from(['A', 'B', 'C', 'D', 'E', 'F', 'G'])
    
    G.add_edge('A', 'B', cost=2)
    G.add_edge('A', 'D', cost=3)
    G.add_edge('B', 'C', cost=5)
    G.add_edge('B', 'E', cost=4)
    G.add_edge('C', 'G', cost=3)
    G.add_edge('D', 'E', cost=5)
    G.add_edge('E', 'F', cost=2)
    G.add_edge('F', 'C', cost=4)
    G.add_edge('F', 'G', cost=1)
    
    # We'll start at node 'A' and find the path to node 'G'
    return G, 'A', 'G'