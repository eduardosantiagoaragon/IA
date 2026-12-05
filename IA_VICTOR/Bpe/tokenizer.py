import bpe_funciones as bpe
import reader as r

class BPETokenizer:
    def __init__(self, archivo_pdf, vocab_size):
        self.archivo_pdf = archivo_pdf
        self.vocab_size = vocab_size
        self.vocab = []
        self.preprocessed = []

    def tokenize(self):
        # Extracción del texto del PDF
        reader = r.PDFReader(self.archivo_pdf)
        raw_text = reader.extract_raw_text()

        # Preprocesamiento
        preprocessed = bpe.preprocess_text(raw_text)

        self.preprocessed = preprocessed
        
        # Frecuencia de palabras
        word_freq = bpe.create_word_freq(preprocessed)

        # Vocabulario base
        base_vocab = bpe.create_base_vocab(preprocessed)

        # División de palabras en caracteres
        splits = bpe.create_splits(word_freq)

        # Construcción del vocabulario BPE
        vocab = bpe.create_vocab(word_freq, splits, self.vocab_size)

        # Incorporar caracteres base y palabras OOV
        vocab = bpe.incrustar_base_oov(vocab, preprocessed, base_vocab)
        
        self.vocab = vocab
        
        # # Inicializar el encoder para el vocabulario completo
        # encode = bpe.Encoder(vocab)
        
        # # Devolver los indices
        # idx = encode.encode(vocab)
        
        return self.vocab
        
        


# base = create_base_vocab(corpus)
# print(base)

# freq = create_word_freq(corpus)
# print(freq)

# splits = create_splits(freq)
# print(splits)

# paresfrecuentes = find_pair_freqs(word_freq = freq, splits = splits)
# print(paresfrecuentes)

# mejorpar = find_best_pair(paresfrecuentes)
# print(mejorpar)

# mezclado = merge('d', 'e', splits = splits, word_freq = freq)
# print(mezclado)

# bpe = create_vocab(word_freq = freq, splits = splits, vocab_size = 200)
# print("hola chavales")
# print(bpe)

# bpe1 = incrustar_base_oov(palabras = bpe, corpus = corpus, base = base)
# print(bpe1)

# nums = Encoder(bpe1)
# numss = nums.encode(bpe1)

# print(numss)