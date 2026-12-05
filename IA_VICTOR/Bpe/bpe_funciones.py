from collections import defaultdict
import re


# Funcion para preprocesar el texto
def preprocess_text(raw_text):
    
    preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
    preprocessed = [item.strip() for item in preprocessed if item.strip()]
    
    return preprocessed


# Funcion para crear el vocabulario base (Alfabeto)
def create_base_vocab(corpus):
    
    base_vocab = []
    
    for sent in corpus:
        for char in sent:
            if char not in base_vocab:
                base_vocab.append(char)
                
    return base_vocab


# Funcion que crea un diccionario de frecuencia de palabras
def create_word_freq(preprocessed):
    
    word_freq = defaultdict(int)
    
    for sent in preprocessed:
        for word in sent.split():
            
            if word in word_freq.keys():
                word_freq[word] += 1
            
            else:
                word_freq[word] = 1
                
    return word_freq


# Funcion para dividir las palabras en caracteres
def create_splits(word_freq):
    
    splits = {word: [char for char in word] for word in word_freq.keys()}
    
    return splits


# Funcion que encuentra los pares de bytes mas frecuentes
def find_pair_freqs(word_freq, splits):
    
    pair_freq = defaultdict(int)
    
    for word, freq in word_freq.items():
        split = splits[word]
        
        if len(split) < 1:
            continue
        
        for i in range(len(split) - 1):
            pair = (split[i], split[i+1])
            pair_freq[pair] += freq
            
    return pair_freq


# Funcion que encuentra el mejor par de bytes (Mas recurrente)
def find_best_pair(pair_freq):
    
    best_pair = ''
    max = None
    
    for pair, freq in pair_freq.items():
        
        if max == None or freq > max:
            max = freq
            best_pair = pair
    
    return best_pair


# Funcion que combina dos elementos de un par
def merge(a, b, splits, word_freq):
    
    for word in word_freq.keys():
        split = splits[word]
        
        if len(split) == 1:
            continue
        
        i = 0
        while i < len(split) - 1:
            if split[i] == a and split[i+1] == b:
                split = split[:i] + [a+b] + split[i+2:]
            else:
                i += 1
        
        splits[word] = split
    
    return splits


# Funcion para construir el vocabulario mediante BPE
def create_vocab(word_freq, splits, vocab_size):
   
    vocab = []
    
    while len(vocab) < vocab_size:
        pair_freq = find_pair_freqs(word_freq, splits)
        best_pair = find_best_pair(pair_freq)
        splits = merge(*best_pair, splits=splits, word_freq = word_freq)
        vocab.append(best_pair[0] + best_pair[1])
    
    return vocab


# Funcion para incrustar caracteres base y palabras OOV
def incrustar_base_oov(palabras, corpus, base):
    
    # Incrustar caracteres
    for caracter in base:
        if caracter not in palabras:
            palabras.append(caracter)
    
    # Incrustar palabras fuera del vocabulario
    for palabra in corpus:
        if palabra not in palabras:
            palabras.append(palabra)
    
    return palabras



class Encoder:

    def __init__(self, palabras):
        self.codificado = {}

        for i, palabra in enumerate(palabras, start=1):
            self.codificado[palabra] = i

    def encode(self, palabras):
      indices = []

      for palabra in palabras:
        if palabra not in self.codificado:
            indice = len(self.codificado) + 1
            self.codificado[palabra] = indice

        indices.append(self.codificado[palabra])

      return indices

    def decode(self, indices):
        inverso = {indice: palabra for palabra, indice in self.codificado.items()}
        return [inverso[indice] for indice in indices]


