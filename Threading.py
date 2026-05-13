import threading
import time

def tarea(nombre):
    for i in range(5):
        print(f"{nombre} ejecutando paso {i+1}")
        time.sleep(1)

# Creación de hilos
hilo1 = threading.Thread(target=tarea, args=("Hilo 1",))
hilo2 = threading.Thread(target=tarea, args=("Hilo 2",))

# Inicio de hilos
hilo1.start()
hilo2.start()

# Esperar finalización
hilo1.join()
hilo2.join()

print("Proceso finalizado")
