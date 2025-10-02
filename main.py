import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

APP  = "Escuela de Artes"
AUTOR = "Johan Stiven Perez Ortiz"
CONTRASEÑA = "123"
#Decidi no crear una clase para esto y hacer como el video guia solo ponerlo en diccionario.
TARIFAS = {
    "Dibujo": 70000,
    "Pintura": 85000,
    "Escritura": 100000,
    "Fotografia": 90000,
    "Grabado": 75000
}

#Con esta clase hago la validación de que la contraseña ingresada este bien
#tambien pongo un limite de 3 intentos fallidos tras los cuales se cierra el programa
class Login(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Acceso")
        self.geometry("320x160")
        self.resizable(False, False)
        #aqui pongo el titulo, el tamaño de la ventana y bloqueo la opcion de agrandarla

        m = ttk.Frame(self, padding=12)
        m.pack(fill="both", expand=True)

        ttk.Label(m, text=f"Aplicación: {APP}", font=("Segoe UI", 11, "bold")).pack(anchor="w")
        ttk.Label(m, text=f"Autor: {AUTOR}", font=("Segoe UI", 9, "italic")).pack(anchor="w")
        ttk.Label(m, text="Contraseña:").pack(anchor="w", pady=(8, 0))
        #aqui guardamos la contraseña y la ocultamos a la vista cuando digiten
        self.v = tk.StringVar()
        self.e = ttk.Entry(m, textvariable=self.v, show="*")
        self.e.pack(fill="x", pady=6)
        self.e.focus_set()
        #aqui al darle a ingresar llamamos la funcion validar acceso para ver si la contraseña es correcta
        ttk.Button(m, text="Ingresar", command=self.validar_acceso).pack()
        self.bind("<Return>", lambda _: self.validar_acceso())
        #aqui ponemos el numero de intentos que vamos a permitir y luego se cerrara el programa
        self.intentos = 3
    def validar_acceso(self):
        if self.v.get() == CONTRASEÑA:
            self.destroy()
            gestor = GestionParticipantes()
            Formulario(gestor).mainloop()
        else:
            self.intentos -= 1 #vamos mermando intentos
            if self.intentos > 0:
                messagebox.showerror(
                    "Acceso denegado",
                    f"Contraseña incorrecta.\nTe quedan {self.intentos} intento(s)."
                )
                self.v.set("")
            else:
                messagebox.showerror(
                    "Acceso bloqueado",
                    "Has superado el número máximo de intentos.\nEl programa se cerrará."
                )
                self.destroy() #cerramos el programa cuando ya se hacen los 3 intentos

#creamos la clase que pide la guia en donde guardamos los datos de los participantes
#junto a esto aqui esta la funcion que calcula el costo total
class GestionParticipantes:
    def __init__(self):
        self.participantes = []

    def agregar_participante(self, identificacion, nombre, genero, tecnica, costo, clases):
        registro = {
            "Identificacion": identificacion,
            "Nombre": nombre,
            "Genero": genero,
            "Tecnica": tecnica,
            "CostoClase": costo,
            "NumeroClases": clases,
            "FechaRegistro": date.today()
        }
        self.participantes.append(registro)
    #Aqui validamos que se ingresen digitos y si no es asi dara false
    def validar_identificacion(self, identificacion: str) -> bool:
        return identificacion.isdigit()
    #aqui hacemos lo mismo pero verificando que sean letras
    def validar_nombre(self, nombre: str) -> bool:
        return all(c.isalpha() or c.isspace() for c in nombre)
    #aqui igual con numeros, cabe aclarar que use int y no float porque me parece que ocupa menos espacio en memoria
    def calcular_total(self, participante: dict) -> int:
        return participante["CostoClase"] * participante["NumeroClases"]


class Formulario(tk.Tk):
    def __init__(self, gestor):
        super().__init__()
        self.title("Registro de Participantes")
        self.gestor = gestor
        self.resizable(False, False)
        #de aqui creamos casilla para que ingrese numero de idenficación
        ttk.Label(self, text="Identificación").grid(row=0, column=0, sticky="w")
        self.entry_id = ttk.Entry(self)
        self.entry_id.grid(row=0, column=1)
        #aqui igual pero para ingresar nombre
        ttk.Label(self, text="Nombre Completo").grid(row=1, column=0, sticky="w")
        self.entry_nombre = ttk.Entry(self)
        self.entry_nombre.grid(row=1, column=1)
        #usamos radio button para que escogan genero, usamos radiobutton y no checklist porque los checks list no son exclusivos para una
        #sola opcion sino para varias opciones
        ttk.Label(self, text="Género").grid(row=2, column=0, sticky="w")
        self.genero = tk.StringVar(value="Masculino")
        ttk.Radiobutton(self, text="Masculino", variable=self.genero, value="Masculino").grid(row=2, column=1, sticky="w")
        ttk.Radiobutton(self, text="Femenino", variable=self.genero, value="Femenino").grid(row=2, column=2, sticky="w")
        #aqui creamos una lista desplegable, combobox y ponemos las distintas opciones de tecnicas artisticas que tenemos el diccionario arriba
        ttk.Label(self, text="Técnica Artística").grid(row=3, column=0, sticky="w")
        self.tecnica = ttk.Combobox(self, values=list(TARIFAS.keys()))
        self.tecnica.grid(row=3, column=1)
        self.tecnica.bind("<<ComboboxSelected>>", self.autocompletar_costo)

        ttk.Label(self, text="Costo por Clase").grid(row=4, column=0, sticky="w")
        self.entry_costo = ttk.Entry(self, state="readonly")
        self.entry_costo.grid(row=4, column=1)
        #solo es digitar el nimero de clases
        ttk.Label(self, text="Número de Clases").grid(row=5, column=0, sticky="w")
        self.entry_clases = ttk.Entry(self)
        self.entry_clases.grid(row=5, column=1)
        #creo los 3 botones que pide el la grafica de la guia y resalto el texto para que se note su importancia

        style = ttk.Style()
        style.configure("Bold.TButton", font=("Segoe UI", 10, "bold"))
        ttk.Button(self, text="Guardar Registro", command=self.guardar_registro,style="Bold.TButton").grid(row=6, column=0, pady=10, padx=5)
        ttk.Button(self, text="Calcular Costo / Mostrar Reporte", command=self.mostrar_reporte,style="Bold.TButton").grid(row=6, column=1, pady=10, padx=5)
        ttk.Button(self, text="Salir", command=self.destroy,style="Bold.TButton").grid(row=6, column=2, pady=10, padx=5)

    #aqui segun lo que se escogio en el combobox rellenamos en automatico el costo de la clase
    def autocompletar_costo(self, event):
        tecnica = self.tecnica.get()
        if tecnica in TARIFAS:
            self.entry_costo.config(state="normal")
            self.entry_costo.delete(0, tk.END)
            self.entry_costo.insert(0, str(TARIFAS[tecnica]))
            self.entry_costo.config(state="readonly")

    def guardar_registro(self):
        identificacion = self.entry_id.get().strip()
        nombre = self.entry_nombre.get().strip()
        genero = self.genero.get()
        tecnica = self.tecnica.get()
        costo = self.entry_costo.get().strip()
        clases = self.entry_clases.get().strip()
        #informamos que no se guardo registro porque fallo la validación, de nombre,identificación, o cualquiera
        if not self.gestor.validar_identificacion(identificacion):
            messagebox.showerror("Error", "La identificación debe contener solo números.")
            return
        if not self.gestor.validar_nombre(nombre):
            messagebox.showerror("Error", "El nombre solo debe contener letras y espacios.")
            return
        if not tecnica:
            messagebox.showerror("Error", "Debe seleccionar una técnica artística.")
            return
        if not clases.isdigit():
            messagebox.showerror("Error", "El número de clases debe ser un número.")
            return
        #informamos que el registro se completo
        self.gestor.agregar_participante(
            identificacion, nombre, genero, tecnica, int(costo), int(clases)
        )
        messagebox.showinfo("Éxito", "Registro guardado correctamente.")
        #aqui borramos las cajas de texto y las opciones elegidas para que se vea limpio
        self.entry_id.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.tecnica.set("")
        self.entry_costo.config(state="normal")
        self.entry_costo.delete(0, tk.END)
        self.entry_costo.config(state="readonly")
        self.entry_clases.delete(0, tk.END)
    #mostramos el reporte como lo piden por un messagebox
    def mostrar_reporte(self):
        if not self.gestor.participantes:
            messagebox.showinfo("Reporte", "No hay participantes registrados aún.")
            return
        #aqui recorremos los datos del registro y genereamos una cadena de texto que mostramos con un messagebox
        for p in self.gestor.participantes:
            total = self.gestor.calcular_total(p)
            reporte = (
                f"Nombre: {p['Nombre']}\n"
                f"ID: {p['Identificacion']}\n"
                f"Género: {p['Genero']}\n"
                f"Técnica: {p['Tecnica']}\n"
                f"Clases: {p['NumeroClases']}\n"
                f"Fecha Registro: {p['FechaRegistro']}\n"
                f"Costo por clase: ${p['CostoClase']}\n"
                f"Total a pagar: ${total}"
            )
            messagebox.showinfo("Reporte", reporte)


if __name__ == "__main__":
    Login().mainloop()
