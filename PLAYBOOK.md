# Reconstruir a Régua do Humanoide

Você vai transformar um registro de fontes numa página de comparação que pode abrir localmente.

```text
Documentos dos fabricantes → dados/humanoides.csv → gerar.py → guia/regua.html
                                      └─────────────────────→ test_gerar.py
```

## Antes de começar

Python 3.10+ e navegador. Sem dependências externas ou custo de execução. Teste local em Linux e Python 3.12 em 22/12/2026.

## Arquivos

- `dados/humanoides.csv` guarda a amostra e os links.
- `gerar.py` confere campos e URLs, conta a aplicação de cada caso e escreve HTML.
- `test_gerar.py` verifica a amostra e casos de entrada.
- `guia/regua.html` é a saída em português para abrir no navegador.

## Da pasta vazia à página

1. 🧠 Crie uma pasta com `mkdir -p minha-regua/dados`. A partir de uma cópia deste repositório, copie `dados/humanoides.csv` para `minha-regua/dados/` e os arquivos `gerar.py` e `test_gerar.py` para `minha-regua/`. Entre nela com `cd minha-regua`.
2. ⚙️ Rode `python3 -m unittest -v`. A saída da amostra original termina em `Ran 3 tests` e `OK`.
3. ⚙️ Rode `python3 gerar.py`. A saída começa com `8 casos` e indica `guia/regua.html`.
4. 🧠 Abra a página. Confira quatro barras, oito linhas e oito perguntas. Use o link de evidência de cada caso quando precisar confirmar o contexto.

Para modificar a estrutura com um assistente, peça: “Leia gerar.py e dados/humanoides.csv. Mantenha a biblioteca padrão, preserve as fontes por linha e mostre como gerar o mesmo resultado em outra pasta. Verifique que preço é texto e preserve a moeda e a versão do produto.”

## Atualização e verificação

A atualização é manual. Use o cabeçalho existente e mantenha um caso único por nome de modelo na amostra. Para uma amostra diferente, atualize as contagens esperadas nos testes e atualize a data no template dentro de `gerar.py` e a expectativa correspondente no teste antes de executar a geração.

Se houver erro de cabeçalho ou quantidade de colunas, compare com a base original. Campos com vírgula precisam estar entre aspas no CSV. Use fontes HTTPS e mantenha a coluna `oferta` vazia quando não houver uma página complementar.
