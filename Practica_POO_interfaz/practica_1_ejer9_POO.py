import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class Cuenta:
    def __init__(self, numero, nombre, saldo):
        self._numero = numero
        self._nombre = nombre
        self._saldo = saldo
    
    @property
    def numero(self):
        return self._numero
    
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def saldo(self):
        return self._saldo
    
    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False
    
    def retirar(self, cantidad):
        if cantidad > 0 and cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False
    
    def consultar_datos(self):
        return f"Número: {self._numero}\nNombre: {self._nombre}\nSaldo: ${self._saldo:,.2f}"

class CuentaAhorros(Cuenta):
    def __init__(self, numero, nombre, saldo, fecha_vencimiento, interes_mensual):
        super().__init__(numero, nombre, saldo)
        self._fecha_vencimiento = datetime.strptime(fecha_vencimiento, "%Y-%m-%d").date()
        self._interes_mensual = interes_mensual
    
    @property
    def fecha_vencimiento(self):
        return self._fecha_vencimiento.strftime("%d/%m/%Y")
    
    @property
    def interes_mensual(self):
        return self._interes_mensual
    
    def depositar_intereses(self):
        interes = self._saldo * (self._interes_mensual / 100)
        self._saldo += interes
        return interes
    
    def retirar(self, cantidad):
        hoy = datetime.now().date()
        if hoy != self._fecha_vencimiento:
            return False, "Solo se puede retirar en la fecha de vencimiento"
        return super().retirar(cantidad), "Retiro exitoso"
    
    def consultar_datos(self):
        datos_base = super().consultar_datos()
        return f"{datos_base}\nTipo: Ahorros\nVencimiento: {self.fecha_vencimiento}\nInterés: {self._interes_mensual}% mensual"

class CuentaCheques(Cuenta):
    def __init__(self, numero, nombre, saldo, comision_chequera, comision_saldo_insuficiente):
        super().__init__(numero, nombre, saldo)
        self._comision_chequera = comision_chequera
        self._comision_saldo_insuficiente = comision_saldo_insuficiente
    
    @property
    def comision_chequera(self):
        return self._comision_chequera
    
    @property
    def comision_saldo_insuficiente(self):
        return self._comision_saldo_insuficiente
    
    def retirar(self, cantidad):
        if cantidad > self._saldo:
            self._saldo -= self._comision_saldo_insuficiente
            return False, "Saldo insuficiente - Comisión aplicada"
        return super().retirar(cantidad), "Retiro exitoso"
    
    def consultar_datos(self):
        datos_base = super().consultar_datos()
        return f"{datos_base}\nTipo: Cheques\nComisión chequera: ${self._comision_chequera:,.2f}\nComisión por saldo insuficiente: ${self._comision_saldo_insuficiente:,.2f}"

class BancoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Bancario")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        self.root.configure(bg='#f5f6fa')
        
        # Lista de cuentas
        self.cuentas = []
        
        # Variables de control
        self.tipo_cuenta = tk.StringVar(value="Ahorros")
        self.mostrar_detalles = tk.BooleanVar(value=True)
        
        # Estilos personalizados
        self.configurar_estilos()
        
        # Crear interfaz
        self.crear_interfaz()
    
    def configurar_estilos(self):
        style = ttk.Style()
        
        # Configurar tema
        style.theme_use('clam')
        
        # Configuraciones generales
        style.configure('.', background='#f5f6fa', font=('Helvetica', 10))
        style.configure('TFrame', background='#f5f6fa')
        style.configure('TLabel', background='#f5f6fa', foreground='#2f3640')
        style.configure('TButton', background='#40739e', foreground='white', 
                       borderwidth=1, focusthickness=3, focuscolor='none')
        style.map('TButton', background=[('active', '#487eb0')])
        style.configure('TRadiobutton', background='#f5f6fa', foreground='#2f3640')
        style.configure('TEntry', fieldbackground='white')
        style.configure('TLabelframe', background='#f5f6fa', bordercolor='#dcdde1', 
                        borderwidth=2, relief='groove')
        style.configure('TLabelframe.Label', background='#f5f6fa', foreground='#2f3640')
        
        # Estilo para el Treeview
        style.configure('Treeview', background='white', fieldbackground='white', 
                       foreground='#2f3640', rowheight=25)
        style.configure('Treeview.Heading', background='#40739e', foreground='white', 
                        font=('Helvetica', 10, 'bold'))
        style.map('Treeview', background=[('selected', '#487eb0')])
    
    def crear_interfaz(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        titulo_frame = ttk.Frame(main_frame)
        titulo_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(titulo_frame, text="Sistema Bancario", font=('Helvetica', 18, 'bold'), 
                 foreground='#40739e').pack()
        
        # Panel de control dividido
        panel_paned = ttk.PanedWindow(main_frame, orient=tk.HORIZONTAL)
        panel_paned.pack(fill=tk.BOTH, expand=True)
        
        # Panel izquierdo (formulario)
        form_frame = ttk.LabelFrame(panel_paned, text="Gestión de Cuentas", padding=15)
        panel_paned.add(form_frame, weight=1)
        
        # Panel derecho (visualización)
        display_frame = ttk.LabelFrame(panel_paned, text="Cuentas Registradas", padding=15)
        panel_paned.add(display_frame, weight=2)
        
        # --- FORMULARIO ---
        # Tipo de cuenta
        tipo_frame = ttk.LabelFrame(form_frame, text="Tipo de Cuenta", padding=10)
        tipo_frame.pack(fill=tk.X, pady=5)
        
        ttk.Radiobutton(tipo_frame, text="Cuenta de Ahorros", variable=self.tipo_cuenta, 
                       value="Ahorros", command=self.actualizar_campos).pack(anchor='w', pady=2)
        ttk.Radiobutton(tipo_frame, text="Cuenta de Cheques", variable=self.tipo_cuenta, 
                       value="Cheques", command=self.actualizar_campos).pack(anchor='w', pady=2)
        
        # Datos básicos
        datos_frame = ttk.LabelFrame(form_frame, text="Datos Básicos", padding=10)
        datos_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(datos_frame, text="Número de cuenta:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.numero_entry = ttk.Entry(datos_frame)
        self.numero_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(datos_frame, text="Nombre del cliente:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.nombre_entry = ttk.Entry(datos_frame)
        self.nombre_entry.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Label(datos_frame, text="Saldo inicial:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.saldo_entry = ttk.Entry(datos_frame)
        self.saldo_entry.grid(row=2, column=1, padx=5, pady=5, sticky='ew')
        
        # Datos específicos
        self.especifico_frame = ttk.LabelFrame(form_frame, text="Datos Específicos", padding=10)
        self.especifico_frame.pack(fill=tk.X, pady=5)
        
        # Frame para operaciones
        operaciones_frame = ttk.LabelFrame(form_frame, text="Operaciones", padding=10)
        operaciones_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(operaciones_frame, text="Cantidad:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.cantidad_entry = ttk.Entry(operaciones_frame)
        self.cantidad_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
        
        btn_operaciones = ttk.Frame(operaciones_frame)
        btn_operaciones.grid(row=1, column=0, columnspan=2, pady=5)
        
        ttk.Button(btn_operaciones, text="Depositar", command=self.depositar).pack(side='left', padx=5)
        ttk.Button(btn_operaciones, text="Retirar", command=self.retirar).pack(side='left', padx=5)
        
        # Botones principales
        btn_frame = ttk.Frame(form_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(btn_frame, text="Agregar Cuenta", command=self.agregar_cuenta).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Limpiar", command=self.limpiar_campos).pack(side='left', padx=5)
        
        # --- VISUALIZACIÓN ---
        # Treeview para mostrar cuentas
        self.tree = ttk.Treeview(display_frame, columns=('numero', 'nombre', 'saldo', 'tipo'), 
                                selectmode='browse', height=15)
        
        # Configurar columnas
        self.tree.heading('#0', text='ID')
        self.tree.column('#0', width=50, stretch=tk.NO)
        
        self.tree.heading('numero', text='Número')
        self.tree.column('numero', width=100, anchor='center')
        
        self.tree.heading('nombre', text='Nombre')
        self.tree.column('nombre', width=200)
        
        self.tree.heading('saldo', text='Saldo')
        self.tree.column('saldo', width=100, anchor='e')
        
        self.tree.heading('tipo', text='Tipo')
        self.tree.column('tipo', width=100, anchor='center')
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(display_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar
        self.tree.pack(side='left', fill=tk.BOTH, expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Frame para detalles
        detalles_frame = ttk.LabelFrame(display_frame, text="Detalles de la Cuenta", padding=10)
        detalles_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        self.detalles_text = tk.Text(detalles_frame, wrap=tk.WORD, height=8, 
                                   font=('Helvetica', 10), padx=10, pady=10)
        self.detalles_text.pack(fill=tk.BOTH, expand=True)
        
        # Configurar evento de selección
        self.tree.bind('<<TreeviewSelect>>', self.mostrar_detalles_cuenta)
        
        # Inicializar campos
        self.actualizar_campos()
    
    def actualizar_campos(self):
        # Limpiar frame específico
        for widget in self.especifico_frame.winfo_children():
            widget.destroy()
        
        if self.tipo_cuenta.get() == "Ahorros":
            ttk.Label(self.especifico_frame, text="Fecha vencimiento (YYYY-MM-DD):").grid(row=0, column=0, padx=5, pady=5, sticky='w')
            self.fecha_entry = ttk.Entry(self.especifico_frame)
            self.fecha_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
            
            ttk.Label(self.especifico_frame, text="Interés mensual (%):").grid(row=1, column=0, padx=5, pady=5, sticky='w')
            self.interes_entry = ttk.Entry(self.especifico_frame)
            self.interes_entry.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        else:
            ttk.Label(self.especifico_frame, text="Comisión chequera:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
            self.comision_chequera_entry = ttk.Entry(self.especifico_frame)
            self.comision_chequera_entry.grid(row=0, column=1, padx=5, pady=5, sticky='ew')
            
            ttk.Label(self.especifico_frame, text="Comisión saldo insuficiente:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
            self.comision_saldo_entry = ttk.Entry(self.especifico_frame)
            self.comision_saldo_entry.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
    
    def agregar_cuenta(self):
        try:
            numero = int(self.numero_entry.get())
            nombre = self.nombre_entry.get().strip()
            saldo = float(self.saldo_entry.get())
            
            if not nombre:
                raise ValueError("El nombre no puede estar vacío")
            
            if self.tipo_cuenta.get() == "Ahorros":
                fecha = self.fecha_entry.get()
                interes = float(self.interes_entry.get())
                cuenta = CuentaAhorros(numero, nombre, saldo, fecha, interes)
            else:
                comision_chequera = float(self.comision_chequera_entry.get())
                comision_saldo = float(self.comision_saldo_entry.get())
                cuenta = CuentaCheques(numero, nombre, saldo, comision_chequera, comision_saldo)
            
            self.cuentas.append(cuenta)
            self.actualizar_lista_cuentas()
            messagebox.showinfo("Éxito", "Cuenta agregada correctamente")
            self.limpiar_campos()
            
        except ValueError as e:
            messagebox.showerror("Error", f"Datos inválidos: {str(e)}")
    
    def actualizar_lista_cuentas(self):
        self.tree.delete(*self.tree.get_children())
        for idx, cuenta in enumerate(self.cuentas, start=1):
            tipo = "Ahorros" if isinstance(cuenta, CuentaAhorros) else "Cheques"
            self.tree.insert('', 'end', iid=idx, text=str(idx), 
                            values=(cuenta.numero, cuenta.nombre, f"${cuenta.saldo:,.2f}", tipo))
    
    def mostrar_detalles_cuenta(self, event):
        selected = self.tree.focus()
        if not selected:
            return
        
        idx = int(selected) - 1
        if 0 <= idx < len(self.cuentas):
            cuenta = self.cuentas[idx]
            self.detalles_text.config(state=tk.NORMAL)
            self.detalles_text.delete(1.0, tk.END)
            self.detalles_text.insert(tk.END, cuenta.consultar_datos())
            self.detalles_text.config(state=tk.DISABLED)
    
    def depositar(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Advertencia", "Seleccione una cuenta primero")
            return
        
        try:
            cantidad = float(self.cantidad_entry.get())
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser positiva")
            
            idx = int(selected) - 1
            cuenta = self.cuentas[idx]
            if cuenta.depositar(cantidad):
                self.actualizar_lista_cuentas()
                self.mostrar_detalles_cuenta(None)
                messagebox.showinfo("Éxito", f"Depósito de ${cantidad:,.2f} realizado")
            else:
                messagebox.showerror("Error", "No se pudo realizar el depósito")
            
            self.cantidad_entry.delete(0, tk.END)
            
        except ValueError as e:
            messagebox.showerror("Error", f"Dato inválido: {str(e)}")
    
    def retirar(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("Advertencia", "Seleccione una cuenta primero")
            return
        
        try:
            cantidad = float(self.cantidad_entry.get())
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser positiva")
            
            idx = int(selected) - 1
            cuenta = self.cuentas[idx]
            
            if isinstance(cuenta, CuentaAhorros):
                resultado, mensaje = cuenta.retirar(cantidad)
            else:
                resultado, mensaje = cuenta.retirar(cantidad)
            
            if resultado:
                self.actualizar_lista_cuentas()
                self.mostrar_detalles_cuenta(None)
                messagebox.showinfo("Éxito", f"Retiro de ${cantidad:,.2f} realizado\n{mensaje}")
            else:
                self.actualizar_lista_cuentas()
                self.mostrar_detalles_cuenta(None)
                messagebox.showwarning("Advertencia", f"No se pudo realizar el retiro\n{mensaje}")
            
            self.cantidad_entry.delete(0, tk.END)
            
        except ValueError as e:
            messagebox.showerror("Error", f"Dato inválido: {str(e)}")
    
    def limpiar_campos(self):
        self.numero_entry.delete(0, tk.END)
        self.nombre_entry.delete(0, tk.END)
        self.saldo_entry.delete(0, tk.END)
        self.cantidad_entry.delete(0, tk.END)
        
        if self.tipo_cuenta.get() == "Ahorros":
            self.fecha_entry.delete(0, tk.END)
            self.interes_entry.delete(0, tk.END)
        else:
            self.comision_chequera_entry.delete(0, tk.END)
            self.comision_saldo_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = BancoApp(root)
    root.mainloop()