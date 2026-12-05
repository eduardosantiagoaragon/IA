import tokenizer as t
import os

ruta_pdf = os.path.join("..", "Dataset", "Fundamentos de Ingeniería de Software.pdf")

tokenizer = t.BPETokenizer(ruta_pdf, 9500)

tokens = tokenizer.tokenize()

print(tokens)
