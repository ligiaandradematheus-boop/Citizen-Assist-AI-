import json
import re
import unicodedata
from pathlib import Path
from orientacao import Orientacao

ACENTOS = str.maketrans({
    "á": "a", "à": "a", "ã": "a", "â": "a", "é": "e", "ê": "e",
    "í": "i", "ó": "o", "õ": "o", "ô": "o", "ú": "u", "ç": "c"
})

PALAVRAS_IGNORADAS = (
    "como", "onde", "quero", "preciso", "para", "meu", "minha",
    "uma", "umas", "uns", "dos", "das", "com", "que", "qual",
    "quando", "posso", "fazer", "faco", "isso", "essa", "esse",
    "por", "favor", "sobre", "mais", "menos", "ajuda"
)

def normalizar(texto):
    texto = texto.lower().strip().translate(ACENTOS)
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(letra for letra in texto if unicodedata.category(letra) != "Mn")
    texto = re.sub(r"[^a-z0-9\\s]", " ", texto)
    return " " + " ".join(texto.split()) + " "

class BaseConhecimento:
    def __init__(self, caminho_base="data/base_conhecimento.json",
                 caminho_sinonimos="data/sinonimos.json"):
        self.caminho_base = Path(caminho_base)
        self.caminho_sinonimos = Path(caminho_sinonimos)
        self.orientacoes = []
        self.sinonimos = {}
        self.carregar()

    def carregar(self):
        with self.caminho_base.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        self.orientacoes = [Orientacao(item) for item in dados]
        with self.caminho_sinonimos.open("r", encoding="utf-8") as arquivo:
            self.sinonimos = json.load(arquivo)

    def salvar(self):
        with self.caminho_base.open("w", encoding="utf-8") as arquivo:
            json.dump([item.para_dict() for item in self.orientacoes],
                      arquivo, ensure_ascii=False, indent=4)
        with self.caminho_sinonimos.open("w", encoding="utf-8") as arquivo:
            json.dump(self.sinonimos, arquivo, ensure_ascii=False, indent=4)

    def pontuar(self, pergunta, orientacao):
        pergunta_normalizada = normalizar(pergunta)
        pontos = 0

        # Palavra-chave completa presente na pergunta: +3.
        for chave in orientacao.palavras_chave:
            chave_normalizada = normalizar(chave).strip()
            if chave_normalizada and f" {chave_normalizada} " in pergunta_normalizada:
                pontos += 3

        # Cada equivalência encontrada entre palavra perguntada e chave: +2.
        palavras_pergunta = pergunta_normalizada.split()
        chaves = {normalizar(chave).strip() for chave in orientacao.palavras_chave}
        for palavra in palavras_pergunta:
            equivalentes = self.sinonimos.get(palavra, [])
            for equivalente in equivalentes:
                if normalizar(equivalente).strip() in chaves:
                    pontos += 2

        # Palavra da pergunta com 4+ letras presente no título: +1.
        titulo = normalizar(orientacao.titulo)
        for palavra in set(palavras_pergunta):
            if len(palavra) >= 4 and f" {palavra} " in titulo:
                pontos += 1

        return pontos

    def buscar(self, pergunta):
        resultados = []
        for orientacao in self.orientacoes:
            pontos = self.pontuar(pergunta, orientacao)
            if pontos > 0:
                resultados.append((pontos, orientacao))
        return sorted(resultados, key=lambda item: item[0], reverse=True)

    def palavras_novas(self, pergunta, orientacao):
        pergunta_normalizada = normalizar(pergunta)
        existentes = set()
        for chave in orientacao.palavras_chave:
            existentes.update(normalizar(chave).split())

        candidatas = []
        for palavra in pergunta_normalizada.split():
            if (len(palavra) >= 4 and palavra not in existentes
                    and palavra not in PALAVRAS_IGNORADAS
                    and palavra not in candidatas):
                candidatas.append(palavra)
            if len(candidatas) == 3:
                break
        return candidatas

    def ranking(self):
        return sorted(self.orientacoes, key=lambda item: item.acessos, reverse=True)
