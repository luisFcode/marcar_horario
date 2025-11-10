"""
Eu e meus amigos cortamos o cabelo semanalmente, e com isso precisamos
reservar um horário no aplicativo da barbearia, mas muitas das vezes
esquecemos ou ficamos com 'preguiça' de pegra um horário pois o processo
pode ser 'chato'.

Nesse programa vou automatizar o processo de cadastro de horários, fazendo
com que o usuário cadastre o corte de maneira automático


"""
# Importando as bibliotecas que vamos utilizar
import pyautogui
import pandas as pd
import time

pyautogui.press('win')
pyautogui.write('Google')
pyautogui.press('Enter')

time.sleep(2)
pyautogui.click(x=901, y=557)
pyautogui.write('instagram.com ')
pyautogui.press('Enter')

time.sleep(5)
pyautogui.click(x=42, y=326)
time.sleep(2)
pyautogui.write('barbeariapionieri')
time.sleep(2)
pyautogui.click(x=433, y=327)
time.sleep(2)
pyautogui.click(x=1148, y=377)

time.sleep(5)
for _ in range(3):  # repete 10 vezes
    pyautogui.scroll(-500)
    time.sleep(0.2)

pyautogui.click(x=1108, y=478)
pyautogui.click(x=1269, y=305)
pyautogui.click(x=896, y=477)

pyautogui.click(x=845, y=523)
pyautogui.write('**************')
pyautogui.press('Tab')
pyautogui.write('*********')
pyautogui.press('Enter')

time.sleep(2)
pyautogui.click(x=875, y=766)
