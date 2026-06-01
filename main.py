# Dante Tedesco, Graziadei Santino, Gambarte Federico y Ledesma Juan

# Importamos las funciones necesarias para crear y configurar la interfaz gráfica
from ui.UIManager import window, ConfigWindow, CreateList, CreateOptionButtons

# Importamos la función que carga los datos desde el archivo CSV
from data.ControlData import LoadDataFromCSV

# Configuración de la ventana principal
# Se define el tamaño de la ventana en 800x600
ConfigWindow(800, 600)

# Se cargan los datos del archivo students.csv
# headers guarda los nombres de las columnas
# data guarda los datos de los estudiantes
headers, data = LoadDataFromCSV("data/students.csv")

# Se crea la lista donde se mostrarán los datos cargados
CreateList(headers, data)

# Se crean los botones de opciones de la aplicación
CreateOptionButtons()

# Mantiene la ventana abierta y funcionando
window.mainloop()