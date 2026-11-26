class Orientacao:
    def __init__(self, dados):
        self.id = dados["id"]
        self.categoria = dados["categoria"]
        self.titulo = dados["titulo"]
        self.palavras_chave = dados["palavras_chave"]
        self.resposta = dados["resposta"]
        self.fonte = dados["fonte"]
        self.acessos = dados.get("acessos", 0)

    def exibir(self):
        self.registrar_acesso()
        print(f"\\n>> {self.titulo} [{self.categoria}]")
        print(self.resposta)
        print(f"Fonte: {self.fonte}")
        print("Aviso: este assistente NÃO é um canal oficial.")

    def registrar_acesso(self):
        self.acessos += 1

    def adicionar_palavra_chave(self, palavra):
        if palavra and palavra not in self.palavras_chave:
            self.palavras_chave.append(palavra)

    def para_dict(self):
        return {
            "id": self.id,
            "categoria": self.categoria,
            "titulo": self.titulo,
            "palavras_chave": self.palavras_chave,
            "resposta": self.resposta,
            "fonte": self.fonte,
            "acessos": self.acessos
        }
