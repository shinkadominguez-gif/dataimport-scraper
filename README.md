# 🛒 Scraper de Tienda + Dashboard en Streamlit

Este proyecto es un **scraper automatizado** con Selenium que extrae información de productos de la tienda [DataImport](https://dataimport.com/).  
Los datos obtenidos (nombre, precio y garantía) se guardan en un archivo CSV y luego se visualizan en un **dashboard interactivo** hecho con Streamlit.  

---

## 🚀 Tecnologías usadas
- **Python 3**
- [Selenium](https://selenium.dev/) → Automatización y scraping dinámico
- [Pandas](https://pandas.pydata.org/) → Procesamiento y exportación de datos
- [Streamlit](https://streamlit.io/) → Dashboard interactivo

---

## 📊 Ejemplo de salida

### CSV generado (`datos.csv`)
| Nombre del producto | Precio | Garantía |
|----------------------|--------|----------|
| Teclado Gamer RGB    | RD$2500 | 1 año |
| Teclado Mecánico Pro | RD$4500 | 6 meses |

### Dashboard (Streamlit)
- Vista de todos los productos scrapeados en tabla
- Gráfico con comparación de precios
- Filtros para buscar productos

---

## ⚙️ Instalación y uso

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/dataimport-scraper.git
   cd dataimport-scraper

2. Crea entorno virtual e instala dependencias:
python -m venv .venv
.venv\Scripts\activate   # (Windows)
pip install -r requirements.txt

3. Ejecuta el scraper:
python scraper.py

4.correr el dashboard:
streamlit run app.py