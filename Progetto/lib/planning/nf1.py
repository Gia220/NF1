import collections

class NF1Planner:
    def __init__(self, map_obj):
        self.map = map_obj
        self.width = map_obj.width
        self.height = map_obj.height
        self.value_grid = []

    def compute_navigation_function(self, goal_x_m, goal_y_m):
        """
        Genera l'onda (Wavefront) partendo dal target.
        """
        # 1. Converti coordinate Target da Metri a Indici Griglia
        gx = int(goal_x_m / self.map.resolution)
        gy = int(goal_y_m / self.map.resolution)

        # Controllo sicurezza
        if gx < 0 or gx >= self.width or gy < 0 or gy >= self.height:
            print("ERRORE: Target fuori dalla mappa!")
            return False
        
        if self.map.grid[gy][gx] == 1:
            print("ERRORE: Il Target è dentro un muro!")
            return False

        # 2. Inizializza la Griglia dei Valori
        # -1 = Non visitato (sconosciuto)
        # -2 = Muro
        self.value_grid = [[-1 for _ in range(self.width)] for _ in range(self.height)]

        # Copia i muri dalla mappa originale
        for y in range(self.height):
            for x in range(self.width):
                if self.map.grid[y][x] == 1:
                    self.value_grid[y][x] = -2

        # 3. BFS (Breadth-First Search) - L'Algoritmo dell'Onda
        queue = collections.deque()
        
        # Partiamo dal target con valore 0
        self.value_grid[gy][gx] = 0
        queue.append((gx, gy))

        print("Generazione onda NF1 in corso...")

        while queue:
            cx, cy = queue.popleft()
            current_val = self.value_grid[cy][cx]

            # Controlla i 4 vicini (Nord, Sud, Est, Ovest)
            neighbors = [
                (cx+1, cy), (cx-1, cy), 
                (cx, cy+1), (cx, cy-1)
            ]

            for nx, ny in neighbors:
                # Se è dentro la mappa
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    # Se non è un muro (-2) e non è ancora stato visitato (-1)
                    if self.value_grid[ny][nx] == -1:
                        self.value_grid[ny][nx] = current_val + 1
                        queue.append((nx, ny))
        
        print("Onda completata!")
        return True

    def get_path(self, start_x_m, start_y_m):
        """
        Trova il percorso scendendo lungo i numeri (Gradient Descent)
        """
        sx = int(start_x_m / self.map.resolution)
        sy = int(start_y_m / self.map.resolution)

        path = []
        current_x, current_y = sx, sy

        # Controlliamo se siamo partiti in un punto valido
        if self.value_grid[sy][sx] < 0:
            print("ERRORE: Il robot è in un muro o in una zona irraggiungibile!")
            return []

        print(f"Calcolo percorso da ({sx},{sy}) a Target...")
        
        # Aggiungi il punto di partenza
        path.append( (current_x * self.map.resolution + 0.5, current_y * self.map.resolution + 0.5) )

        # Scendi finché non arrivi a 0 (il target)
        while self.value_grid[current_y][current_x] != 0:
            
            best_val = self.value_grid[current_y][current_x]
            best_x, best_y = current_x, current_y
            found_better = False

            # Cerca il vicino con il numero più basso (inclusi diagonali per fluidità)
            neighbors = [
                (current_x+1, current_y), (current_x-1, current_y), 
                (current_x, current_y+1), (current_x, current_y-1),
                (current_x+1, current_y+1), (current_x-1, current_y-1),
                (current_x+1, current_y-1), (current_x-1, current_y+1)
            ]

            for nx, ny in neighbors:
                if 0 <= nx < self.width and 0 <= ny < self.height:
                    val = self.value_grid[ny][nx]
                    # Se è una casella valida (>=0) e ha un valore più basso
                    if val >= 0 and val < best_val:
                        best_val = val
                        best_x, best_y = nx, ny
                        found_better = True
            
            if not found_better:
                print("Trappola! Non riesco a scendere (Minimo locale).")
                break
            
            current_x, current_y = best_x, best_y
            
            # Convertiamo indici in metri (aggiungiamo 0.5 per mirare al centro della cella)
            real_x = current_x * self.map.resolution + 0.5
            real_y = current_y * self.map.resolution + 0.5
            path.append((real_x, real_y))

        print(f"Percorso trovato! Lunghezza: {len(path)} passi.")
        return path