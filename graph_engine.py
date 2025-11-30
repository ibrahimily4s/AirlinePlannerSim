import heapq
from typing import Dict, List, Tuple

class AirportGraph:
    def __init__(self):
        self.graph = {}  # {airport: [(neighbor, distance, time)]}
        self.airports = set()
    
    def add_airport(self, code: str):
        if code not in self.graph:
            self.graph[code] = []
            self.airports.add(code)
    
    def add_route(self, from_airport: str, to_airport: str, distance: float, flight_time: float):
        self.add_airport(from_airport)
        self.add_airport(to_airport)
        self.graph[from_airport].append((to_airport, distance, flight_time))
    
    def dijkstra(self, start: str, end: str, metric='distance') -> Tuple[List[str], float]:
        """Find shortest path using Dijkstra's algorithm"""
        if start not in self.graph or end not in self.graph:
            return [], float('inf')
        
        distances = {airport: float('inf') for airport in self.airports}
        distances[start] = 0
        previous = {}
        pq = [(0, start)]
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current == end:
                break
            
            if current_dist > distances[current]:
                continue
            
            for neighbor, dist, time in self.graph[current]:
                weight = dist if metric == 'distance' else time
                new_dist = current_dist + weight
                
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current
                    heapq.heappush(pq, (new_dist, neighbor))
        
        # Reconstruct path
        path = []
        current = end
        while current in previous:
            path.append(current)
            current = previous[current]
        path.append(start)
        path.reverse()
        
        return path, distances[end]
    
    def get_all_routes(self) -> List[Tuple[str, str, float, float]]:
        routes = []
        for from_airport, connections in self.graph.items():
            for to_airport, distance, time in connections:
                routes.append((from_airport, to_airport, distance, time))
        return routes
