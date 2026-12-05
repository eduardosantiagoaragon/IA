import pdfplumber

class PDFReader:

    def __init__(self, archivo_pdf):
        self.archivo_pdf = archivo_pdf

    def extract_raw_text(self):

        with (
            pdfplumber.open(self.archivo_pdf) as pdf,
            open("salida.txt", "w", encoding="utf-8") as archivo,
        ):
            for pagina in pdf.pages:
                texto = pagina.extract_text()
                if texto:
                    archivo.write(texto + "\n")

        with open("salida.txt", "r", encoding="utf-8") as tx:
            raw_text = tx.read()

        return raw_text




