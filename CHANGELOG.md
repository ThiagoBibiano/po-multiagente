# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/);
o projeto segue [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não publicado]

### Adicionado

- Perfil `gemini-3.5-flash` e escolha do modelo no notebook do Colab (campo
  *modelo*, com o `gemini-3.5-flash-lite` como padrão); `iniciar` já aceitava
  o perfil como argumento.

### Adicionado

- Fundação do repositório (F0): pacote `po_multiagente` em layout `src/`,
  camadas com contratos de importação (import-linter), ruff, mypy estrito,
  pytest com hypothesis, pre-commit e CI.
- Objetos de domínio: quadro de especificação, requisitos, fontes de dados e
  origem, solicitações de tratamento, representação intermediária do modelo,
  resultado do solver e parecer do Validador.
- CLI mínima (`po-multiagente --versao`).
- ADR-001 a ADR-010.
- Núcleo determinístico (F1):
  - `dados`: leitura somente leitura de CSV (separador e notação numérica
    detectados) e XLSX (uma fonte por aba), inventário com SHA-256, conferência
    de integridade e ligação de valores com o motivo do tratamento necessário;
  - `modelo`: gramática da mini-linguagem, compilação com erros localizados,
    instanciação do modelo neutro, checagem de unidades e formulação em LaTeX;
  - `solver`: contrato `SolverBackend`, registro por entry points, adaptador
    PuLP/CBC 2.10.3 e suíte de conformidade;
  - `validacao`: sinais S1 a S5, com localização de inviabilidade e ilimitação.
- Documentação da mini-linguagem (`docs/gramatica.md`).
- `po-multiagente validar-instancia`: confere a referência de uma instância
  (esquemas, compilação, ligação, sinais, valor objetivo ou status esperado).
- `Origem.filtros` (célula de tabela longa), `Conjunto.subconjunto_de`,
  `Variavel.requisitos` e fontes em vários diretórios.
- Agentes e orquestração (F2): porta de LLM com adaptador para a API de
  Respostas (gpt-6-luna), esquema estrito derivado do domínio, gravação e
  reprodução de chamadas; Interpretador, Modelador, Gerador-Executor,
  Validador e Explicador; grafo LangGraph com e sem Validador, interrupções
  para tratamento de dados e perguntas ao usuário; comando `calibrar`, com
  respondedor simulado e métricas dos critérios 2 e 3.
- Perfil `sabiazinho-4` (Maritaca), para testes iniciais de baixo custo: o
  perfil passa a definir o endpoint (`url_base`), a variável da chave
  (`variavel_chave`) e a moeda dos preços; `calibrar --perfil` escolhe o
  modelo.
- Recusa do provedor por saída fora do esquema (a Maritaca confere a saída
  estrita no servidor e devolve erro 400) vira erro de formato, com nova
  tentativa do agente (ADR-008); o cassete grava e reproduz a recusa.
- Saída cortada no limite de tokens (`max_tokens_reached` na Maritaca,
  `incomplete` por `max_output_tokens` na OpenAI) também vira erro de
  formato, com motivo curto no lugar do texto parcial.
- API de Chat Completions no adaptador (`api: chat` no perfil) e nível de
  serviço (`nivel_servico`); perfil `sabiazinho-4-flex`, a metade do preço.
  Cada chamada registra o nível que o provedor informa ter aplicado.
- Perfil `gemini-3.5-flash-lite` (Google, endpoint compatível com a OpenAI),
  no nível gratuito; é o perfil padrão e o modelo do experimento (ADR-014),
  no lugar do gpt-6-luna.
- Prompts congelados após a conferência (28/09/2026): um teste confere o
  hash de cada um.
- Interface mínima (F4): `Assistente`, que conduz a sessão sem depender do
  Gradio, e interface Gradio em etapas (descrever, esclarecer, conferir,
  resultado), com o piloto da marcenaria como exemplo; `iniciar()` lê a chave
  dos Secrets do Colab; extra `po-multiagente[interface]`; notebook
  `notebooks/colab.ipynb`.
- Interface: andamento de cada agente ao vivo e tempo total; textos voltados
  ao usuário final (como funciona, dicas de descrição e planilhas), com os
  artefatos técnicos numa seção recolhida. A `Sessao` avisa cada nó que começa.

- Resposta mais legível: destaque com a situação e o valor do objetivo,
  plano recomendado em tabela (só decisões diferentes de zero), selo da
  conferência e ZIP para baixar (solução em CSV, formulação, explicação e
  artefatos). Nos detalhes técnicos, decisões em tabela cruzada com totais,
  modelo com legenda e origem de cada dado, conferências como lista de
  verificação e o entendimento do pedido em texto; o JSON bruto fica
  recolhido.

