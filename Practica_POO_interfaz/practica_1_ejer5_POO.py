import tkinter as tk
from tkinter import ttk, messagebox

class RestauranteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Restaurante")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        
        # Configurar color de fondo beige
        self.root.configure(bg='#F5F5DC')  # Código HEX para color beige
        
        # Precios de los productos
        self.precios = {
            "Hamburguesas sencillas": 15,
            "Hamburguesas c/queso": 18,
            "Hamburguesas especiales": 20,
            "Papas fritas": 8,
            "Refrescos": 5,
            "Postres": 6
        }
        
        # Diccionario para guardar los pedidos por mesa
        self.pedidos = {i: {producto: 0 for producto in self.precios} for i in range(1, 6)}
        
        # Crear interfaz
        self.crear_interfaz()
    
    def crear_interfaz(self):
        style = ttk.Style()
        style.configure('TFrame', background='#F5F5DC')
        style.configure('TLabel', background='#F5F5DC', font=('Arial', 10))
        style.configure('Title.TLabel', font=('Arial', 14, 'bold'), background='#F5F5DC')
        style.configure('TButton', background='#D2B48C')  # Color arena para botones
        style.configure('TCombobox', fieldbackground='white')
        style.configure('TLabelframe', background='#F5F5DC')
        style.configure('TLabelframe.Label', background='#F5F5DC')
        
        # Frame principal con fondo beige
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        ttk.Label(main_frame, text="RESTAURANTE", style='Title.TLabel').pack(pady=10)
        
        # Frame contenedor para las dos columnas
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Columna izquierda - Cantidad de alimentos
        alimentos_frame = ttk.LabelFrame(content_frame, text="Cantidad de Alimentos", padding=10)
        alimentos_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.controles_cantidad = {}
        for producto in self.precios:
            frame = ttk.Frame(alimentos_frame)
            frame.pack(fill=tk.X, pady=3)
            
            ttk.Label(frame, text=producto, width=25).pack(side=tk.LEFT)
            spin = ttk.Spinbox(frame, from_=0, to=20, width=5)
            spin.pack(side=tk.RIGHT)
            self.controles_cantidad[producto] = spin
        
        # Columna derecha - Botones de acción
        controles_frame = ttk.Frame(content_frame)
        controles_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=5, pady=5)
        
        # Botones de acción
        ttk.Button(controles_frame, text="Capturar orden", 
                  command=self.capturar_orden).pack(fill=tk.X, pady=5)
        ttk.Button(controles_frame, text="Calcular Cuenta", 
                  command=self.calcular_cuenta).pack(fill=tk.X, pady=5)
        ttk.Button(controles_frame, text="Salir", 
                  command=self.root.quit).pack(fill=tk.X, pady=5)
        
        # Selector de mesa en la parte inferior izquierda
        mesa_frame = ttk.LabelFrame(main_frame, text="Seleccionar Mesa", padding=10)
        mesa_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)
        
        self.mesa_var = tk.StringVar()
        self.mesa_cb = ttk.Combobox(mesa_frame, textvariable=self.mesa_var, 
                                   values=[f"Mesa {i}" for i in range(1, 6)], 
                                   state="readonly")
        self.mesa_cb.current(0)
        self.mesa_cb.pack()
    
    def capturar_orden(self):
        try:
            mesa = int(self.mesa_var.get().split()[1])
        except:
            messagebox.showerror("Error", "Seleccione una mesa válida")
            return
        
        for producto, spin in self.controles_cantidad.items():
            try:
                cantidad = int(spin.get())
                if cantidad < 0:
                    raise ValueError
                self.pedidos[mesa][producto] += cantidad
                spin.delete(0, tk.END)
                spin.insert(0, "0")
            except ValueError:
                continue
        
        messagebox.showinfo("Éxito", f"Orden capturada para Mesa {mesa}")
    
    def calcular_cuenta(self):
        try:
            mesa = int(self.mesa_var.get().split()[1])
        except:
            messagebox.showerror("Error", "Seleccione una mesa válida")
            return
        
        total = 0
        detalles = []
        
        for producto, cantidad in self.pedidos[mesa].items():
            if cantidad > 0:
                subtotal = cantidad * self.precios[producto]
                detalles.append(f"{producto:25} {cantidad:2} x ${self.precios[producto]:2} = ${subtotal:5.2f}")
                total += subtotal
        
        if not detalles:
            messagebox.showinfo("Info", f"Mesa {mesa} no tiene pedidos registrados")
            return
        
        # Crear ventana de cuenta
        cuenta_window = tk.Toplevel(self.root)
        cuenta_window.title(f"Cuenta Mesa {mesa}")
        cuenta_window.geometry("400x400")
        cuenta_window.configure(bg='#F5F5DC')  # Fondo beige también para la ventana emergente
        
        text_area = tk.Text(cuenta_window, wrap=tk.WORD, bg='#F5F5DC')
        text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_area.insert(tk.END, f"=== Cuenta Mesa {mesa} ===\n\n")
        for detalle in detalles:
            text_area.insert(tk.END, detalle + "\n")
        
        text_area.insert(tk.END, "\n" + "-" * 50 + "\n")
        text_area.insert(tk.END, f"{'TOTAL:':38} ${total:5.2f}\n")
        text_area.insert(tk.END, "=" * 50)
        
        text_area.config(state=tk.DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    app = RestauranteApp(root)
    root.mainloop()