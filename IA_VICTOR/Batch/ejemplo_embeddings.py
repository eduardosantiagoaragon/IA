import os
import sys
import embeddings as e

sys.path.append("../Bpe")
import tokenizer as t
import bpe_funciones as bpe


ruta_pdf = os.path.join("..", "Dataset", "Fundamentos de Ingeniería de Software.pdf")
reader = t.BPETokenizer(ruta_pdf, 9500)
escaneo = reader.tokenize()

tokenizer = bpe.Encoder(escaneo) 
text = reader.preprocessed

dataloader = e.create_dataloader_v1(text, tokenizer, batch_size=8, max_length=4, stride=1)
data_iter = iter(dataloader)
inputs, targets = next(data_iter)

print("Inputs:\n", inputs)
print("\nTargets:\n", targets)



