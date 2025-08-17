import networkx as nx
import matplotlib.pyplot as plt

# Create a directed graph
G = nx.DiGraph()

# Add nodes (components)
G.add_node("Register A", pos=(0, 1))
G.add_node("ALU", pos=(1, 1))
G.add_node("Input B", pos=(0, 0))
G.add_node("MUX", pos=(2, 1))
G.add_node("Control Unit", pos=(2, 0))

# Add edges (connections)
G.add_edge("Register A", "ALU", label="A")
G.add_edge("Input B", "ALU", label="B")
G.add_edge("ALU", "MUX", label="A+B, A∨B, A⊕B")
G.add_edge("MUX", "Register A", label="Result")
G.add_edge("Control Unit", "MUX", label="S1S0")

# Set positions
pos = nx.get_node_attributes(G, 'pos')

# Draw the graph
plt.figure(figsize=(8, 4))
nx.draw(G, pos, with_labels=True, node_color='#66B2FF', node_size=2000, font_size=10, arrows=True)
nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'label'))
plt.title("Accumulator Design Diagram")
plt.axis('off')
plt.show()