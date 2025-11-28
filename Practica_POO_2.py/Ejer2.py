import tkinter as tk
from tkinter import messagebox, ttk

class Empleado:
    def __init__(self, id_empleado=0, nombre="", puesto="", salario=0.0):
        self._id_empleado = id_empleado
        self._nombre = nombre
        self._puesto = puesto
        self._salario = salario
    
    @property
    def id_empleado(self):
        return self._id_empleado
    
    @id_empleado.setter
    def id_empleado(self, value):
        self._id_empleado = value
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, value):
        self._nombre = value
    
    @property
    def puesto(self):
        return self._puesto
    
    @puesto.setter
    def puesto(self, value):
        self._puesto = value
    
    @property
    def salario(self):
        return self._salario
    
    @salario.setter
    def salario(self, value):
        self._salario = value

class Departamento:
    def __init__(self, id_depto=0, nombre="", jefe=""):
        self._id_depto = id_depto
        self._nombre = nombre
        self._jefe = jefe
        self._empleados = []  # Relación de composición
    
    @property
    def id_depto(self):
        return self._id_depto
    
    @id_depto.setter
    def id_depto(self, value):
        self._id_depto = value
    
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
    
    @property
    def empleados(self):
        return self._empleados
    
    def agregar_empleado(self, empleado):
        self._empleados.append(empleado)
    
    def __iter__(self):
        return iter(self._empleados)

class DepartamentoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestión de Departamentos y Empleados")
        self.departamento_actual = None
        self.departamentos = []
        
        # Configurar color de fondo
        self.root.configure(bg='beige')
        
        # Frame principal
        self.main_frame = tk.Frame(root, padx=10, pady=10, bg='beige')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # GroupBox para datos del departamento
        self.gb_departamento = tk.LabelFrame(
            self.main_frame, 
            text="Datos del Departamento", 
            padx=5, 
            pady=5,
            bg='beige',
            relief=tk.GROOVE,
            bd=2
        )
        self.gb_departamento.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos del departamento
        tk.Label(self.gb_departamento, text="ID:", bg='beige').grid(row=0, column=0, sticky=tk.W, pady=1)
        self.txt_id_depto = tk.Entry(self.gb_departamento, width=10)
        self.txt_id_depto.grid(row=0, column=1, sticky=tk.W, padx=5, pady=1)
        
        tk.Label(self.gb_departamento, text="Nombre:", bg='beige').grid(row=1, column=0, sticky=tk.W, pady=1)
        self.txt_nombre_depto = tk.Entry(self.gb_departamento, width=30)
        self.txt_nombre_depto.grid(row=1, column=1, sticky=tk.W, padx=5, pady=1)
        
        tk.Label(self.gb_departamento, text="Jefe:", bg='beige').grid(row=2, column=0, sticky=tk.W, pady=1)
        self.txt_jefe_depto = tk.Entry(self.gb_departamento, width=30)
        self.txt_jefe_depto.grid(row=2, column=1, sticky=tk.W, padx=5, pady=1)
        
        self.btn_guardar_depto = tk.Button(
            self.gb_departamento, 
            text="Guardar Departamento", 
            command=self.guardar_departamento,
            bg='#f0f0f0'
        )
        self.btn_guardar_depto.grid(row=3, column=1, sticky=tk.E, pady=3)
        
        # GroupBox para empleados
        self.gb_empleados = tk.LabelFrame(
            self.main_frame, 
            text="Empleados del Departamento", 
            padx=5, 
            pady=5,
            bg='beige',
            relief=tk.GROOVE,
            bd=2
        )
        self.gb_empleados.pack(fill=tk.X, padx=5, pady=5)
        
        # Campos de empleados
        tk.Label(self.gb_empleados, text="ID Empleado:", bg='beige').grid(row=0, column=0, sticky=tk.W, pady=1)
        self.txt_id_empleado = tk.Entry(self.gb_empleados, width=10)
        self.txt_id_empleado.grid(row=0, column=1, sticky=tk.W, padx=5, pady=1)
        
        tk.Label(self.gb_empleados, text="Nombre:", bg='beige').grid(row=1, column=0, sticky=tk.W, pady=1)
        self.txt_nombre_empleado = tk.Entry(self.gb_empleados, width=30)
        self.txt_nombre_empleado.grid(row=1, column=1, sticky=tk.W, padx=5, pady=1)
        
        tk.Label(self.gb_empleados, text="Puesto:", bg='beige').grid(row=2, column=0, sticky=tk.W, pady=1)
        self.txt_puesto = tk.Entry(self.gb_empleados, width=30)
        self.txt_puesto.grid(row=2, column=1, sticky=tk.W, padx=5, pady=1)
        
        tk.Label(self.gb_empleados, text="Salario:", bg='beige').grid(row=3, column=0, sticky=tk.W, pady=1)
        self.txt_salario = tk.Entry(self.gb_empleados, width=15)
        self.txt_salario.grid(row=3, column=1, sticky=tk.W, padx=5, pady=1)
        
        self.btn_agregar_empleado = tk.Button(
            self.gb_empleados, 
            text="Agregar Empleado", 
            command=self.agregar_empleado,
            bg='#f0f0f0'
        )
        self.btn_agregar_empleado.grid(row=4, column=1, sticky=tk.E, pady=3)
        
        # Tabla para mostrar empleados
        style = ttk.Style()
        style.configure("Treeview", background="white", fieldbackground="white", foreground="black")
        style.map("Treeview", background=[('selected', '#0078d7')], foreground=[('selected', 'white')])
        
        self.tree = ttk.Treeview(
            self.main_frame, 
            columns=("ID", "Nombre", "Puesto", "Salario"), 
            show="headings"
        )
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Puesto", text="Puesto")
        self.tree.heading("Salario", text="Salario")
        self.tree.column("ID", width=50, anchor=tk.CENTER)
        self.tree.column("Nombre", width=150, anchor=tk.CENTER)
        self.tree.column("Puesto", width=120, anchor=tk.CENTER)
        self.tree.column("Salario", width=80, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Lista de departamentos
        self.lbl_departamentos = tk.Label(self.main_frame, text="Departamentos:", bg='beige')
        self.lbl_departamentos.pack(anchor=tk.W, padx=5)
        
        self.lista_departamentos = tk.Listbox(self.main_frame, height=4, width=50)
        self.lista_departamentos.pack(fill=tk.X, padx=5, pady=2)
        self.lista_departamentos.bind('<<ListboxSelect>>', self.seleccionar_departamento)
        
        # Cargar algunos datos de ejemplo
        self.cargar_datos_ejemplo()
    
    def cargar_datos_ejemplo(self):
      
        depto1 = Departamento(1, "Ventas", "Juan Pérez")
        depto1.agregar_empleado(Empleado(101, "Ana Gómez", "Vendedor", 12000))
        depto1.agregar_empleado(Empleado(102, "Luis Ramírez", "Gerente Ventas", 25000))
        
        depto2 = Departamento(2, "TI", "Carlos Sánchez")
        depto2.agregar_empleado(Empleado(201, "María López", "Desarrollador", 18000))
        
        self.departamentos.append(depto1)
        self.departamentos.append(depto2)
       
        
        # Actualizar lista
        self.actualizar_lista_departamentos()
    
    def guardar_departamento(self):
        try:
            id_depto = int(self.txt_id_depto.get())
            nombre = self.txt_nombre_depto.get()
            jefe = self.txt_jefe_depto.get()
            
            if not nombre or not jefe:
                messagebox.showerror("Error", "Nombre y jefe son campos obligatorios")
                return
                
            # Verificar si es un departamento nuevo o existente
            depto_existente = next((d for d in self.departamentos if d.id_depto == id_depto), None)
            
            if depto_existente:
                # Actualizar departamento existente
                depto_existente.nombre = nombre
                depto_existente.jefe = jefe
                messagebox.showinfo("Éxito", "Departamento actualizado correctamente")
            else:
                # Crear nuevo departamento
                nuevo_depto = Departamento(id_depto, nombre, jefe)
                self.departamentos.append(nuevo_depto)
                messagebox.showinfo("Éxito", "Departamento creado correctamente")
            
            self.actualizar_lista_departamentos()
            self.limpiar_campos_departamento()
            
        except ValueError:
            messagebox.showerror("Error", "ID debe ser un número entero")
    
    def agregar_empleado(self):
        if not self.departamento_actual:
            messagebox.showerror("Error", "Primero seleccione o cree un departamento")
            return
            
        try:
            id_emp = int(self.txt_id_empleado.get())
            nombre = self.txt_nombre_empleado.get()
            puesto = self.txt_puesto.get()
            salario = float(self.txt_salario.get())
            
            if not nombre or not puesto:
                messagebox.showerror("Error", "Nombre y puesto son campos obligatorios")
                return
                
            nuevo_empleado = Empleado(id_emp, nombre, puesto, salario)
            self.departamento_actual.agregar_empleado(nuevo_empleado)
            
            self.actualizar_tabla_empleados()
            self.limpiar_campos_empleado()
            messagebox.showinfo("Éxito", "Empleado agregado correctamente")
            
        except ValueError:
            messagebox.showerror("Error", "ID y salario deben ser valores numéricos")
    
    def seleccionar_departamento(self, event):
        seleccion = self.lista_departamentos.curselection()
        if seleccion:
            index = seleccion[0]
            self.departamento_actual = self.departamentos[index]
            
            # Mostrar datos del departamento
            self.txt_id_depto.delete(0, tk.END)
            self.txt_id_depto.insert(0, str(self.departamento_actual.id_depto))
            self.txt_nombre_depto.delete(0, tk.END)
            self.txt_nombre_depto.insert(0, self.departamento_actual.nombre)
            self.txt_jefe_depto.delete(0, tk.END)
            self.txt_jefe_depto.insert(0, self.departamento_actual.jefe)
            
            # Actualizar tabla de empleados
            self.actualizar_tabla_empleados()
    
    def actualizar_lista_departamentos(self):
        self.lista_departamentos.delete(0, tk.END)
        for depto in sorted(self.departamentos, key=lambda x: x.id_depto):
            self.lista_departamentos.insert(tk.END, f"{depto.id_depto} - {depto.nombre} (Jefe: {depto.jefe})")
    
    def actualizar_tabla_empleados(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if self.departamento_actual:
            # Ordenar empleados por ID
            empleados_ordenados = sorted(self.departamento_actual.empleados, key=lambda x: x.id_empleado)
            
            # Agregar empleados a la tabla
            for emp in empleados_ordenados:
                self.tree.insert("", tk.END, values=(
                    emp.id_empleado,
                    emp.nombre,
                    emp.puesto,
                    f"${emp.salario:,.2f}"
                ))
    
    def limpiar_campos_departamento(self):
        self.txt_id_depto.delete(0, tk.END)
        self.txt_nombre_depto.delete(0, tk.END)
        self.txt_jefe_depto.delete(0, tk.END)
        self.departamento_actual = None
        self.actualizar_tabla_empleados()
    
    def limpiar_campos_empleado(self):
        self.txt_id_empleado.delete(0, tk.END)
        self.txt_nombre_empleado.delete(0, tk.END)
        self.txt_puesto.delete(0, tk.END)
        self.txt_salario.delete(0, tk.END)
        

if __name__ == "__main__":
    root = tk.Tk()
    app = DepartamentoApp(root)
    root.geometry("700x600")
    root.mainloop()