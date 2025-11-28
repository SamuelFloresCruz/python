import tkinter as tk
from tkinter import ttk, messagebox

class Persona:
    def __init__(self, nombre, domicilio):
        self._nombre = nombre
        self._domicilio = domicilio
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, valor):
        self._nombre = valor
    
    @property
    def domicilio(self):
        return self._domicilio
    
    @domicilio.setter
    def domicilio(self, valor):
        self._domicilio = valor
    
    def mostrar_info(self):
        return f"Nombre: {self._nombre}\nDomicilio: {self._domicilio}"

class Cliente(Persona):
    def __init__(self, nombre, domicilio, limite_credito):
        super().__init__(nombre, domicilio)
        self._limite_credito = limite_credito
    
    @property
    def limite_credito(self):
        return self._limite_credito
    
    @limite_credito.setter
    def limite_credito(self, valor):
        self._limite_credito = valor
    
    def mostrar_info(self):
        return f"{super().mostrar_info()}\nLímite de crédito: ${self._limite_credito:,.2f}"

class Empleado(Persona):
    def __init__(self, nombre, domicilio, salario):
        super().__init__(nombre, domicilio)
        self._salario = salario
    
    @property
    def salario(self):
        return self._salario
    
    @salario.setter
    def salario(self, valor):
        self._salario = valor
    
    def mostrar_info(self):
        return f"{super().mostrar_info()}\nSalario: ${self._salario:,.2f}"

class EmpresaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Personas")
        self.root.geometry("500x500")
        self.root.resizable(False, False)
        
        # Listas para almacenar personas
        self.clientes = []
        self.empleados = []
        
        # Variables de control
        self.tipo_persona = tk.StringVar(value="Cliente")
        self.limite_credito = tk.StringVar()
        self.salario = tk.StringVar()
        
        # Inicializar widgets específicos
        self.limite_label = None
        self.limite_entry = None
        self.salario_label = None
        self.salario_entry = None
        
        # Crear interfaz
        self.crear_interfaz()
    
    def crear_interfaz(self):
        # Configurar estilo
        style = ttk.Style()
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('Title.TLabel', font=('Arial', 14, 'bold'), background='#f0f0f0')
        style.configure('TButton', background='#d9d9d9')
        style.configure('TRadiobutton', background='#f0f0f0')
        
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        ttk.Label(main_frame, text="Gestión de Personas", style='Title.TLabel').pack(pady=10)
        
        # Frame de selección de tipo
        tipo_frame = ttk.LabelFrame(main_frame, text="Tipo de persona", padding=10)
        tipo_frame.pack(fill=tk.X, pady=5)
        
        ttk.Radiobutton(tipo_frame, text="Cliente", variable=self.tipo_persona, 
                       value="Cliente", command=self.actualizar_campos).pack(anchor='w')
        ttk.Radiobutton(tipo_frame, text="Empleado", variable=self.tipo_persona, 
                       value="Empleado", command=self.actualizar_campos).pack(anchor='w')
        
        # Frame de datos
        data_frame = ttk.LabelFrame(main_frame, text="Datos personales", padding=10)
        data_frame.pack(fill=tk.X, pady=5)
        
        # Nombre
        ttk.Label(data_frame, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.nombre_entry = ttk.Entry(data_frame)
        self.nombre_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Domicilio
        ttk.Label(data_frame, text="Domicilio:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.domicilio_entry = ttk.Entry(data_frame)
        self.domicilio_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Frame de datos específicos
        self.especifico_frame = ttk.LabelFrame(main_frame, text="Datos específicos", padding=10)
        self.especifico_frame.pack(fill=tk.X, pady=5)
        
        # Botones
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(btn_frame, text="Agregar", command=self.agregar_persona).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Mostrar", command=self.mostrar_personas).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Salir", command=self.root.quit).pack(side=tk.RIGHT, padx=5)
        
        # Área de información
        self.info_text = tk.Text(main_frame, height=10, width=50, state=tk.DISABLED)
        self.info_text.pack(pady=10)
        
        # Inicializar campos
        self.actualizar_campos()
    
    def actualizar_campos(self):
        # Limpiar frame específico
        for widget in self.especifico_frame.winfo_children():
            widget.destroy()
        
        if self.tipo_persona.get() == "Cliente":
            self.limite_label = ttk.Label(self.especifico_frame, text="Límite de crédito:")
            self.limite_label.grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
            
            self.limite_entry = ttk.Entry(self.especifico_frame, textvariable=self.limite_credito)
            self.limite_entry.grid(row=0, column=1, padx=5, pady=5)
            self.salario.set("")
        else:
            self.salario_label = ttk.Label(self.especifico_frame, text="Salario:")
            self.salario_label.grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
            
            self.salario_entry = ttk.Entry(self.especifico_frame, textvariable=self.salario)
            self.salario_entry.grid(row=0, column=1, padx=5, pady=5)
            self.limite_credito.set("")
    
    def agregar_persona(self):
        try:
            nombre = self.nombre_entry.get().strip()
            domicilio = self.domicilio_entry.get().strip()
            
            if not nombre or not domicilio:
                raise ValueError("Nombre y domicilio son obligatorios")
            
            if self.tipo_persona.get() == "Cliente":
                if not self.limite_credito.get():
                    raise ValueError("Ingrese el límite de crédito")
                limite = float(self.limite_credito.get())
                cliente = Cliente(nombre, domicilio, limite)
                self.clientes.append(cliente)
                messagebox.showinfo("Éxito", "Cliente agregado correctamente")
            else:
                if not self.salario.get():
                    raise ValueError("Ingrese el salario")
                salario = float(self.salario.get())
                empleado = Empleado(nombre, domicilio, salario)
                self.empleados.append(empleado)
                messagebox.showinfo("Éxito", "Empleado agregado correctamente")
            
            self.limpiar_campos()
            
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")
    
    def mostrar_personas(self):
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete(1.0, tk.END)
        
        self.info_text.insert(tk.END, "=== CLIENTES ===\n\n")
        for cliente in self.clientes:
            self.info_text.insert(tk.END, cliente.mostrar_info() + "\n\n")
        
        self.info_text.insert(tk.END, "=== EMPLEADOS ===\n\n")
        for empleado in self.empleados:
            self.info_text.insert(tk.END, empleado.mostrar_info() + "\n\n")
        
        if not self.clientes and not self.empleados:
            self.info_text.insert(tk.END, "No hay personas registradas")
        
        self.info_text.config(state=tk.DISABLED)
    
    def limpiar_campos(self):
        self.nombre_entry.delete(0, tk.END)
        self.domicilio_entry.delete(0, tk.END)
        self.limite_credito.set("")
        self.salario.set("")


if __name__ == "__main__":
    root = tk.Tk()
    app = EmpresaApp(root)
    root.mainloop()