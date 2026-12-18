import pandas as pd
from playwright.sync_api import sync_playwright

URL_INICIAL = "https://quotes.toscrape.com/js/"
SELECTOR_CITA = "div.quote"


def solicitar_numero_paginas():
    try:
        numero_paginas = int(input("¿Cuántas páginas quieres visitar? "))
    except ValueError:
        print("Error: ingresa un número entero positivo.")
        return None

    if numero_paginas < 1:
        print("Error: el número de páginas debe ser al menos 1.")
        return None

    return numero_paginas


def extraer_citas_de_pagina(page):
    page.locator(SELECTOR_CITA).first.wait_for(state="visible")
    citas = []

    for cita in page.locator(SELECTOR_CITA).all():
        citas.append(
            {
                "texto": cita.locator(".text").inner_text(),
                "autor": cita.locator(".author").inner_text(),
                "etiquetas": ", ".join(
                    cita.locator(".tags .tag").all_inner_texts()
                ),
            }
        )

    return citas


def extraer_citas(numero_paginas):
    citas = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto(URL_INICIAL, wait_until="domcontentloaded")

        for numero_pagina in range(1, numero_paginas + 1):
            citas.extend(extraer_citas_de_pagina(page))
            print(f"Página {numero_pagina}: citas extraídas.")

            if numero_pagina < numero_paginas:
                siguiente = page.locator("li.next a")
                if not siguiente.count():
                    print(
                        f"Aviso: no se encontró el botón Next después de la "
                        f"página {numero_pagina}. Se guardarán las citas "
                        "extraídas hasta ahora."
                    )
                    break

                with page.expect_navigation(wait_until="domcontentloaded"):
                    siguiente.click()

        browser.close()

    return citas


def limpiar_citas(citas):
    dataframe_citas = pd.DataFrame(citas)
    dataframe_citas = dataframe_citas.rename(
        columns={
            "texto": "Cita",
            "autor": "Autor",
            "etiquetas": "Etiquetas",
        }
    )
    dataframe_citas = dataframe_citas.apply(lambda columna: columna.str.strip())
    dataframe_citas = dataframe_citas.replace("", pd.NA)
    dataframe_citas = dataframe_citas.drop_duplicates()
    dataframe_citas = dataframe_citas.dropna(subset=["Cita", "Autor"])
    dataframe_citas["Etiquetas"] = dataframe_citas["Etiquetas"].fillna(
        "Sin etiquetas"
    )
    return dataframe_citas


def guardar_citas(dataframe_citas):
    nombre_archivo = "extraccion_dinamica.xlsx"
    dataframe_citas.to_excel(nombre_archivo, index=False)
    print(f"Archivo creado: {nombre_archivo}")


def main():
    numero_paginas = solicitar_numero_paginas()
    if numero_paginas is None:
        return

    citas = extraer_citas(numero_paginas)
    dataframe_citas = limpiar_citas(citas)
    guardar_citas(dataframe_citas)


if __name__ == "__main__":
    main()
