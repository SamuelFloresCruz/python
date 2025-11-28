import tkinter as tk
from tkinter import messagebox

class ConversorMoneda:
    def __init__(self, tipo_cambio=6.96):  # Tipo de cambio BOB a USD (ejemplo)
        self._tipo_cambio = tipo_cambio
        self._cantidad_bob = 0.0
    
    # Propiedad para tipo de cambio
    @property
    def tipo_cambio(self):
        return self._tipo_cambio
    
    @tipo_cambio.setter
    def tipo_cambio(self, valor):
        if valor <= 0:
            raise ValueError("El tipo de cambio debe ser mayor que cero")
        self._tipo_cambio = valor
    
    # Propiedad para cantidad en BOB
    @property
    def cantidad_bob(self):
        return self._cantidad_bob
    
    @cantidad_bob.setter
    def cantidad_bob(self, valor):
        if valor < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self._cantidad_bob = valor
    
    def convertir_a_dolares(self):
        """Convierte la cantidad de BOB a USD"""
        return self._cantidad_bob / self._tipo_cambio

class ConversorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor BOB a USD")
        
        # Crear conversor con tipo de cambio inicial
        self.conversor = ConversorMoneda()
        
        # Configurar interfaz gráfica
        self.configurar_interfaz()
    
    def configurar_interfaz(self):
        # Frame principal
        frame_principal = tk.Frame(self.root, padx=20, pady=20)
        frame_principal.pack()
        
        # Título
        tk.Label(frame_principal, text="Conversor de Moneda", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Tipo de cambio
        tk.Label(frame_principal, text="Tipo de cambio (1 USD = BOB):").grid(row=1, column=0, sticky="e")
        self.entry_tipo_cambio = tk.Entry(frame_principal)
        self.entry_tipo_cambio.insert(0, str(self.conversor.tipo_cambio))
        self.entry_tipo_cambio.grid(row=1, column=1, pady=5)
        
        # Cantidad en BOB
        tk.Label(frame_principal, text="Cantidad en BOB:").grid(row=2, column=0, sticky="e")
        self.entry_cantidad = tk.Entry(frame_principal)
        self.entry_cantidad.grid(row=2, column=1, pady=5)
        
        # Botón convertir
        btn_convertir = tk.Button(frame_principal, text="Convertir a USD", command=self.convertir)
        btn_convertir.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Resultado
        self.label_resultado = tk.Label(frame_principal, text="", font=("Arial", 12))
        self.label_resultado.grid(row=4, column=0, columnspan=2)
    
    def convertir(self):
        """Realiza la conversión de moneda"""
        try:
            # Actualizar tipo de cambio y cantidad
            self.conversor.tipo_cambio = float(self.entry_tipo_cambio.get())
            self.conversor.cantidad_bob = float(self.entry_cantidad.get())
            
            # Realizar conversión
            dolares = self.conversor.convertir_a_dolares()
            
            # Mostrar resultado
            resultado = f"{self.conversor.cantidad_bob:.2f} BOB = {dolares:.2f} USD\n"
            resultado += f"(Tipo de cambio: 1 USD = {self.conversor.tipo_cambio:.2f} BOB)"
            
            self.label_resultado.config(text=resultado)
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ConversorApp(root)
    root.mainloop()