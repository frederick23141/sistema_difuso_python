# Evaluación de Desempeño con Lógica Difusa

Este proyecto implementa un **sistema difuso** para evaluar el desempeño de una persona en función de cinco criterios:
- Puntualidad  
- Calidad del trabajo  
- Proactividad  
- Trabajo en equipo  
- Liderazgo  

La aplicación utiliza **Tkinter** para la interfaz gráfica y **scikit-fuzzy** para el sistema difuso.

---

## 🚀 Características
- Sistema de inferencia difusa basado en reglas.  
- Interfaz amigable con campos de entrada validados (rango de 0 a 10).  
- Categorización automática del desempeño en:  
  - **Insuficiente**  
  - **Aceptable**  
  - **Bueno**  
  - **Excelente**  
- Visualización gráfica de las funciones de membresía y del resultado difuso.

---

## 📦 Requisitos

Asegúrate de tener **Python 3.8 o superior** instalado.  
Instala las dependencias con:

```bash
pip install numpy matplotlib scipy scikit-fuzzy networkx

## Ejecucion
python evaluacion.py


## 📊 Funcionamiento

Ingresa valores entre 0 y 10 para cada criterio.
Haz clic en Evaluar Desempeño.
El sistema mostrará la categoría correspondiente junto con el valor numérico difuso calculado.
También se abrirá una gráfica con la defuzzificación del desempeño.

