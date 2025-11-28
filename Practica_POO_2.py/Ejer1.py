import tkinter as tk
from tkinter import messagebox, ttk

class Departamento:
    def __init__(self, numero=0, nombre="", jefe=""):
        self._numero = numero
        self._nombre = nombre
        self._jefe = jefe
    
    @property
    def numero(self):
        return self._numero
    
    @numero.setter
    def numero(self, value):
        self._numero = value
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        self._nombre = value
    
    @property
    def jefe(self):
        return self._jefe
    
    @jefe.setter
    def jefe(self, value):
        self._jefe = value

class Empresa:
    def __init__(self, rfc="", razon_social="", gerente=""):
        self._rfc = rfc
        self._razon_social = razon_social
        self._gerente = gerente
        self._departamentos = []
    
    @property
    def rfc(self):
        return self._rfc
    
    @rfc.setter
    def rfc(self, value):
        self._rfc = value
    
    @property
    def razon_social(self):
        return self._razon_social
    
    @razon_social.setter
    def razon_social(self, value):
        self._razon_social = value
    
    @property
    def gerente(self):
        return self._gerente
    
    @gerente.setter
    def gerente(self, value):
        self._gerente = value
    
    @property
    def departamentos(self):
        return self._departamentos
    
    def insertar_departamento(self, departamento):
        self._departamentos.append(departamento)
    
    def __iter__(self):
        return iter(self._departamentos)

class EmpresaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Empresa")
        self.mi_empresa = Empresa()
        
        # Configurar color de fondo beige
        self.root.configure(bg='beige')
        
        # Frame principal
        self.main_frame = tk.Frame(root, padx=10, pady=10, bg='beige')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # GroupBox para datos de la empresa
        self.gb_empresa = tk.LabelFrame(
            self.main_frame, 
            text="Datos de la empresa", 
            padx=5, 
            pady=5,
            bg='beige',
            relief=tk.GROOVE,
            bd=2
        )
        self.gb_empresa.pack(fill=tk.X, padx=5, pady=5)
        
        # Configurar grid para alinear campos y botones
        self.gb_empresa.grid_columnconfigure(1, weight=1)
        
        # Campos de la empresa (tamaño reducido)
        tk.Label(
            self.gb_empresa, 
            text="RFC:", 
            bg='beige'
        ).grid(row=0, column=0, sticky=tk.W, pady=1)
        self.txt_rfc = tk.Entry(self.gb_empresa, width=20)  # Tamaño reducido
        self.txt_rfc.grid(row=0, column=1, sticky=tk.EW, padx=5, pady=1)
        
        tk.Label(
            self.gb_empresa, 
            text="Razón social:", 
            bg='beige'
        ).grid(row=1, column=0, sticky=tk.W, pady=1)
        self.txt_razon_social = tk.Entry(self.gb_empresa, width=20)  # Tamaño reducido
        self.txt_razon_social.grid(row=1, column=1, sticky=tk.EW, padx=5, pady=1)
        
        tk.Label(
            self.gb_empresa, 
            text="Gerente:", 
            bg='beige'
        ).grid(row=2, column=0, sticky=tk.W, pady=1)
        self.txt_gerente = tk.Entry(self.gb_empresa, width=20)  # Tamaño reducido
        self.txt_gerente.grid(row=2, column=1, sticky=tk.EW, padx=5, pady=1)
        
        # Frame para botón a la derecha
        self.btn_frame_empresa = tk.Frame(self.gb_empresa, bg='beige')
        self.btn_frame_empresa.grid(row=3, column=1, sticky=tk.E, pady=3)
        
        self.btn_guardar_empresa = tk.Button(
            self.btn_frame_empresa, 
            text="Capturar", 
            command=self.guardar_empresa,
            bg='#f0f0f0',
            activebackground='#d9d9d9'
        )
        self.btn_guardar_empresa.pack()
        
        # GroupBox para departamentos
        self.gb_departamentos = tk.LabelFrame(
            self.main_frame, 
            text="Departamentos", 
            padx=5, 
            pady=5,
            bg='beige',
            relief=tk.GROOVE,
            bd=2
        )
        self.gb_departamentos.pack(fill=tk.X, padx=5, pady=5)
        
        # Configurar grid para alinear campos y botones
        self.gb_departamentos.grid_columnconfigure(1, weight=1)
        
        # Campos de departamentos (tamaño reducido)
        tk.Label(
            self.gb_departamentos, 
            text="Núm.:", 
            bg='beige'
        ).grid(row=0, column=0, sticky=tk.W, pady=1)
        self.txt_numero = tk.Entry(self.gb_departamentos, width=10)  # Tamaño reducido
        self.txt_numero.grid(row=0, column=1, sticky=tk.EW, padx=5, pady=1)
        
        tk.Label(
            self.gb_departamentos, 
            text="Nombre:", 
            bg='beige'
        ).grid(row=1, column=0, sticky=tk.W, pady=1)
        self.txt_nombre_depto = tk.Entry(self.gb_departamentos, width=20)  # Tamaño reducido
        self.txt_nombre_depto.grid(row=1, column=1, sticky=tk.EW, padx=5, pady=1)
        
        tk.Label(
            self.gb_departamentos, 
            text="Jefe:", 
            bg='beige'
        ).grid(row=2, column=0, sticky=tk.W, pady=1)
        self.txt_jefe = tk.Entry(self.gb_departamentos, width=20)  # Tamaño reducido
        self.txt_jefe.grid(row=2, column=1, sticky=tk.EW, padx=5, pady=1)
        
        # Frame para botón a la derecha
        self.btn_frame_depto = tk.Frame(self.gb_departamentos, bg='beige')
        self.btn_frame_depto.grid(row=3, column=1, sticky=tk.E, pady=3)
        
        self.btn_insertar = tk.Button(
            self.btn_frame_depto, 
            text="Insertar", 
            command=self.insertar_departamento,
            bg='#f0f0f0',
            activebackground='#d9d9d9'
        )
        self.btn_insertar.pack()
        
        # Configurar estilo para la tabla
        style = ttk.Style()
        
        # Estilo normal (fondo blanco)
        style.configure("Treeview",
            background="white",
            fieldbackground="white",
            foreground="black",
            rowheight=25,
            font=('Arial', 10) )
        
        # Estilo para encabezados
        style.configure("Treeview.Heading",
            background="#e6e6c8",
            foreground="black",
            font=('Arial', 10, 'bold'))
        
        # Estilo para items seleccionados (fondo azul)
        style.map("Treeview",
            background=[('selected', '#0078d7')],
            foreground=[('selected', 'white')])
        
        # Crear tabla
        self.tree = ttk.Treeview(
            self.main_frame, 
            columns=("Numero", "Nombre", "Jefe"), 
            show="headings",
            style="Treeview"
        )
        self.tree.heading("Numero", text="Número")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Jefe", text="Jefe")
        self.tree.column("Numero", width=80, anchor=tk.CENTER)
        self.tree.column("Nombre", width=150, anchor=tk.CENTER)
        self.tree.column("Jefe", width=150, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    
    def guardar_empresa(self):
        if not self.txt_rfc.get() or not self.txt_razon_social.get() or not self.txt_gerente.get():
            messagebox.showerror("Error", "Todos los campos de la empresa son obligatorios")
            return
        
        self.mi_empresa.rfc = self.txt_rfc.get()
        self.mi_empresa.razon_social = self.txt_razon_social.get()
        self.mi_empresa.gerente = self.txt_gerente.get()
        messagebox.showinfo("Éxito", "Datos de la empresa guardados correctamente")
    
    def insertar_departamento(self):
        if not self.mi_empresa.rfc:
            messagebox.showerror("Error", "Primero debe capturar los datos de la empresa")
            return
            
        try:
            numero = int(self.txt_numero.get())
            nombre = self.txt_nombre_depto.get()
            jefe = self.txt_jefe.get()
            
            if not nombre or not jefe:
                messagebox.showerror("Error", "Todos los campos del departamento son obligatorios")
                return
                
            nuevo_depto = Departamento(numero, nombre, jefe)
            self.mi_empresa.insertar_departamento(nuevo_depto)
            
            # Limpiar campos
            for widget in self.gb_departamentos.winfo_children():
                if isinstance(widget, tk.Entry):
                    widget.delete(0, tk.END)
            
            self.actualizar_tabla()
            messagebox.showinfo("Éxito", "Departamento insertado correctamente")
        except ValueError:
            messagebox.showerror("Error", "El número de departamento debe ser un valor numérico")
    
    def actualizar_tabla(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Ordenar departamentos por número
        departamentos_ordenados = sorted(self.mi_empresa.departamentos, key=lambda x: x.numero)
        
        # Agregar departamentos a la tabla
        for depto in departamentos_ordenados:
            self.tree.insert("", tk.END, values=(depto.numero, depto.nombre, depto.jefe))

if __name__ == "__main__":
    root = tk.Tk()
    app = EmpresaApp(root)
    root.geometry("600x500")
    root.mainloop()