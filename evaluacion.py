import tkinter as tk
from tkinter import messagebox
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# ----------------- SISTEMA DIFUSO -----------------

# Universos
rango = np.arange(0, 15, 1)

puntualidad = ctrl.Antecedent(rango, 'puntualidad')
calidad = ctrl.Antecedent(rango, 'calidad')
proactividad = ctrl.Antecedent(rango, 'proactividad')
trabajo_en_equipo = ctrl.Antecedent(rango, 'trabajo_en_equipo')
liderazgo = ctrl.Antecedent(rango, 'liderazgo')
desempeno = ctrl.Consequent(rango, 'desempeno')

# Funciones de membresía para entradas
for var in [puntualidad, calidad, proactividad, trabajo_en_equipo, liderazgo]:
    var['bajo'] = fuzz.trapmf(rango, [0, 2, 3, 5])
    var['medio'] = fuzz.trapmf(rango, [3, 5, 7, 9])
    var['alto'] = fuzz.trapmf(rango, [7, 9, 10, 10])

# Funciones de membresía para la salida
desempeno['insuficiente'] = fuzz.trimf(rango, [0, 0, 4])
desempeno['aceptable'] = fuzz.trimf(rango, [3, 5, 7])
desempeno['bueno'] = fuzz.trimf(rango, [6, 8, 9])
desempeno['excelente'] = fuzz.trimf(rango, [8, 10, 10])

# Reglas básicas
reglas = [
    ctrl.Rule(puntualidad['alto'] & calidad['alto'] & trabajo_en_equipo['alto'], desempeno['excelente']),
    ctrl.Rule(puntualidad['medio'] & calidad['medio'] & proactividad['medio'], desempeno['aceptable']),
    ctrl.Rule(calidad['bajo'] | puntualidad['bajo'], desempeno['insuficiente']),
    ctrl.Rule(liderazgo['alto'] & proactividad['alto'], desempeno['bueno']),
    ctrl.Rule(trabajo_en_equipo['medio'] & calidad['medio'], desempeno['aceptable']),
]

# Sistema de control
sistema_ctrl = ctrl.ControlSystem(reglas)
sistema = ctrl.ControlSystemSimulation(sistema_ctrl)


#----VISUALIZAR LOS DATOS
#puntualidad.view()

# ----------------- INTERFAZ TKINTER -----------------

def evaluar_desempeno():
    try:
        sistema.input['puntualidad'] = float(entry_puntualidad.get())
        sistema.input['calidad'] = float(entry_calidad.get())
        sistema.input['proactividad'] = float(entry_proactividad.get())
        sistema.input['trabajo_en_equipo'] = float(entry_equipo.get())
        sistema.input['liderazgo'] = float(entry_liderazgo.get())

        sistema.compute()
        resultado = sistema.output['desempeno']

        # Convertir resultado a texto
        if resultado <= 4:
            texto = "Insuficiente"
        elif resultado <= 6:
            texto = "Aceptable"
        elif resultado <= 8:
            texto = "Bueno"
        else:
            texto = "Excelente"

        resultado_label.config(text=f"Desempeño: {texto} ({resultado:.2f})")
        desempeno.view(sim=sistema)

    except Exception as e:
        messagebox.showerror("Error", f"Entrada inválida: {e}")

#validar emntradas en los rangos permitidos
def validar_entrada(valor):
    if valor == "":
        return True  # permitir vacío para borrar
    try:
        numero = float(valor)
        return 0 <= numero <= 10
    except ValueError:
        return False

# Crear ventana
ventana = tk.Tk()
ventana.title("Evaluación de Desempeño (Sistema Difuso)")
ventana.geometry("400x400")

# Registrar función de validación
vcmd = ventana.register(validar_entrada)

# Crear entradas
tk.Label(ventana, text="Puntualidad (0-10)").pack()

entry_puntualidad = tk.Entry(ventana, validate="key", validatecommand=(vcmd, '%P'))
entry_puntualidad.pack()

tk.Label(ventana, text="Calidad del trabajo (0-10)").pack()
entry_calidad = tk.Entry(ventana, validate="key", validatecommand=(vcmd, '%P'))
entry_calidad.pack()

tk.Label(ventana, text="Proactividad (0-10)").pack()

entry_proactividad = tk.Entry(ventana, validate="key", validatecommand=(vcmd, '%P'))
entry_proactividad.pack()

tk.Label(ventana, text="Trabajo en equipo (0-10)").pack()

entry_equipo = tk.Entry(ventana, validate="key", validatecommand=(vcmd, '%P'))
entry_equipo.pack()

tk.Label(ventana, text="Liderazgo (0-10)").pack()

entry_liderazgo = tk.Entry(ventana, validate="key", validatecommand=(vcmd, '%P'))
entry_liderazgo.pack()

# Botón de evaluación
tk.Button(ventana, text="Evaluar Desempeño", command=evaluar_desempeno).pack(pady=10)

# Resultado
resultado_label = tk.Label(ventana, text="Desempeño: ", font=("Arial", 14))
resultado_label.pack()

# Ejecutar interfaz
ventana.mainloop()
