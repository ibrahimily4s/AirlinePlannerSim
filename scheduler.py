from datetime import datetime, timedelta
from typing import List, Dict

class Flight:
    def __init__(self, flight_id: str, origin: str, dest: str, 
                 departure: datetime, arrival: datetime, aircraft: str):
        self.flight_id = flight_id
        self.origin = origin
        self.dest = dest
        self.departure = departure
        self.arrival = arrival
        self.aircraft = aircraft
    
    def __repr__(self):
        return f"{self.flight_id}: {self.origin}->{self.dest} ({self.departure.strftime('%H:%M')}-{self.arrival.strftime('%H:%M')})"

class FlightScheduler:
    def __init__(self, min_turnaround_minutes: int = 45):
        self.flights: List[Flight] = []
        self.min_turnaround = timedelta(minutes=min_turnaround_minutes)
    
    def add_flight(self, flight: Flight) -> bool:
        """Add flight if no conflicts exist"""
        if self._has_conflict(flight):
            return False
        self.flights.append(flight)
        return True
    
    def _has_conflict(self, new_flight: Flight) -> bool:
        """Check for aircraft conflicts"""
        for existing in self.flights:
            if existing.aircraft != new_flight.aircraft:
                continue
            
            # Check if flights overlap
            if self._times_overlap(existing, new_flight):
                return True
            
            # Check turnaround time
            if existing.dest == new_flight.origin:
                if existing.arrival + self.min_turnaround > new_flight.departure:
                    return True
        
        return False
    
    def _times_overlap(self, f1: Flight, f2: Flight) -> bool:
        return not (f1.arrival <= f2.departure or f2.arrival <= f1.departure)
    
    def get_schedule(self) -> List[Flight]:
        return sorted(self.flights, key=lambda f: f.departure)
    
    def get_aircraft_utilization(self) -> Dict[str, float]:
        """Calculate utilization percentage per aircraft"""
        utilization = {}
        for flight in self.flights:
            duration = (flight.arrival - flight.departure).total_seconds() / 3600
            utilization[flight.aircraft] = utilization.get(flight.aircraft, 0) + duration
        
        # Assume 16 hour operational day
        return {ac: (hours / 16) * 100 for ac, hours in utilization.items()}
