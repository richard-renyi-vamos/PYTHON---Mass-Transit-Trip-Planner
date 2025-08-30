import heapq

def trip_planner(graph, start, end):
    """
    Finds the shortest path between two stations in a transit network
    using Dijkstra's algorithm.

    Args:
        graph (dict): A dictionary representing the transit network.
                      Keys are station names.
                      Values are another dictionary where keys are neighboring
                      stations and values are the travel time (weight).
        start (str): The starting station.
        end (str): The destination station.

    Returns:
        tuple: A tuple containing the total travel time (integer) and
               the path (list of strings). Returns (None, None) if no
               path is found.
    """
    # Check if start and end stations are in the graph
    if start not in graph or end not in graph:
        print("Error: One or both stations are not in the transit network.")
        return None, None

    # Priority queue to store (total_time, current_station, path)
    # We use a min-heap to always explore the path with the smallest time first.
    priority_queue = [(0, start, [])]

    # Dictionary to keep track of the shortest time found so far to reach each station
    visited_times = {}

    while priority_queue:
        # Get the path with the smallest total time so far
        (time, current_station, path) = heapq.heappop(priority_queue)

        # If we have already found a shorter path to this station, skip it
        if current_station in visited_times and visited_times[current_station] < time:
            continue

        # Update the path
        path = path + [current_station]

        # If we have reached the destination, we are done!
        if current_station == end:
            return time, path

        # If this is the first time visiting this station, record the time
        if current_station not in visited_times:
             visited_times[current_station] = time

        # Explore neighbors
        for neighbor, travel_time in graph.get(current_station, {}).items():
            # Add the neighbor to the queue with its updated total time and path
            heapq.heappush(priority_queue, (time + travel_time, neighbor, path))

    # If the loop finishes and we haven't reached the end, no path exists
    return None, None

# --- Main part of the script ---
if __name__ == "__main__":
    # Define the transit network (a simple subway system for this example)
    # The numbers represent the travel time in minutes between stations.
    subway_network = {
        'Station A': {'Station B': 10, 'Station C': 15},
        'Station B': {'Station A': 10, 'Station D': 12, 'Station E': 8},
        'Station C': {'Station A': 15, 'Station F': 10},
        'Station D': {'Station B': 12, 'Station E': 5, 'Station G': 18},
        'Station E': {'Station B': 8, 'Station D': 5},
        'Station F': {'Station C': 10, 'Station G': 20},
        'Station G': {'Station D': 18, 'Station F': 20, 'Station H': 7},
        'Station H': {'Station G': 7}
    }

    # --- User Interface (Command-Line) ---
    print("🚉 Welcome to the Mass Transit Trip Planner!")
    print("Available stations:", ", ".join(subway_network.keys()))

    try:
        start_station = input("Enter your starting station: ")
        end_station = input("Enter your destination station: ")

        # --- Plan the trip ---
        total_time, best_path = trip_planner(subway_network, start_station, end_station)

        # --- Display the result ---
        if best_path:
            print("\n--- Your Trip Plan ---")
            print(f"🚀 From: {start_station}")
            print(f"🏁 To:   {end_station}")
            print(f"⏱️  Total Estimated Time: {total_time} minutes")
            print("➡️  Route: " + " -> ".join(best_path))
            print("----------------------")
        else:
            print(f"\nSorry, no path could be found from {start_station} to {end_station}.")

    except (KeyError, ValueError):
         print("\nInvalid input. Please make sure you enter the station names exactly as listed.")

