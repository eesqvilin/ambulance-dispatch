import time
import csv
import pandas as pd
import priority_scheduling
import graph
import dijkstra

#Variables to upload csv files data into dataframes
calls_df = pd.read_csv('data/calls.csv')
ambulance_df = pd.read_csv('data/ambulance.csv')
call_priority_df = pd.read_csv('data/call_priority.csv')
location_network_df = pd.read_csv('data/location_network.csv')

#Declare variable to store the priority queue
priority_queue = priority_scheduling.get_priority_queue(calls_df, call_priority_df)

#Declare variable to store the graph
world_graph = graph.create_graph(location_network_df)

print('--- Starting Prototype 1 (Dijkstra) Simulation ----')

total_algorithm_time = 0

log_file_path = 'ambulance_call_log.csv'
with open(log_file_path, 'w') as f:
    pass

#Iterate through the priority queue
for index, call in priority_queue.iterrows():
    call_id = call['Call ID']
    call_type = call['Call Type']
    call_location = call['Location']

    best_ambulance = None
    min_time = float('inf')
    best_route = []

    #Verify ambulances
    for index, ambulance in ambulance_df.iterrows():
        ambulance_name = ambulance['Ambulance Number']
        start_location = ambulance['Staging Location']

        t_start = time.perf_counter()

        #Run Dijkstra's algorithm
        traveled_time, route = dijkstra.find_shortest_path(world_graph, start_location, call_location)

        t_end = time.perf_counter()
        algorithm_time = t_end - t_start
        total_algorithm_time += algorithm_time

        if traveled_time < min_time:
            min_time = traveled_time
            best_ambulance = ambulance_name
            best_route = route


    #print(f"Call {call_id} at {call_location}: Selected {best_ambulance} (Time: {min_time:.2f})")
    #print(' ')

    log_entry = (
        f"Call ID: {call_id}, "
        f"Call Type: {call_type}, "
        f"Call Location: {call_location}, "
        f"Selected Ambulance: {best_ambulance}, "
        f"Route: {best_route}, "
        f"Time: {min_time:.2f}"
    )

    with open(log_file_path, 'a') as f:
        f.write(log_entry + '\n')

print("--- Simulation Complete ---")
print('')
print('')
print(f"Total Algorithm Time: {total_algorithm_time:.6f} seconds")