- No Colab, a saída da célula fala com o usuário: uma frase com link para
  abrir a interface em nova aba e a interface embutida com 900 px de altura,
  no lugar das mensagens do Gradio para desenvolvedores. O endereço vem de
  `google.colab.kernel.proxyPort`, sem a função `serve_kernel_port_as_window`,
  que o Colab avisa estar em descontinuação.

- Avaliação (F6): critério 1 por componente (`avaliacao.formulacao`), que
  compara os modelos instanciados, identifica as variáveis pelos membros e
  não pelos nomes, normaliza as restrições e aceita equivalências conferidas
  pelo solver; maioria entre repetições, McNemar exato, recortes por faixa,
  origem, família e classe, critério 4, categoria sugerida das falhas e
  tabelas `.tex` (`avaliacao.resultados`).
- CLI: `experimento` (todas as instâncias, duas configurações, três
  repetições) e `avaliar` (reavalia uma pasta de execuções). O executor
  retoma um lote interrompido a partir das execuções já gravadas.
- `Medida` registra faixa, origem e o critério 1.
- Dossiê de cada execução (F3, `rastreabilidade`): pedido, quadro, modelo
  em JSON e LaTeX, solução e log do solver, validações, explicação com a
  procedência dos números, chamadas ao modelo de linguagem, configuração,
  versões e hash de cada planilha no início e no fim. Sai como ZIP com
  `index.html`, no download da interface e em `dossies/` de cada lote do
  experimento.

- Interface de chat (`iniciar(interface="chat")`): o mesmo fluxo em forma de
  conversa, com pedido e planilhas em uma ou várias mensagens, andamento ao
  vivo, solicitações e conferência do resultado como perguntas (com respostas
  rápidas), alertas de ambiguidade com a leitura adotada, ajuste do pedido
  depois da resposta e detalhes técnicos recolhidos. A lógica fica em
  `interface.conversa`, sem Gradio; agentes, grafo e instruções não mudam.
- Planilha opcional no chat (ADR-015): sem planilhas, o agente Organizador
  monta tabelas com os números escritos na conversa (cada número conferido por
  código contra o texto do usuário), o usuário as confere e confirma, corrige
  ou anexa as próprias; o que falta vira pergunta. A caixa do chat aceita
  qualquer anexo e lê `.txt`/`.md` como descrição.
- Limites e preços-sombra: o resultado do solver traz o uso de cada restrição
  e, em PL, os custos reduzidos (além dos preços-sombra, que já vinham). As
  duas interfaces ganham a seção "Limites e preços-sombra" (uso, limite,
  folga, preço-sombra e custo reduzido das decisões em zero; em PLIM, só uso
  e folga, com o motivo), e o ZIP, `restricoes.csv` e a coluna
  `custo_reduzido` em `solucao.csv`. O Explicador e as instruções não mudam.

### Corrigido

- Chat no Colab: as tabelas montadas não abriam nem baixavam pelo chat (o link
  de arquivo passa pelo proxy do Colab). Agora cada tabela aparece também como
  texto para copiar, e os arquivos oferecidos (tabelas e ZIP do resultado)
  ganham uma cópia em `/content/po-multiagente/`, visível no painel de arquivos.
- S5: a folga de cada restrição acompanha o maior termo, e não só o lado
  direito. Numa razão compilada como `C - k*N <= 0`, o erro de arredondamento
  do solver (da ordem de 1e-5) reprovava um modelo correto.
- "Carregar exemplo" no Colab: o Gradio recusava os arquivos do exemplo, que
  ficam dentro do pacote instalado (`dist-packages`); agora saem como cópias
  numa pasta temporária.
- Erro de referência não declarada lista também as declaradas (por exemplo,
  `Conjuntos sem declaração: produto (declarados: PRODUTOS)`), para que a
  nova tentativa do agente saiba com o que substituí-la.
- Prompt do Modelador: `indices` e `para_todo` recebem o `id` do conjunto,
  nunca o nome do índice, com exemplo.
- Prompt do Modelador: tabela do que a linguagem não tem (`if`, funções,
  pares, `and`) e da forma equivalente em cada caso.
- `Verificacao.confirmacao`: o S5 pergunta ao usuário, em vez de reprovar,
  quando o valor objetivo coincide com uma cota trivial (ADR-011).
