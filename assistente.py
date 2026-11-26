import csv
from pathlib import Path
from base_conhecimento import BaseConhecimento

class Assistente:
    def __init__(self, nome="Citizen Assist AI", base=None):
        self.nome = nome
        self.base = base if base is not None else BaseConhecimento()

    def perguntar(self):
        while True:
            pergunta = input("\\nDigite sua dúvida (0 para voltar): ").strip()
            if pergunta == "0":
                return
            if not pergunta:
                print("Digite uma pergunta válida.")
                continue
            if sum(char.isdigit() for char in pergunta) >= 8 or "@" in pergunta:
                print("Por segurança, não envie números longos ou e-mails. Reformule sem dados pessoais.")
                continue

            resultados = self.base.buscar(pergunta)
            if resultados and resultados[0][0] >= 3:
                pontos, orientacao = resultados[0]
                confianca = "ALTA" if pontos >= 6 else "MÉDIA"
                print(f"Confiança: {confianca} ({pontos} pontos)")
                orientacao.exibir()
                self.base.salvar()
                ajudou = self._sim_nao("Essa orientação respondeu sua dúvida? (s/n): ")
                if not ajudou:
                    self.navegar(pergunta)
                return
            print("Não encontrei uma orientação confiável para essa dúvida.")
            self.navegar(pergunta)
            return

    def _sim_nao(self, mensagem):
        while True:
            resposta = input(mensagem).strip().lower()
            if resposta in ("s", "sim"):
                return True
            if resposta in ("n", "nao", "não"):
                return False
            if resposta == "0":
                return False
            print("Entrada inválida. Digite s ou n (ou 0 para voltar).")

    def navegar(self, pergunta):
        categorias = sorted(set(item.categoria for item in self.base.orientacoes))
        while True:
            print("\\nQuer procurar pelas categorias?")
            if not self._sim_nao("Continuar? (s/n): "):
                return
            for indice, categoria in enumerate(categorias, start=1):
                print(f"[{indice}] {categoria}")
            escolha = input("Escolha a categoria (0 para voltar): ").strip()
            if escolha == "0":
                return
            if not escolha.isdigit() or not (1 <= int(escolha) <= len(categorias)):
                print("Categoria inválida.")
                continue

            categoria = categorias[int(escolha) - 1]
            opcoes = [item for item in self.base.orientacoes if item.categoria == categoria]
            for indice, item in enumerate(opcoes, start=1):
                print(f"[{indice}] {item.titulo}")
            escolha_item = input("Escolha a orientação (0 para voltar): ").strip()
            if escolha_item == "0":
                continue
            if not escolha_item.isdigit() or not (1 <= int(escolha_item) <= len(opcoes)):
                print("Orientação inválida.")
                continue

            orientacao = opcoes[int(escolha_item) - 1]
            orientacao.exibir()
            self.base.salvar()
            if self._sim_nao("Essa orientação respondeu sua dúvida? (s/n): "):
                self.aprender(pergunta, orientacao)
            return

    def aprender(self, pergunta, orientacao):
        candidatas = self.base.palavras_novas(pergunta, orientacao)
        aprendidas = 0
        for palavra in candidatas:
            if self._sim_nao(f"Aprender '{palavra}' para '{orientacao.titulo}'? (s/n): "):
                orientacao.adicionar_palavra_chave(palavra)
                aprendidas += 1
        self.base.salvar()
        print(f"{aprendidas} palavra(s)-chave aprendida(s).")

    def relatorio(self):
        print("\\n===== RELATÓRIO DE USO =====")
        print("3 orientações mais acessadas:")
        for item in self.base.ranking()[:3]:
            print(f"- {item.titulo}: {item.acessos} acesso(s)")
        nunca = [item.titulo for item in self.base.orientacoes if item.acessos == 0]
        print("Nunca acessadas:")
        if nunca:
            for titulo in nunca:
                print(f"- {titulo}")
        else:
            print("- Nenhuma")
        por_categoria = {}
        for item in self.base.orientacoes:
            por_categoria[item.categoria] = por_categoria.get(item.categoria, 0) + item.acessos
        print("Total de acessos por categoria:")
        print(por_categoria)

    def exportar_csv(self):
        destino = Path("data/relatorio.csv")
        with destino.open("w", newline="", encoding="utf-8-sig") as arquivo:
            campos = ["id", "categoria", "titulo", "acessos", "total_palavras_chave"]
            escritor = csv.DictWriter(arquivo, fieldnames=campos)
            escritor.writeheader()
            for item in self.base.orientacoes:
                escritor.writerow({
                    "id": item.id,
                    "categoria": item.categoria,
                    "titulo": item.titulo,
                    "acessos": item.acessos,
                    "total_palavras_chave": len(item.palavras_chave)
                })
        print(f"Relatório CSV exportado para: {destino}")

    def menu(self):
        while True:
            print(f"\\n===== {self.nome} =====")
            print("[1] Fazer uma pergunta")
            print("[2] Ver relatório de uso")
            print("[3] Exportar CSV")
            print("[0] Sair")
            escolha = input("Escolha: ").strip()
            if escolha == "1":
                self.perguntar()
            elif escolha == "2":
                self.relatorio()
            elif escolha == "3":
                self.exportar_csv()
            elif escolha == "0":
                self.base.salvar()
                print("Dados salvos. Até logo!")
                break
            else:
                print("Opção inválida. Tente novamente.")
