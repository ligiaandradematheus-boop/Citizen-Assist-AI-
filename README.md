# Citizen Assist AI — o assistente que aprende

**Aluna:** Lígia de Andrade Matheus  
**RM:** 568973  
**Tema:** Serviços públicos digitais e cidadania no Brasil

## Descrição
Programa de terminal em Python que consulta uma base local de orientações públicas, considera sinônimos na busca, permite aprender palavras-chave com confirmação do usuário e registra os acessos.

As respostas foram limitadas às informações publicadas nas páginas oficiais indicadas no campo `fonte` de cada orientação. O programa não substitui os canais oficiais e não solicita dados pessoais.

## Estrutura
```text
citizen-assist-ai/
├── README.md
├── main.py
├── orientacao.py
├── base_conhecimento.py
├── assistente.py
└── data/
    ├── base_conhecimento.json
    ├── sinonimos.json
    └── relatorio.csv  (gerado ao exportar)
```

## Como executar
1. Instale Python 3.10 ou superior.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta `citizen-assist-ai`.
4. Execute:
   ```bash
   python main.py
   ```
O projeto utiliza somente a biblioteca padrão do Python. Não precisa instalar pacotes externos.

## Funcionalidades
- Carregamento e salvamento dos dois arquivos JSON.
- Três classes com composição: `Assistente` possui uma `BaseConhecimento`, que contém objetos `Orientacao`.
- Normalização de texto (minúsculas, sem acentos e sem pontuação).
- Busca pontuada: palavra-chave (+3), equivalência por sinônimo (+2 por correspondência) e palavra do título (+1).
- Confiança ALTA (6 ou mais), MÉDIA (3 a 5) e retorno de não encontrado abaixo de 3.
- Navegação por categorias e aprendizado de até três palavras candidatas, sempre com confirmação.
- Contagem de acessos, relatório e exportação CSV.
- Recusa de perguntas com `@` ou com sequência de 8 ou mais dígitos.

## Classes
- `Orientacao`: representa cada registro e implementa `exibir()`, `registrar_acesso()`, `adicionar_palavra_chave()` e `para_dict()`.
- `BaseConhecimento`: carrega, salva, pontua, busca, identifica palavras novas e gera ranking.
- `Assistente`: controla o menu, conversa com a pessoa, navega pelas categorias, aprende, mostra relatório e exporta CSV.

`para_dict()` converte cada objeto `Orientacao` de volta em dicionário. Assim, `BaseConhecimento.salvar()` consegue serializar os objetos para JSON.

## Fontes oficiais usadas
- Conta gov.br: https://www.gov.br/pt-br/servicos/criar-sua-conta-gov.br
- Carteira de Trabalho Digital: https://www.gov.br/pt-br/servicos/obter-a-carteira-de-trabalho
- Título eleitoral (TSE): https://www.tse.jus.br/servicos-eleitorais/titulo-eleitoral/autoatendimento-eleitoral
- Meu SUS Digital: https://www.gov.br/saude/pt-br/composicao/seidigi/meususdigital/perguntas-e-respostas/cidadao
- Cadastro Único: https://www.gov.br/pt-br/servicos/inscrever-se-no-cadastro-unico-para-programas-sociais-do-governo-federal
- Bilhete Único (SPTrans): https://www.sptrans.com.br/perguntas-e-respostas/?sobre=bilhete-unico

## Observações
A base pode ser ampliada editando `data/base_conhecimento.json` e `data/sinonimos.json`. As palavras aprendidas são gravadas no JSON ao confirmar o aprendizado. O arquivo `data/relatorio.csv` é criado quando a opção de exportação é selecionada.
