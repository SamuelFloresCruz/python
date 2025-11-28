import tkinter as tk
from tkinter import messagebox
import math

class Punto:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
    
    def distancia_a(self, otro_punto):
        return math.sqrt((self.x - otro_punto.x)**2 + (self.y - otro_punto.y)**2)

class DistanciaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Cálculo de Distancia entre Puntos")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.configure(bg='#F5F5DC')  # Fondo beige
        
        # Puntos para almacenar las coordenadas
        self.punto1 = Punto()
        self.punto2 = Punto()
        self.punto_actual = 1  # 1 o 2
        
        # Crear interfaz
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#F5F5DC', padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame superior (coordenadas y botones)
        top_frame = tk.Frame(main_frame, bg='#F5F5DC')
        top_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Frame para coordenadas (izquierda)
        coords_frame = tk.LabelFrame(top_frame, text="Coordenadas del punto", 
                                   bg='#F5F5DC', padx=10, pady=10)
        coords_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Coordenada X
        tk.Label(coords_frame, text="Coordenada X:", bg='#F5F5DC').grid(row=0, column=0, sticky='w', pady=2)
        self.x_entry = tk.Entry(coords_frame)
        self.x_entry.grid(row=0, column=1, padx=5, pady=2)
        
        # Coordenada Y
        tk.Label(coords_frame, text="Coordenada Y:", bg='#F5F5DC').grid(row=1, column=0, sticky='w', pady=2)
        self.y_entry = tk.Entry(coords_frame)
        self.y_entry.grid(row=1, column=1, padx=5, pady=2)
        
        # Frame para botones (derecha)
        btn_frame = tk.Frame(top_frame, bg='#F5F5DC', padx=10)
        btn_frame.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Botones
        tk.Button(btn_frame, text="Capturar coordenadas", width=18,
                 command=self.capturar_coordenadas, bg='#D2B48C').pack(pady=5)
        tk.Button(btn_frame, text="Calcular distancia", width=18,
                 command=self.calcular_distancia, bg='#D2B48C').pack(pady=5)
        tk.Button(btn_frame, text="Salir", width=18,
                 command=self.root.quit, bg='#D2B48C').pack(pady=5)
        
        # Frame inferior (selección de punto)
        bottom_frame = tk.Frame(main_frame, bg='#F5F5DC')
        bottom_frame.pack(fill=tk.X)
        
        # Selección de punto
        punto_frame = tk.LabelFrame(bottom_frame, text="Seleccione un punto", 
                                  bg='#F5F5DC', padx=10, pady=10)
        punto_frame.pack(side=tk.LEFT, padx=(0, 10))
        
        self.punto_var = tk.IntVar(value=1)
        tk.Radiobutton(punto_frame, text="Punto 1", variable=self.punto_var, 
                      value=1, command=self.actualizar_punto, bg='#F5F5DC',
                      selectcolor='white').pack(anchor='w')
        tk.Radiobutton(punto_frame, text="Punto 2", variable=self.punto_var, 
                      value=2, command=self.actualizar_punto, bg='#F5F5DC',
                      selectcolor='white').pack(anchor='w')
        
        # Área de resultados
        self.resultado = tk.StringVar()
        tk.Label(bottom_frame, textvariable=self.resultado, bg='#F5F5DC', 
                font=('Arial', 10), wraplength=250, justify='left').pack(side=tk.RIGHT, fill=tk.X, expand=True)
    
    def actualizar_punto(self):
        self.punto_actual = self.punto_var.get()
        if self.punto_actual == 1:
            punto = self.punto1
        else:
            punto = self.punto2
        
        self.x_entry.delete(0, tk.END)
        self.y_entry.delete(0, tk.END)
        self.x_entry.insert(0, str(punto.x))
        self.y_entry.insert(0, str(punto.y))
    
    def capturar_coordenadas(self):
        try:
            x = float(self.x_entry.get())
            y = float(self.y_entry.get())
            
            if self.punto_actual == 1:
                self.punto1 = Punto(x, y)
            else:
                self.punto2 = Punto(x, y)
            
            messagebox.showinfo("Éxito", f"Coordenadas del Punto {self.punto_actual} capturadas")
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")
    
    def calcular_distancia(self):
        distancia = self.punto1.distancia_a(self.punto2)
        self.resultado.set(f"Distancia entre puntos:\nP1({self.punto1.x}, {self.punto1.y})\nP2({self.punto2.x}, {self.punto2.y})\n\nDistancia: {distancia:.2f}")


if __name__ == "__main__":
    root = tk.Tk()
    app = DistanciaApp(root)
    root.mainloop()