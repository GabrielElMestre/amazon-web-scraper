# 🛒 Amazon Brazil Web Scraper

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-4.x-green.svg)](https://www.selenium.dev/)
[![Status](https://img.shields.io/badge/Status-Concluído-success.svg)](#)

Automação desenvolvida em **Python** utilizando **Selenium WebDriver** para extração em lote de dados de produtos da seção de *Games e Consoles* da Amazon Brasil, contornando elementos assíncronos e exportando os resultados diretamente para formatos estruturados (**CSV** e **JSON**).

---

## ✨ Funcionalidades

- **Coleta de Dados:** Extrai título completo, preço vigente, link direto do produto e data/hora da coleta (*timestamp*).
- **Anti-Bot & Estabilidade:** Configurações de cabeçalho (`User-Agent`), flags para desabilitar recursos de automação visíveis e controle de *lazy loading* via scripts de rolagem.
- **Exportação Automática:**
  - `produtos_amazon.csv` formatado em `UTF-8-SIG` para compatibilidade imediata com acentuação no Microsoft Excel.
  - `produtos_amazon.json` estruturado para consumo em APIs ou bancos de dados.

---

## 📊 Exemplo dos Dados Extraídos

| Título | Preço | Link | Data da Coleta |
| :--- | :--- | :--- | :--- |
| Adaptador de PC para o PlayStation®VR2 | R$ 379 | `https://amazon.com.br/...` | 2026-08-24 18:30:15 |
| BANDAI NAMCO Entertainment Elden Ring - PS5 | R$ 207 | `https://amazon.com.br/...` | 2026-08-24 18:30:15 |
| Bundle Nintendo Switch OLED + Mario Wonder | R$ 2.299 | `https://amazon.com.br/...` | 2026-08-24 18:30:15 |

---

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Selenium WebDriver** (Automação de navegador e interação DOM)
- **WebDriverWait & Expected Conditions** (Sincronização de carregamento de elementos)
- **CSV & JSON** (Estruturação e persistência de dados)

---

## 🚀 Como Executar Localmente

### Pré-requisitos
- Python instalado
- Google Chrome instalado

### Passo a Passo

1. **Clone o repositório:**
  ```bash
   git clone [https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git](https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git)
   cd SEU_REPOSITORIO



   ```bash
   git clone [https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git](https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git)
   cd SEU_REPOSITORIO  
