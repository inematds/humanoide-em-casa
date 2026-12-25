# Régua do Humanoide

[![Régua do Humanoide](guia/assets/banner.jpg)](https://inematds.github.io/humanoide-em-casa/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer saber quando um robô poderá dobrar a roupa na sua casa. A Régua do Humanoide reúne oito casos e mostra como cada tarefa foi demonstrada, qual ajuda humana foi declarada e se existe preço público. Abra a tabela e leve as oito perguntas para o próximo vídeo que você assistir. Basta um navegador.

## Guia de uso

- [Trilha](https://inematds.github.io/humanoide-em-casa/guia/)
- 🎬 Vídeo: https://www.youtube.com/watch?v=_wnRA-iteHk (Short, 47 s)
- 🎬 Vídeo: https://www.youtube.com/watch?v=0gyZfq7FDUQ (Short, 44 s)
- 🎬 Vídeo: https://www.youtube.com/watch?v=KLzKQ0qbGa4 (explicativo, 2 min 50 s)
- [Tabela, gráfico e oito perguntas](https://inematds.github.io/humanoide-em-casa/guia/regua.html)
- [Playbook](PLAYBOOK.md)
- Kit local neste repositório.

## Base da régua

Cada linha de [dados/humanoides.csv](dados/humanoides.csv) traz uma fonte e indica a aplicação, a tarefa, a demonstração presencial, o que se sabe sobre a edição, a forma de controle, a oferta e o preço encontrado. O gráfico conta casos desta seleção. A conferência das fontes ocorreu em 22/12/2026. Os preços são de versões e modalidades diferentes. “Não encontrado” descreve as fontes consultadas na data.

## Quanto custa

Nada: o guia, a tabela e o kit são gratuitos e abrem no navegador, sem cobrança por uso. A IA é opcional: se quiser ajuda para comparar os casos, você cola o pedido pronto no assistente que já usa, e vale o limite do seu plano. O kit não inclui robô.

- **🧠 IA:** Opcional. Lê o repositório, compara os casos e monta uma lista para você preencher. Também pode ajudar a mudar o kit. Gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O navegador abre a tabela, o gráfico e as oito perguntas. O Python confere a base, gera a página e roda os testes no seu computador, sem gastar IA.

## O que vem no kit

Este kit serve para você avaliar quanto falta para um humanoide dobrar a roupa na sua casa, conferindo tarefa, controle, ambiente, repetição e oferta em vez de confiar só no vídeo. Para isso, você recebe:

**As peças principais**

- **[Base com oito casos de robôs](dados/humanoides.csv)**: reúne tarefa, controle, preço achado e disponibilidade de cada robô, com link da fonte, conferidos em 22/12/2026.
- **[Oito perguntas para conferir um vídeo](gerar.py)**: mostra o que checar na demonstração: cortes, tempo real, operador, preparo do ambiente, tentativas e repetição.
- **[Gerador da página da régua](gerar.py)**: lê a base e monta uma página em português com a tabela, as perguntas e um gráfico de casos por contexto.
- **[Conferência da base](gerar.py)**: recusa campo obrigatório vazio, robô repetido e link que não seja HTTPS (endereço seguro), e avisa qual é o erro.

**O que vem junto**

- **[Playbook para montar do zero](PLAYBOOK.md)**: explica como refazer a régua em outra pasta e atualizar os casos, com um pedido pronto para a sua IA.
- **[Três testes automáticos](test_gerar.py)**: confere se a página sai com oito casos e oito perguntas e se link inválido ou robô repetido é recusado.

## Instalação técnica

Python 3.10 ou superior, somente biblioteca padrão. Conferido nesta máquina com Python 3.12.3 no Linux em 22/12/2026. A geração é local e gratuita.

```sh
python3 -m unittest -v
python3 gerar.py
```

Os três testes cobrem a base, as contagens e o gráfico, as oito perguntas, texto com marcas de HTML, URLs inválidas e linhas duplicadas. Abra `guia/regua.html` no navegador. A saída do kit é em português. Para usar outros caminhos, rode `python3 gerar.py --help`.

## O processo, do início ao fim

1. 🧠 Consulte as fontes nas colunas `evidencia` e `oferta` e registre as informações em `dados/humanoides.csv`.
2. ⚙️ Valide e gere a página com `python3 gerar.py`. A saída informa a contagem e o caminho.
3. ⚙️ Rode `python3 -m unittest -v` para conferir a leitura e a montagem.
4. 🧠 Abra `guia/regua.html`, confira o gráfico e a tabela. Use as oito perguntas ao assistir a um vídeo.

## Self-learning

Para cada novo caso, registre a versão e o ambiente da tarefa. Quando a fonte omitir cortes ou intervenções, conserve a informação como pendente.

## Lessons

Separe modo de controle, formato da demonstração e estágio comercial. Eles podem mudar de um ensaio para outro no mesmo robô.
