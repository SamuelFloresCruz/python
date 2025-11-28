import tkinter as tk
from tkinter import messagebox

class Articulo:
    def __init__(self, clave=0, descripcion="", precio=0.0, cantidad=0):
        self._clave = clave
        self._descripcion = descripcion
        self._precio = precio
        self._cantidad = cantidad
    
    # Propiedad para clave
    @property
    def clave(self):
        return self._clave
    
    @clave.setter
    def clave(self, valor):
        if valor < 0:
            raise ValueError("La clave no puede ser negativa")
        self._clave = valor
    
    # Propiedad para descripción
    @property
    def descripcion(self):
        return self._descripcion
    
    @descripcion.setter
    def descripcion(self, valor):
        if not valor.strip():
            raise ValueError("La descripción no puede estar vacía")
        self._descripcion = valor
    
    # Propiedad para precio
    @property
    def precio(self):
        return self._precio
    
    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = valor
    
    # Propiedad para cantidad
    @property
    def cantidad(self):
        return self._cantidad
    
    @cantidad.setter
    def cantidad(self, valor):
        if valor < 0:
            raise ValueError("La cantidad no puede ser negativa")
        self._cantidad = valor
    
    def calcular_iva(self, porcentaje_iva=0.16):
        """Calcula el IVA del artículo"""
        return self._precio * porcentaje_iva

class SupermercadoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Artículos")
        
        # Crear un artículo de ejemplo
        self.articulo = Articulo(1, "Leche entera", 25.50, 10)
        
        # Configurar interfaz gráfica
        self.configurar_interfaz()
        self.actualizar_campos()
    
    def configurar_interfaz(self):
        # Frame principal
        frame_principal = tk.Frame(self.root, padx=20, pady=20)
        frame_principal.pack()
        
        # Título
        tk.Label(frame_principal, text="Datos del Artículo", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)
        
        # Campos del artículo
        tk.Label(frame_principal, text="Clave:").grid(row=1, column=0, sticky="e")
        self.entry_clave = tk.Entry(frame_principal)
        self.entry_clave.grid(row=1, column=1, pady=5)
        
        tk.Label(frame_principal, text="Descripción:").grid(row=2, column=0, sticky="e")
        self.entry_descripcion = tk.Entry(frame_principal)
        self.entry_descripcion.grid(row=2, column=1, pady=5)
        
        tk.Label(frame_principal, text="Precio:").grid(row=3, column=0, sticky="e")
        self.entry_precio = tk.Entry(frame_principal)
        self.entry_precio.grid(row=3, column=1, pady=5)
        
        tk.Label(frame_principal, text="Cantidad:").grid(row=4, column=0, sticky="e")
        self.entry_cantidad = tk.Entry(frame_principal)
        self.entry_cantidad.grid(row=4, column=1, pady=5)
        
        # Botones
        btn_frame = tk.Frame(frame_principal)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=10)
        
        btn_actualizar = tk.Button(btn_frame, text="Actualizar", command=self.actualizar_articulo)
        btn_actualizar.pack(side=tk.LEFT, padx=5)
        
        btn_calcular_iva = tk.Button(btn_frame, text="Calcular IVA", command=self.mostrar_iva)
        btn_calcular_iva.pack(side=tk.LEFT, padx=5)
        
        # Resultado
        self.label_resultado = tk.Label(frame_principal, text="", font=("Arial", 12))
        self.label_resultado.grid(row=6, column=0, columnspan=2)
    
    def actualizar_campos(self):
        """Actualiza los campos de entrada con los valores actuales del artículo"""
        self.entry_clave.delete(0, tk.END)
        self.entry_clave.insert(0, str(self.articulo.clave))
        
        self.entry_descripcion.delete(0, tk.END)
        self.entry_descripcion.insert(0, self.articulo.descripcion)
        
        self.entry_precio.delete(0, tk.END)
        self.entry_precio.insert(0, str(self.articulo.precio))
        
        self.entry_cantidad.delete(0, tk.END)
        self.entry_cantidad.insert(0, str(self.articulo.cantidad))
    
    def actualizar_articulo(self):
        """Actualiza el artículo con los valores de los campos de entrada"""
        try:
            self.articulo.clave = int(self.entry_clave.get())
            self.articulo.descripcion = self.entry_descripcion.get()
            self.articulo.precio = float(self.entry_precio.get())
            self.articulo.cantidad = int(self.entry_cantidad.get())
            
            messagebox.showinfo("Éxito", "Artículo actualizado correctamente")
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")
    
    def mostrar_iva(self):
        """Calcula y muestra el IVA del artículo"""
        try:
            iva = self.articulo.calcular_iva()
            subtotal = self.articulo.precio
            total = subtotal + iva
            
            resultado = f"Subtotal: ${subtotal:.2f}\n"
            resultado += f"IVA (16%): ${iva:.2f}\n"
            resultado += f"Total: ${total:.2f}"
            
            self.label_resultado.config(text=resultado)
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo calcular el IVA: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = SupermercadoApp(root)
    root.mainloop()