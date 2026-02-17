import pyautogui
import time

print("Exploração PyAutoGUI iniciando...")
time.sleep(3)

tela = pyautogui.size()
print("Tamanho da tela:", tela)

posicao = pyautogui.position()
print("PosiTeste de automacao com PyAutoGUIção atual do mouse:", posicao)

pyautogui.moveTo(500, 300, duration=2)

pyautogui.click()

pyautogui.write("Teste de automacao com PyAutoGUI", interval=0.1)

print("Automação finalizada.")
