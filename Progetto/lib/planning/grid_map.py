import sys

class Map2D:
    def __init__(self, filename, resolution=1.0):
        """
        resolution: Quanti metri è grande una cella? (Default = 1 metro)
        """
        self.grid = []
        self.width = 0
        self.height = 0
        self.resolution = resolution
        self.load_map(filename)

    def load_map(self, filename):
        try:
            with open(filename, 'r') as f:
                # Legge la prima riga (Dimensioni)
                line = f.readline().split()
                if len(line) < 2:
                    print("Errore: Prima riga del file mappa non valida")
                    return
                
                self.width = int(line[0])
                self.height = int(line[1])
                
                print(f"Caricamento mappa {self.width}x{self.height}...")

                # Legge le righe successive (La griglia)
                self.grid = []
                for line in f:
                    # Converte "0 1 0" in [0, 1, 0]
                    row_data = [int(val) for val in line.split()]
                    if len(row_data) > 0:
                        self.grid.append(row_data)
                
                print("Mappa caricata con successo!")
                
        except FileNotFoundError:
            print(f"ERRORE: Il file {filename} non esiste!")
            sys.exit(1)

    def get_cell(self, x_meters, y_meters):
        """
        Converte metri in indici di matrice (row, col)
        Restituisce il valore della cella (0=libero, 1=muro)
        """
        # Conversione Metri -> Indici
        col = int(x_meters / self.resolution)
        row = int(y_meters / self.resolution)

        # Controllo se siamo fuori mappa
        if col < 0 or col >= self.width or row < 0 or row >= self.height:
            return 1 # Considera fuori mappa come Muro

        # NOTA: Le liste sono grid[riga][colonna] -> grid[y][x]
        return self.grid[row][col]

    def print_map_terminal(self):
        """Disegna la mappa nel terminale per debug"""
        print("-" * (self.width * 2))
        for row in self.grid:
            line = ""
            for cell in row:
                if cell == 1:
                    line += "##" # Muro
                else:
                    line += "  " # Libero
            print(line)
        print("-" * (self.width * 2))