# corpus = [
#     "En", "el", "reino", "de", "Blochebia", "existía", "una", "hormiga",
#     "llamada", "Antonia", "que", "vivía", "bajo", "un", "enorme", "roble",
#     "junto", "a", "miles", "de", "compañeras", "trabajadoras", "cada",
#     "mañana", "salía", "en", "busca", "de", "alimento", "para", "su",
#     "colonia", "pero", "su", "vida", "cambiaría", "durante", "un",
#     "acontecimiento", "inesperado", "cuando", "descubrió", "que", "el",
#     "rey", "Gorgonzio", "había", "decretado", "un", "impuesto", "sobre",
#     "las", "migajas", "de", "pan", "las", "semillas", "y", "las",
#     "gotas", "de", "miel", "que", "las", "hormigas", "recolectaban",
#     "con", "enorme", "esfuerzo", "durante", "largas", "jornadas",
#     "de", "trabajo", "el", "decreto", "fue", "recibido", "con",
#     "indignación", "por", "todos", "los", "habitantes", "del",
#     "hormiguero", "especialmente", "por", "los", "ancianos",
#     "que", "recordaban", "tiempos", "más", "justos", "Antonia",
#     "decidió", "entonces", "convocar", "una", "asamblea", "secreta",
#     "en", "la", "cámara", "de", "las", "raíces", "donde", "nadie",
#     "podía", "escuchar", "sus", "conversaciones", "allí",
#     "propuso", "organizar", "una", "resistencia", "contra",
#     "el", "gobierno", "del", "tiránico", "monarca",
#     "sin", "embargo", "algunas", "hormigas", "temían",
#     "las", "consecuencias", "de", "desafiar", "al", "poder",
#     "real", "porque", "los", "soldados", "escarabajos",
#     "vigilaban", "cada", "rincón", "del", "territorio",
#     "Antonia", "no", "se", "rindió", "y", "comenzó",
#     "a", "escribir", "panfletos", "sobre", "la",
#     "libertad", "la", "igualdad", "y", "la",
#     "distribución", "justa", "de", "los", "recursos",
#     "sus", "mensajes", "fueron", "escondidos", "entre",
#     "hojas", "secas", "y", "transportados", "por",
#     "pequeños", "insectos", "mensajeros", "hasta",
#     "las", "colonias", "vecinas", "pronto", "la",
#     "idea", "de", "una", "revolución", "comenzó",
#     "a", "extenderse", "por", "todo", "Blochebia",
#     "los", "grillos", "ofrecieron", "sus", "instrumentos",
#     "para", "acompañar", "las", "manifestaciones",
#     "mientras", "las", "mariposas", "dibujaban",
#     "símbolos", "de", "resistencia", "en", "el",
#     "cielo", "con", "sus", "alas", "multicolores",
#     "la", "noticia", "llegó", "finalmente", "al",
#     "palacio", "real", "y", "Gorgonzio", "ordenó",
#     "arrestar", "a", "todos", "los", "sospechosos",
#     "pero", "Antonia", "había", "previsto", "aquella",
#     "reacción", "y", "organizó", "una", "estrategia",
#     "para", "liberar", "a", "sus", "compañeras",
#     "encarceladas", "durante", "la", "noche", "un",
#     "grupo", "de", "hormigas", "excavó", "un",
#     "túnel", "secreto", "que", "conducía", "directamente",
#     "hasta", "las", "mazmorras", "del", "castillo",
#     "cuando", "los", "guardias", "dormían", "las",
#     "prisioneras", "escaparon", "silenciosamente",
#     "y", "se", "unieron", "al", "movimiento",
#     "revolucionario", "la", "mañana", "siguiente",
#     "miles", "de", "insectos", "marcharon", "hacia",
#     "la", "plaza", "central", "del", "reino",
#     "llevando", "banderas", "fabricadas", "con",
#     "pétalos", "y", "ramitas", "el", "rey",
#     "observó", "la", "multitud", "desde", "su",
#     "balcón", "dorado", "y", "ordenó", "a",
#     "sus", "tropas", "disolver", "la", "protesta",
#     "pero", "los", "soldados", "también", "estaban",
#     "cansados", "de", "pagar", "impuestos", "y",
#     "decidieron", "abandonar", "sus", "puestos",
#     "la", "revolución", "había", "comenzado",
#     "sin", "derramar", "una", "sola", "gota",
#     "de", "sangre", "Antonia", "subió", "a",
#     "una", "piedra", "y", "pronunció", "un",
#     "discurso", "que", "sería", "recordado",
#     "durante", "generaciones", "dijo", "que",
#     "ninguna", "criatura", "debía", "trabajar",
#     "eternamente", "para", "alimentar", "la",
#     "riqueza", "de", "un", "solo", "individuo",
#     "también", "afirmó", "que", "la", "verdadera",
#     "fuerza", "del", "reino", "residía", "en",
#     "la", "cooperación", "y", "no", "en",
#     "las", "coronas", "ni", "en", "los",
#     "palacios", "aquellas", "palabras", "fueron",
#     "recibidas", "con", "un", "enorme",
#     "aplauso", "y", "los", "habitantes",
#     "comenzaron", "a", "proponer", "nuevas",
#     "leyes", "para", "organizar", "la",
#     "sociedad", "de", "Blochebia", "el",
#     "primer", "acuerdo", "estableció", "que",
#     "todos", "tendrían", "derecho", "a",
#     "recibir", "alimento", "según", "sus",
#     "necesidades", "el", "segundo", "prohibió",
#     "la", "acumulación", "excesiva", "de",
#     "semillas", "y", "el", "tercero",
#     "garantizó", "que", "cada", "colonia",
#     "pudiera", "elegir", "a", "sus",
#     "representantes", "mediante", "votaciones",
#     "libres", "Gorgonzio", "fue", "obligado",
#     "a", "renunciar", "y", "abandonó",
#     "el", "palacio", "llevándose", "únicamente",
#     "una", "pequeña", "maleta", "y",
#     "su", "colección", "de", "piedras",
#     "preciosas", "Antonia", "rechazó", "la",
#     "corona", "que", "le", "ofrecieron",
#     "porque", "consideraba", "que", "ningún",
#     "individuo", "debía", "concentrar",
#     "todo", "el", "poder", "en",
#     "sus", "manos", "en", "su",
#     "lugar", "se", "estableció", "un",
#     "consejo", "integrado", "por",
#     "representantes", "de", "todas",
#     "las", "colonias", "el", "nuevo",
#     "gobierno", "promovió", "la",
#     "educación", "la", "cooperación",
#     "y", "el", "intercambio",
#     "de", "conocimientos", "las",
#     "hormigas", "aprendieron", "a",
#     "construir", "puentes", "más",
#     "resistentes", "los", "escarabajos",
#     "desarrollaron", "nuevos", "sistemas",
#     "de", "transporte", "y",
#     "las", "abejas", "compartieron",
#     "sus", "técnicas", "de",
#     "producción", "de", "miel",
#     "con", "otras", "especies",
#     "la", "prosperidad", "creció",
#     "durante", "los", "años",
#     "siguientes", "aunque", "surgieron",
#     "desacuerdos", "y", "discusiones",
#     "sobre", "la", "distribución",
#     "de", "los", "recursos",
#     "el", "consejo", "aprendió",
#     "a", "resolver", "los",
#     "conflictos", "mediante", "el",
#     "diálogo", "y", "la",
#     "negociación", "Antonia", "envejeció",
#     "rodeada", "de", "amigos",
#     "y", "nunca", "olvidó",
#     "las", "dificultades", "que",
#     "habían", "impulsado", "la",
#     "revolución", "antes", "de",
#     "morir", "escribió", "un",
#     "libro", "titulado", "Memorias",
#     "de", "una", "hormiga",
#     "rebelde", "que", "fue",
#     "conservado", "en", "la",
#     "biblioteca", "central", "de",
#     "Blochebia", "con", "el",
#     "paso", "del", "tiempo",
#     "su", "historia", "se",
#     "convirtió", "en", "una",
#     "leyenda", "y", "cada",
#     "año", "los", "habitantes",
#     "celebraban", "el", "día",
#     "de", "la", "libertad",
#     "con", "música", "desfiles",
#     "y", "grandes", "banquetes",
#     "en", "los", "que",
#     "nadie", "pagaba", "impuestos",
#     "por", "las", "migajas",
#     "de", "pan", "la",
#     "revolución", "Blochebique",
#     "demostró", "que", "incluso",
#     "la", "criatura", "más",
#     "pequeña", "podía", "transformar",
#     "el", "destino", "de",
#     "una", "civilización", "cuando",
#     "encontraba", "el", "valor",
#     "para", "cuestionar", "las",
#     "injusticias", "y", "la",
#     "determinación", "para", "actuar",
#     "junto", "a", "los",
#     "demás", "así", "terminó",
#     "la", "historia", "de",
#     "Antonia", "la", "hormiga",
#     "que", "cambió", "Blochebia",
#     "para", "siempre"
# ]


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