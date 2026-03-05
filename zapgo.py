import tkinter as tk
from tkinter import filedialog
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.options import Options
from PIL import Image
import win32clipboard
import io
import time
import random

def copiar_imagem(caminho):
    image = Image.open(caminho)
    output = io.BytesIO()
    image.convert("RGB").save(output, "BMP")
    data = output.getvalue()[14:]
    output.close()

    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
    win32clipboard.CloseClipboard()

def espera_aleatoria(minimo=3, maximo=8):
    """Espera um tempo aleatório para simular comportamento humano."""
    tempo = random.uniform(minimo, maximo)
    time.sleep(tempo)

def digitar_humano(elemento, texto):
    """Digita o texto caractere por caractere com delays aleatórios."""
    for char in texto:
        elemento.send_keys(char)
        time.sleep(random.uniform(0.05, 0.15))

numeros = []
mensagens = []

import tkinter as tk
from tkinter import filedialog

print("=== Cadastro de números ===")
root = tk.Tk()
root.withdraw()  # Esconde a janela principal do tkinter
caminho_txt = filedialog.askopenfilename(
    title="Selecione o arquivo de contatos",
    filetypes=[("Arquivos de texto", "*.txt")]
)

if not caminho_txt:
    print("Nenhum arquivo selecionado. Cancelado.")
    exit()

with open(caminho_txt, "r") as f:
    numeros = [linha.strip() for linha in f.readlines() if linha.strip()]

# Embaralha a ordem dos contatos para parecer mais humano
random.shuffle(numeros)

print(f"{len(numeros)} número(s) carregado(s).")

print("\n=== Imagem (opcional) ===")
caminho_imagem = input("Caminho da imagem (deixe em branco para não enviar): ").strip()

print("\n=== Cadastro de mensagens ===")
print("Digite as mensagens. Deixe em branco para parar.\n")
while True:
    mensagem = input("Mensagem: ").strip()
    if mensagem == "":
        break
    mensagens.append(mensagem)

print(f"\nSerão enviadas {len(mensagens)} mensagem(s) para {len(numeros)} número(s).")
confirmar = input("Confirmar? (s/n): ").strip().lower()

if confirmar != "s":
    print("Cancelado.")
    exit()

# Configurações do Edge para parecer mais humano
options = Options()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)
options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0")

driver = webdriver.Edge(options=options)

# Remove o flag "navigator.webdriver" que indica automação
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
})

driver.get("https://web.whatsapp.com")

input("\nEscaneie o QR Code e pressione ENTER para continuar...")

wait = WebDriverWait(driver, 30)

def obter_box():
    box = wait.until(EC.presence_of_element_located((
        By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]'
    )))
    driver.execute_script("arguments[0].click();", box)
    time.sleep(random.uniform(0.5, 1.5))
    return box

contador = 0

for numero in numeros:
    driver.get(f"https://web.whatsapp.com/send?phone={numero.replace('+', '')}")
    espera_aleatoria(5, 10)

    # 1. Envia a imagem primeiro
    if caminho_imagem:
        print(f"Enviando imagem para {numero}")
        copiar_imagem(caminho_imagem)
        box = obter_box()
        box.send_keys(Keys.CONTROL, 'v')
        espera_aleatoria(2, 4)

        # Campo de legenda da imagem
        legenda = wait.until(EC.presence_of_element_located((
            By.XPATH, '//div[@contenteditable="true"][@aria-label="Digite uma mensagem"]'
        )))
        driver.execute_script("arguments[0].click();", legenda)
        espera_aleatoria(1, 2)
        legenda.send_keys(Keys.ENTER)
        espera_aleatoria(3, 6)

    # 2. Envia as mensagens de texto depois
    for mensagem in mensagens:
        print(f"Enviando para {numero}: {mensagem}")
        box = obter_box()
        digitar_humano(box, mensagem)
        espera_aleatoria(1, 2)
        box.send_keys(Keys.ENTER)
        espera_aleatoria(3, 7)

    contador += 1

    # Pausa longa a cada 10 contatos para evitar bloqueio
    if contador % 10 == 0:
        pausa = random.uniform(60, 120)
        print(f"\n⏸ Pausa de {pausa:.0f}s após {contador} contatos para evitar bloqueio...\n")
        time.sleep(pausa)
    else:
        espera_aleatoria(5, 15)

print("\nTodos os envios concluídos!")
driver.quit()
