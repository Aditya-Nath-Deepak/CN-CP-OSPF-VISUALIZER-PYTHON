import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# UPDATED: Added 'interval=1500' as a default parameter
def animate_graph(algo_gen, graph, title, interval=1500):
    """
    Animates the step-by-step execution of a graph algorithm.
    """
    # Set up the plot
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Get a fixed position for the nodes
    pos = nx.spring_layout(graph, seed=42) # 'seed' makes layout reproducible
    
    # Store the generator steps in a list
    steps = list(algo_gen)

    def update(frame):
        ax.clear()
        step = steps[frame]
        
        # Get data from the yielded step
        message = step.get('message', '')
        visited = step.get('visited', set())
        current_node = step.get('current_node', None)
        highlight_edge = step.get('highlight_edge', None)
        final_path = step.get('path', None)

        # Set colors
        node_colors = []
        for node in graph.nodes:
            if node == current_node:
                node_colors.append('#ff4d4d') # Red
            elif node in visited:
                node_colors.append('#ffc04d') # Orange
            else:
                node_colors.append('#4da6ff') # Light Blue

        edge_colors = ['#cccccc'] * len(graph.edges) # Light gray
        edge_widths = [1] * len(graph.edges)
        
        if final_path:
            # Highlight the final shortest path
            path_edges = list(zip(final_path[:-1], final_path[1:]))
            for i, edge in enumerate(graph.edges):
                if edge in path_edges or (edge[1], edge[0]) in path_edges:
                    edge_colors[i] = '#00cc66' # Green
                    edge_widths[i] = 3
        elif highlight_edge:
            # Highlight the edge being checked
            for i, edge in enumerate(graph.edges):
                if edge == highlight_edge or (edge[1], edge[0]) == highlight_edge:
                    edge_colors[i] = '#ff4d4d' # Red
                    edge_widths[i] = 2

        # Draw the graph
        nx.draw(graph, pos, ax=ax, with_labels=True, node_color=node_colors, 
                node_size=800, font_weight='bold', font_color='black',
                edge_color=edge_colors, width=edge_widths)
        
        # Draw edge costs (weights)
        edge_labels = nx.get_edge_attributes(graph, 'cost')
        nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels)
        
        # Set the title to the message
        ax.set_title(f"{title}\nStep {frame+1}/{len(steps)}: {message}",   fontsize=14, loc='left')

    # Create and display the animation
    # UPDATED: 'interval' variable is now used
    ani = FuncAnimation(fig, update, frames=len(steps), repeat=False, interval=interval)
    plt.show()