import sys
# Import our project modules
import ospf_visualizer
import network_topologies    # For the pre-defined networks
import dijkstra_visual       # The algorithm (unchanged)
import network_creator     # <-- NEW IMPORT

def main():
    print("--- OSPF (Dijkstra) Visualizer ---")
    print("This tool shows a step-by-step visualization of OSPF's pathfinding.")

    # A dictionary for our pre-defined networks
    networks = {
        '1': ("4-Router Network", network_topologies.get_4_router_network),
        '2': ("7-Node Network", network_topologies.get_7_node_network),
    }

    while True:
        print("\n--- Choose an Option ---")
        print("[1] Show 4-Router Network (Pre-defined)")
        print("[2] Show 7-Node Network (Pre-defined)")
        print("[3] Create Your Own Network") # <-- NEW OPTION
        print("[4] Exit") # <-- UPDATED

        choice = input("Enter your choice (1-4): ")

        graph = None # Variable to hold whatever graph we make
        title = ""
        start_node = None
        end_node = None

        if choice in networks:
            # This is the logic for '1' and '2'.
            network_name, network_func = networks[choice]
            graph, start_node, end_node = network_func()
            title = network_name
        
        elif choice == '3':
            # --- THIS IS THE NEW LOGIC ---
            try:
                # Call our new function
                graph, start_node, end_node = network_creator.create_custom_network()
                title = "Your Custom Network"
                
                if graph.number_of_edges() == 0:
                    print("Error: Your network has no links. Nothing to visualize.")
                    graph = None # Reset graph so it doesn't try to animate
                    
            except Exception as e:
                print(f"An error occurred during network creation: {e}")
                graph = None # Reset on error
            # --- END OF NEW LOGIC ---

        elif choice == '4':
            print("Exiting. Goodbye!")
            sys.exit()
        
        else:
            print("Invalid choice. Please enter 1-4.")

        # --- Run the Visualizer ---
        # This code now runs *after* either block '1', '2', or '3'
        # has created a graph.
        
        if graph: # Only run if a graph was successfully created
            # Create the algorithm "generator"
            algo_gen = dijkstra_visual.run_dijkstra(graph, start_node, end_node)

            # Pass the generator and graph to the animation engine
            print("\nStarting visualization... Close the plot window when finished.")
            # We will use a slower speed of 2.5 seconds (2500 ms)
            ospf_visualizer.animate_graph(algo_gen, graph, title, interval=2500)

if __name__ == "__main__":
    main()