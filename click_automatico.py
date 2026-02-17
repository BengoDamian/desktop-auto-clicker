import pyautogui
import time

# Coordenadas capturadas (corregidas)
coordenada1 = (1557, 373)  # Primera coordenada
coordenada2 = (565, 242)   # Segunda coordenada

def realizar_clics():
    # Espera 10 segundos antes de comenzar a hacer clic
    print("Esperando 10 segundos antes de comenzar...")
    time.sleep(10)

    # Realiza el primer clic en la primera coordenada
    pyautogui.click(x=coordenada1[0], y=coordenada1[1])
    print(f"Clic realizado en: X={coordenada1[0]}, Y={coordenada1[1]}")
    time.sleep(3)  # Espera 3 segundos
    
    # Realiza el segundo clic en la segunda coordenada
    pyautogui.click(x=coordenada2[0], y=coordenada2[1])
    print(f"Clic realizado en: X={coordenada2[0]}, Y={coordenada2[1]}")

# Llama a la función de clics
realizar_clics()
