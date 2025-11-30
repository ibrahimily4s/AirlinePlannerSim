import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import networkx as nx

class AirlinePlannerGUI:
    def __init__(self, graph, scheduler, passenger_sim):
        self.graph = graph
        self.scheduler = scheduler
        self.passenger_sim = passenger_sim
        
        self.root = tk.Tk()
        self.root.title("Airline Planner Simulation")
        self.root.geometry("1200x700")
        
        self._create_widgets()
    
    def _create_widgets(self):
        # Left panel - Controls
        left_frame = tk.Frame(self.root, width=300, bg='#f0f0f0')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=10, pady=10)
        
        tk.Label(left_frame, text="Route Planner", font=('Arial', 16, 'bold'), bg='#f0f0f0').pack(pady=10)
        
        # Route selection
        tk.Label(left_frame, text="From:", bg='#f0f0f0').pack()
        self.from_var = tk.StringVar()
        from_combo = ttk.Combobox(left_frame, textvariable=self.from_var, width=20)
        from_combo['values'] = list(self.graph.airports)
        from_combo.pack(pady=5)
        
        tk.Label(left_frame, text="To:", bg='#f0f0f0').pack()
        self.to_var = tk.StringVar()
        to_combo = ttk.Combobox(left_frame, textvariable=self.to_var, width=20)
        to_combo['values'] = list(self.graph.airports)
        to_combo.pack(pady=5)
        
        tk.Button(left_frame, text="Find Shortest Path", command=self._find_path, 
                 bg='#4CAF50', fg='white', font=('Arial', 10, 'bold')).pack(pady=10)
        
        self.result_text = tk.Text(left_frame, height=10, width=35)
        self.result_text.pack(pady=10)
        
        tk.Button(left_frame, text="Show Schedule", command=self._show_schedule,
                 bg='#2196F3', fg='white', font=('Arial', 10, 'bold')).pack(pady=5)
        
        tk.Button(left_frame, text="Passenger Stats", command=self._show_passenger_stats,
                 bg='#FF9800', fg='white', font=('Arial', 10, 'bold')).pack(pady=5)
        
        # Right panel - Visualization
        right_frame = tk.Frame(self.root)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=right_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self._draw_network()
    
    def _draw_network(self):
        self.ax.clear()
        G = nx.DiGraph()
        
        for airport in self.graph.airports:
            G.add_node(airport)
        
        for from_ap, to_ap, dist, time in self.graph.get_all_routes():
            G.add_edge(from_ap, to_ap, weight=dist)
        
        pos = nx.spring_layout(G, k=2, iterations=50)
        nx.draw(G, pos, ax=self.ax, with_labels=True, node_color='lightblue', 
                node_size=2000, font_size=10, font_weight='bold', 
                arrows=True, arrowsize=20, edge_color='gray')
        
        self.ax.set_title("Airline Route Network", fontsize=14, fontweight='bold')
        self.canvas.draw()
    
    def _find_path(self):
        from_airport = self.from_var.get()
        to_airport = self.to_var.get()
        
        if not from_airport or not to_airport:
            messagebox.showwarning("Input Error", "Please select both airports")
            return
        
        path, distance = self.graph.dijkstra(from_airport, to_airport)
        
        self.result_text.delete(1.0, tk.END)
        if path:
            self.result_text.insert(tk.END, f"Shortest Path:\n")
            self.result_text.insert(tk.END, " -> ".join(path) + "\n\n")
            self.result_text.insert(tk.END, f"Total Distance: {distance:.0f} km\n")
        else:
            self.result_text.insert(tk.END, "No path found!")
    
    def _show_schedule(self):
        schedule = self.scheduler.get_schedule()
        
        info = "Flight Schedule:\n" + "="*40 + "\n"
        for flight in schedule[:10]:  # Show first 10
            info += f"{flight}\n"
        
        messagebox.showinfo("Schedule", info)
    
    def _show_passenger_stats(self):
        top_routes = self.passenger_sim.get_top_routes(5)
        
        info = "Top 5 Routes by Demand:\n" + "="*40 + "\n"
        for (origin, dest), demand in top_routes:
            load_factor = self.passenger_sim.calculate_load_factor(origin, dest)
            info += f"{origin}->{dest}: {demand} pax/day ({load_factor:.1f}% LF)\n"
        
        messagebox.showinfo("Passenger Stats", info)
    
    def run(self):
        self.root.mainloop()
