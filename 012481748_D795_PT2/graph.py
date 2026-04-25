
def create_graph(location_network_df):
    graph = {}
    for index, row in location_network_df.iterrows():
        start = row['Start']
        end = row['End']
        #Calculate weight based on requirement: Travel Time + Traffic Delay
        weight = row['Travel Time'] + row['Traffic Delay']
        if start not in graph:
            graph[start] = {}
        graph[start][end] = weight
    return graph