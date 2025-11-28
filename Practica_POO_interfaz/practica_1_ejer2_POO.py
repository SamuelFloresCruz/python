import tkinter as tk
from tkinter import messagebox

class Rectangulo:
    def __init__(self, largo=0.0, ancho=0.0):
        self._largo = largo
        self._ancho = ancho
    
    def calcular_area(self):
        return self._largo * self._ancho
    
    # Propiedad para largo
    @property
    def largo(self):
        return self._largo
    
    @largo.setter
    def largo(self, valor):
        if valor <= 0:
            raise ValueError("El largo debe ser mayor que cero")
        self._largo = valor
    
    # Propiedad para ancho
    @property
    def ancho(self):
        return self._ancho
    
    @ancho.setter
    def ancho(self, valor):
        if valor <= 0:
            raise ValueError("El ancho debe ser mayor que cero")
        self._ancho = valor

class AplicacionPintura:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Tiempo de Pintura")
        
        # Crear objetos Rectángulo para pared y ventana
        self.pared = Rectangulo()
        self.ventana = Rectangulo()
        
        # Configurar interfaz gráfica
        self.configurar_interfaz()
    
    def configurar_interfaz(self):
        # Frame principal
        frame_principal = tk.Frame(self.root, padx=20, pady=20)
        frame_principal.pack()
        
        # Título
        tk.Label(frame_principal, text="Dimensiones (metros)", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Pared
        tk.Label(frame_principal, text="Pared", font=("Arial", 12)).grid(row=1, column=0, columnspan=2, sticky="w")
        
        tk.Label(frame_principal, text="Largo:").grid(row=2, column=0, sticky="e")
        self.entry_pared_largo = tk.Entry(frame_principal)
        self.entry_pared_largo.grid(row=2, column=1, pady=5)
        
        tk.Label(frame_principal, text="Ancho:").grid(row=3, column=0, sticky="e")
        self.entry_pared_ancho = tk.Entry(frame_principal)
        self.entry_pared_ancho.grid(row=3, column=1, pady=5)
        
        # Ventana
        tk.Label(frame_principal, text="Ventana", font=("Arial", 12)).grid(row=4, column=0, columnspan=2, sticky="w", pady=(10,0))
        
        tk.Label(frame_principal, text="Largo:").grid(row=5, column=0, sticky="e")
        self.entry_ventana_largo = tk.Entry(frame_principal)
        self.entry_ventana_largo.grid(row=5, column=1, pady=5)
        
        tk.Label(frame_principal, text="Ancho:").grid(row=6, column=0, sticky="e")
        self.entry_ventana_ancho = tk.Entry(frame_principal)
        self.entry_ventana_ancho.grid(row=6, column=1, pady=5)
        
        # Botón calcular
        btn_calcular = tk.Button(frame_principal, text="Calcular Tiempo", command=self.calcular_tiempo)
        btn_calcular.grid(row=7, column=0, columnspan=2, pady=20)
        
        # Resultado
        self.label_resultado = tk.Label(frame_principal, text="", font=("Arial", 12))
        self.label_resultado.grid(row=8, column=0, columnspan=2)
    
    def calcular_tiempo(self):
        try:
            # Obtener y establecer dimensiones usando propiedades
            self.pared.largo = float(self.entry_pared_largo.get())
            self.pared.ancho = float(self.entry_pared_ancho.get())
            
            self.ventana.largo = float(self.entry_ventana_largo.get())
            self.ventana.ancho = float(self.entry_ventana_ancho.get())
            
            # Validar que la ventana sea más pequeña que la pared
            if self.ventana.largo >= self.pared.largo or self.ventana.ancho >= self.pared.ancho:
                raise ValueError("La ventana no puede ser más grande que la pared")
            
            # Calcular áreas
            area_pared = self.pared.calcular_area()
            area_ventana = self.ventana.calcular_area()
            
            # Calcular área a pintar y tiempo
            area_a_pintar = area_pared - area_ventana
            tiempo_minutos = area_a_pintar * 10  # 10 minutos por m²
            
            # Convertir a horas y minutos
            horas = int(tiempo_minutos // 60)
            minutos = int(tiempo_minutos % 60)
            
            # Mostrar resultado
            resultado = f"Área a pintar: {area_a_pintar:.2f} m²\n"
            resultado += f"Tiempo estimado: {horas} horas y {minutos} minutos"
            
            self.label_resultado.config(text=resultado)
            
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionPintura(root)
    root.mainloop()