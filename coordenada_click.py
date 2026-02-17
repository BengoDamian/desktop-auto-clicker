import pyautogui
import time

# Espera 5 segundos para que el usuario pueda preparar el entorno
print("Tienes 5 segundos para preparar el entorno. Coloca el cursor en la primera posición y haz clic.")
time.sleep(5)

# Captura la primera coordenada
x1, y1 = pyautogui.position()
print(f"Primera coordenada capturada: X={x1}, Y={y1}")

# Espera antes de capturar la segunda coordenada
print("Ahora, coloca el cursor en la segunda posición y haz clic.")
time.sleep(5)

# Captura la segunda coordenada
x2, y2 = pyautogui.position()
print(f"Segunda coordenada capturada: X={x2}, Y={y2}")

# Guarda las coordenadas en un archivo
with open('coordenadas.txt', 'w') as f:
    f.write(f"Primera coordenada: X={x1}, Y={y1}\n")
    f.write(f"Segunda coordenada: X={x2}, Y={y2}\n")

print("Las coordenadas han sido guardadas en 'coordenadas.txt'.")
