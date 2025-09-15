import networkx as nx
import matplotlib.pyplot as plt

graph = {
    "L": ["M", "A"],
    "M": ["S"],
    "S": ["P", "LL"],
    "A": ["R"],
    "R": ["I"],
    "I": ["N"],
    "LL": [],
    "P": [],
    "N": []
}

def Grafo_DFS(graph, node): #definos el nombre de nuestra funcion y los parametos
    stack = [node] #creamos una pila y le asignamos el nodo
    visited=[] #creamos una lista vacia para los nodos visitados
    print("Recorrido DFS: ", end = " " )#nos brinda la ruta del nodo en DFS 
    while stack: #mientas que la pila tenga elemento
        s = stack.pop() #sacamos el ultimo elemento de la pila y lo almacenamos en S
        if s not in visited: #si s no esta en visitados
            visited.append(s)#lo agregamos a visitados
            print(s, end = " ")#imprimimos s
        for neighbor in graph[s]: #por cada vecino en el grafo de s
            if neighbor not in visited: #si el vecino no esta en visitados
                stack.append(neighbor) #lo agregamos a la pila
    return visited
dfs_route = Grafo_DFS(graph, "L")
print("\nRecorrido DFS:", dfs_route)

def Grafo_BfS(graph,node): 
    store = [node] 
    visited = [node] 
    print("Recorrido BFS: ", end = " ") 

    while store: 
        s =  store.pop(0) 
        print(s, end = " ") 

        for neighbor in graph[s]: 
            if neighbor not in visited:
                store.append(neighbor) 
                visited.append(neighbor) 
    return visited
bfs_route = Grafo_BfS(graph, "L")
print("\nRecorrido BFS:", bfs_route)

if len(dfs_route) > 1 and len(bfs_route) > 1:
    print("Recorrido DFS:", dfs_route)
    print("Recorrido BFS:", bfs_route)
# Crear el grafo con NetworkX 
    G = nx.DiGraph()
    for node, neighbors in graph.items():
        for n in neighbors:
            G.add_edge(node, n)

    # Asignar posiciones manualmente según niveles:
    levels = {
        0: ["L"],
        1: ["M", "A"],
        2: ["S", "R"],
        3: ["P", "LL", "I"],
        4: ["N"]
    }
    pos = {}

    for level, nodes in levels.items():
        n = len(nodes)
        # Distribuir los nodos horizontalmente centrados.
        for i, node in enumerate(nodes):
            pos[node] = (i - (n - 1)/2, -level)

    fig,ax=plt.subplots(1,2,figsize=(14,7))

    # --- Figura para DFS ---
if len(dfs_route) > 1:
    # Graficar DFS 
        nx.draw_networkx_nodes(G, pos, node_color="lightblue", node_size=2000, ax=ax[0])
        nx.draw_networkx_labels(G, pos, font_size=16, ax=ax[0])

    # Genera las aristas 
        dfs_edges = [(dfs_route[i], dfs_route[i+1]) for i in range(len(dfs_route)-1)]
        # Dibujar solo las aristas del recorrido DFS en rojo
        nx.draw_networkx_edges(G, pos, edgelist=dfs_edges, edge_color='red', 
                            width=2, arrows=True, ax=ax[0])

        ax[0].set_title("Grafo y Ruta DFS ")
        ax[0].axis('off')  # quita los ejes

# --- Figura para BFS ---
        if len(bfs_route) > 1:
        # Graficar BFS en el segundo subgráfico
            nx.draw_networkx_nodes(G, pos, node_color="lightgreen", node_size=2000, ax=ax[1])
            nx.draw_networkx_labels(G, pos, font_size=16, ax=ax[1])

            bfs_edges = [(bfs_route[i], bfs_route[i+1]) for i in range(len(bfs_route)-1)]

            nx.draw_networkx_edges(G, pos, edgelist=bfs_edges, edge_color='green', 
                                width=2, arrows=True, ax=ax[1])
            
            ax[1].set_title("Grafo y Ruta BFS ")
            ax[1].axis('off') 

        plt.tight_layout()  
        plt.show()
