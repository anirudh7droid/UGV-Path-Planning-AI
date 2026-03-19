import heapq

def dijkstra(graph, start):

    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    pq = [(0, start)]

    while pq:
        current_distance, node = heapq.heappop(pq)

        for neighbor, weight in graph[node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances


def get_india_graph():
    return {
        "Delhi": {"Jaipur": 281, "Lucknow": 555, "Chandigarh": 245},
        "Jaipur": {"Delhi": 281, "Ahmedabad": 657, "Mumbai": 1148},
        "Lucknow": {"Delhi": 555, "Patna": 535, "Kolkata": 985},
        "Chandigarh": {"Delhi": 245},
        "Ahmedabad": {"Jaipur": 657, "Mumbai": 524},
        "Mumbai": {"Ahmedabad": 524, "Pune": 148},
        "Pune": {"Mumbai": 148, "Hyderabad": 560},
        "Hyderabad": {"Pune": 560, "Bangalore": 569},
        "Bangalore": {"Hyderabad": 569, "Chennai": 346},
        "Chennai": {"Bangalore": 346, "Kolkata": 1670},
        "Kolkata": {"Lucknow": 985, "Chennai": 1670},
        "Patna": {"Lucknow": 535}
    }
