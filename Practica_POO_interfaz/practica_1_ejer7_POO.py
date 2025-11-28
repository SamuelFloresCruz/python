import tkinter as tk
from tkinter import ttk, messagebox
from abc import ABC, abstractmethod

class Jugador(ABC):
    def __init__(self, numero, nombre, minutos):
        self.numero = numero
        self.nombre = nombre
        self.minutos_jugados = minutos
    
    @abstractmethod
    def mostrar_info(self):
        pass

class Portero(Jugador):
    def __init__(self, numero, nombre, minutos):
        super().__init__(numero, nombre, minutos)
    
    def mostrar_info(self):
        return f"PORTERO | #{self.numero} | {self.nombre} | {self.minutos_jugados} min"

class Defensa(Jugador):
    def __init__(self, numero, nombre, minutos, goles):
        super().__init__(numero, nombre, minutos)
        self.goles = goles
    
    def mostrar_info(self):
        return f"DEFENSA | #{self.numero} | {self.nombre} | {self.minutos_jugados} min | {self.goles} goles"

class Medio(Jugador):
    def __init__(self, numero, nombre, minutos, goles):
        super().__init__(numero, nombre, minutos)
        self.goles = goles
    
    def mostrar_info(self):
        return f"MEDIO | #{self.numero} | {self.nombre} | {self.minutos_jugados} min | {self.goles} goles"

class Delantero(Jugador):
    def __init__(self, numero, nombre, minutos, goles):
        super().__init__(numero, nombre, minutos)
        self.goles = goles
    
    def mostrar_info(self):
        return f"DELANTERO | #{self.numero} | {self.nombre} | {self.minutos_jugados} min | {self.goles} goles"

class EquipoFutbolApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Equipo de futbol")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Variables de control
        self.jugadores = []
        self.posicion_var = tk.StringVar(value="Portero")
        self.goles_var = tk.StringVar(value="0")
        
        # Crear interfaz idéntica a la imagen
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Configurar estilo minimalista
        self.root.configure(bg='white')
        style = ttk.Style()
        style.configure('TFrame', background='white')
        style.configure('TLabel', background='white', font=('Arial', 10))
        style.configure('TRadiobutton', background='white', font=('Arial', 10))
        style.configure('TButton', background='#f0f0f0', font=('Arial', 10))
        
        # Título
        ttk.Label(self.root, text="Equipo de futbol", font=('Arial', 14, 'bold'), 
                 background='white').pack(pady=10)
        
        # Sección de posición del jugador
        pos_frame = ttk.LabelFrame(self.root, text="Posición del jugador", padding=10)
        pos_frame.pack(fill=tk.X, padx=20, pady=5)
        
        ttk.Radiobutton(pos_frame, text="Portero", variable=self.posicion_var, 
                       value="Portero", command=self.actualizar_campos).pack(anchor='w')
        ttk.Radiobutton(pos_frame, text="Defensa", variable=self.posicion_var, 
                       value="Defensa", command=self.actualizar_campos).pack(anchor='w')
        ttk.Radiobutton(pos_frame, text="Medio", variable=self.posicion_var, 
                       value="Medio", command=self.actualizar_campos).pack(anchor='w')
        ttk.Radiobutton(pos_frame, text="Delantero", variable=self.posicion_var, 
                       value="Delantero", command=self.actualizar_campos).pack(anchor='w')
        
        # Botones
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        ttk.Button(btn_frame, text="Capturar datos", command=self.capturar_datos).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Mostrar datos", command=self.mostrar_datos).pack(side='left', padx=5)
        
        # Separador
        ttk.Separator(self.root).pack(fill=tk.X, padx=20, pady=5)
        
        # Sección de datos del jugador
        data_frame = ttk.LabelFrame(self.root, text="Datos del jugador", padding=10)
        data_frame.pack(fill=tk.X, padx=20, pady=5)
        
        # Número de uniforme
        ttk.Label(data_frame, text="Núm. uniforme:").grid(row=0, column=0, sticky='w', pady=5)
        self.numero_entry = ttk.Entry(data_frame, width=15)
        self.numero_entry.grid(row=0, column=1, sticky='w', pady=5)
        
        # Nombre
        ttk.Label(data_frame, text="Nombre:").grid(row=1, column=0, sticky='w', pady=5)
        self.nombre_entry = ttk.Entry(data_frame, width=25)
        self.nombre_entry.grid(row=1, column=1, sticky='w', pady=5)
        
        # Minutos jugados
        ttk.Label(data_frame, text="Min. jugados:").grid(row=2, column=0, sticky='w', pady=5)
        self.minutos_entry = ttk.Entry(data_frame, width=15)
        self.minutos_entry.grid(row=2, column=1, sticky='w', pady=5)
        
        # Goles anotados
        goles_frame = ttk.Frame(data_frame)
        goles_frame.grid(row=3, column=0, columnspan=2, sticky='w', pady=5)
        ttk.Label(goles_frame, text="Goles anotados:").pack(side='left')
        self.goles_entry = ttk.Entry(goles_frame, width=5, textvariable=self.goles_var)
        self.goles_entry.pack(side='left')
        
        # Inicializar estado de campos
        self.actualizar_campos()
    
    def actualizar_campos(self):
        if self.posicion_var.get() == "Portero":
            self.goles_entry.config(state='disabled')
            self.goles_var.set("0")
        else:
            self.goles_entry.config(state='normal')
    
    def capturar_datos(self):
        try:
            numero = int(self.numero_entry.get())
            nombre = self.nombre_entry.get().strip()
            minutos = int(self.minutos_entry.get())
            posicion = self.posicion_var.get()
            
            if not nombre:
                raise ValueError("El nombre no puede estar vacío")
            
            if posicion == "Portero":
                jugador = Portero(numero, nombre, minutos)
            else:
                goles = int(self.goles_entry.get())
                if posicion == "Defensa":
                    jugador = Defensa(numero, nombre, minutos, goles)
                elif posicion == "Medio":
                    jugador = Medio(numero, nombre, minutos, goles)
                else:  # Delantero
                    jugador = Delantero(numero, nombre, minutos, goles)
            
            self.jugadores.append(jugador)
            messagebox.showinfo("Éxito", "Datos del jugador capturados correctamente")
            self.limpiar_campos()
            
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")
    
    def mostrar_datos(self):
        # Crear ventana para mostrar datos
        datos_window = tk.Toplevel(self.root)
        datos_window.title("Datos de Jugadores")
        datos_window.geometry("400x300")
        
        text_area = tk.Text(datos_window, wrap=tk.WORD)
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        if not self.jugadores:
            text_area.insert(tk.END, "No hay jugadores registrados")
        else:
            for jugador in self.jugadores:
                text_area.insert(tk.END, jugador.mostrar_info() + "\n\n")
        
        text_area.config(state='disabled')
    
    def limpiar_campos(self):
        self.numero_entry.delete(0, tk.END)
        self.nombre_entry.delete(0, tk.END)
        self.minutos_entry.delete(0, tk.END)
        self.goles_var.set("0")
        self.actualizar_campos()


if __name__ == "__main__":
    root = tk.Tk()
    app = EquipoFutbolApp(root)
    root.mainloop()