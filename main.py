from graph_engine import AirportGraph
from scheduler import FlightScheduler, Flight
from passenger_sim import PassengerFlow
from gui import AirlinePlannerGUI
from datetime import datetime, timedelta

def create_sample_data():
    # Create airport network
    graph = AirportGraph()
    
    # Add routes (airport codes, distance in km, flight time in hours)
    routes = [
        ("JFK", "LAX", 3944, 5.5),
        ("JFK", "ORD", 1185, 2.5),
        ("LAX", "SFO", 543, 1.5),
        ("ORD", "DEN", 1475, 2.5),
        ("DEN", "LAX", 1398, 2.5),
        ("SFO", "SEA", 1094, 2.0),
        ("ORD", "ATL", 945, 2.0),
        ("ATL", "MIA", 974, 2.0),
        ("JFK", "BOS", 306, 1.0),
        ("LAX", "LAS", 379, 1.0),
    ]
    
    for origin, dest, dist, time in routes:
        graph.add_route(origin, dest, dist, time)
        graph.add_route(dest, origin, dist, time)  # Bidirectional
    
    # Create flight schedule
    scheduler = FlightScheduler()
    base_time = datetime.now().replace(hour=6, minute=0, second=0, microsecond=0)
    
    flights = [
        Flight("AA101", "JFK", "LAX", base_time, base_time + timedelta(hours=5.5), "N123AA"),
        Flight("AA102", "LAX", "JFK", base_time + timedelta(hours=7), base_time + timedelta(hours=12.5), "N123AA"),
        Flight("UA201", "ORD", "DEN", base_time + timedelta(hours=1), base_time + timedelta(hours=3.5), "N456UA"),
        Flight("DL301", "ATL", "MIA", base_time + timedelta(hours=2), base_time + timedelta(hours=4), "N789DL"),
    ]
    
    for flight in flights:
        scheduler.add_flight(flight)
    
    # Set passenger demand
    passenger_sim = PassengerFlow()
    passenger_sim.set_demand("JFK", "LAX", 250)
    passenger_sim.set_demand("LAX", "JFK", 230)
    passenger_sim.set_demand("ORD", "DEN", 150)
    passenger_sim.set_demand("ATL", "MIA", 180)
    passenger_sim.set_demand("JFK", "BOS", 200)
    
    return graph, scheduler, passenger_sim

def main():
    print("Initializing Airline Planner Simulation...")
    graph, scheduler, passenger_sim = create_sample_data()
    
    print(f"Network: {len(graph.airports)} airports, {len(graph.get_all_routes())} routes")
    print(f"Schedule: {len(scheduler.flights)} flights")
    
    # Launch GUI
    app = AirlinePlannerGUI(graph, scheduler, passenger_sim)
    app.run()

if __name__ == "__main__":
    main()
