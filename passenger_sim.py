import random
from typing import Dict, Tuple

class PassengerFlow:
    def __init__(self, aircraft_capacity: int = 180):
        self.capacity = aircraft_capacity
        self.demand_matrix: Dict[Tuple[str, str], int] = {}
    
    def set_demand(self, origin: str, dest: str, daily_passengers: int):
        """Set expected daily passenger demand for a route"""
        self.demand_matrix[(origin, dest)] = daily_passengers
    
    def simulate_load(self, origin: str, dest: str) -> int:
        """Simulate actual passengers for a flight"""
        base_demand = self.demand_matrix.get((origin, dest), 50)
        # Add randomness (±20%)
        actual = int(base_demand * random.uniform(0.8, 1.2))
        return min(actual, self.capacity)
    
    def calculate_load_factor(self, origin: str, dest: str) -> float:
        """Calculate expected load factor"""
        demand = self.demand_matrix.get((origin, dest), 50)
        return min(demand / self.capacity, 1.0) * 100
    
    def estimate_revenue(self, origin: str, dest: str, avg_fare: float = 200) -> float:
        """Estimate revenue for a route"""
        passengers = self.simulate_load(origin, dest)
        return passengers * avg_fare
    
    def get_top_routes(self, n: int = 5) -> list:
        """Get top N routes by demand"""
        sorted_routes = sorted(self.demand_matrix.items(), key=lambda x: x[1], reverse=True)
        return sorted_routes[:n]
