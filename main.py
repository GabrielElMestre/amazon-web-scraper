import csv
import json
from datetime import datetime
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

# --- Configurações do Navegador ---
chrome_options = Options()
# chrome_options.add_argument("--headless=new") # Descomente para rodar sem abrir a janela
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
chrome_options.add_experimental_option('useAutomationExtension', False)
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.amazon.com.br/Games-Consoles/b/?ie=UTF8&node=7791985011&ref_=nav_cs_video_games")

WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "body"))
)
time.sleep(2)

# Rolagem suave para carregar os produtos dinâmicos
for _ in range(3):
    driver.execute_script("window.scrollBy(0, 800);")
    time.sleep(1)

results = []
cards = driver.find_elements(By.CSS_SELECTOR, "li.a-carousel-card, div.s-result-item, div.octopus-pc-item")

title_selectors = [".dcl-truncate", "h2 a span", ".octopus-pc-item-title", "h2 span"]
price_selectors = [".a-price-whole", ".octopus-pc-item-price .a-price-whole", ".a-price .a-offscreen"]

for card in cards:
    title = None
    price = None
    link = None

    # Captura título
    for selector in title_selectors:
        try:
            elem = card.find_element(By.CSS_SELECTOR, selector)
            if elem.text.strip():
                title = elem.text.strip()
                break
        except:
            continue

    # Captura preço
    for selector in price_selectors:
        try:
            elem = card.find_element(By.CSS_SELECTOR, selector)
            if elem.text.strip():
                price = elem.text.strip()
                break
        except:
            continue

    # Captura link do produto (se houver)
    try:
        link_elem = card.find_element(By.CSS_SELECTOR, "a")
        link = link_elem.get_attribute("href")
    except:
        link = "N/A"

    # Salva apenas se for um produto real (com título e preço)
    if title and price:
        formatted_price = f"R$ {price}" if not price.startswith("R$") else price
        results.append({
            "titulo": title,
            "preco": formatted_price,
            "link": link,
            "data_coleta": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

driver.quit()

print(f"\nColeta concluída! Total de produtos: {len(results)}")

# --- 1. Exportando para CSV (compatível com Excel com acentuação correta) ---
with open("produtos_amazon.csv", mode="w", newline="", encoding="utf-8-sig") as f_csv:
    writer = csv.DictWriter(f_csv, fieldnames=["titulo", "preco", "link", "data_coleta"])
    writer.writeheader()
    writer.writerows(results)

# --- 2. Exportando para JSON ---
with open("produtos_amazon.json", mode="w", encoding="utf-8") as f_json:
    json.dump(results, f_json, ensure_ascii=False, indent=4)

print("Arquivos salvos com sucesso na pasta do seu projeto:")
print(" - produtos_amazon.csv")
print(" - produtos_amazon.json")