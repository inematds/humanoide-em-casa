"""Gera uma tabela datada e um gráfico de contagem a partir do CSV local."""
import argparse
import csv
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
CAMPOS = (
    "modelo", "aplicacao", "tarefa", "ao_vivo", "edicao", "controle",
    "preco", "disponibilidade", "evidencia", "oferta",
)
TITULOS = (
    "Modelo", "Contexto", "Tarefa", "Ao vivo", "Edição", "Controle",
    "Preço público", "Disponibilidade",
)
PERGUNTAS = (
    "Qual era a tarefa inteira, do estado inicial ao resultado?",
    "O vídeo mantém a ação visível do início ao fim?",
    "O relógio ou a indicação de velocidade permite medir o tempo real?",
    "Há operador local ou remoto? A produção explica o papel dele?",
    "Quem arrumou o objeto e preparou o ambiente antes da tentativa?",
    "Quantas tentativas houve e quantas foram bem-sucedidas?",
    "Como o robô reage quando a peça cai ou muda de posição?",
    "O resultado se repete em outro lugar com objetos diferentes?",
)


def ler_dados(origem):
    with origem.open(encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, strict=True)
        if leitor.fieldnames != list(CAMPOS):
            raise ValueError("Cabeçalho inválido. Consulte dados/humanoides.csv.")
        linhas = list(leitor)
    if not linhas:
        raise ValueError("O CSV precisa de pelo menos um caso.")
    modelos = set()
    for numero, linha in enumerate(linhas, start=2):
        if None in linha or any(linha[campo] is None for campo in CAMPOS):
            raise ValueError(f"Linha {numero}: número de colunas inválido.")
        if any(not linha[campo].strip() for campo in CAMPOS[:-1]):
            raise ValueError(f"Linha {numero}: campo obrigatório vazio.")
        if linha["modelo"] in modelos:
            raise ValueError(f"Linha {numero}: modelo duplicado.")
        modelos.add(linha["modelo"])
        for campo in ("evidencia", "oferta"):
            if not linha[campo]:
                continue
            link = urlsplit(linha[campo])
            if link.scheme != "https" or not link.hostname:
                raise ValueError(f"Linha {numero}: {campo} deve ser um link HTTPS.")
    return linhas


def renderizar(linhas):
    contagem = Counter(linha["aplicacao"] for linha in linhas)
    grafico = "\n".join(
        f'<li>{escape(nome)} <meter min="0" max="{len(linhas)}" value="{total}" '
        f'aria-label="{escape(nome)}"></meter> <strong>{total}</strong></li>'
        for nome, total in sorted(contagem.items())
    )
    cabecalho = "".join(f"<th scope='col'>{titulo}</th>" for titulo in (*TITULOS, "Fontes"))
    corpo = []
    for linha in linhas:
        celulas = [f"<th scope='row'>{escape(linha['modelo'])}</th>"]
        celulas.extend(f"<td>{escape(linha[campo])}</td>" for campo in CAMPOS[1:8])
        links = [f'<a href="{escape(linha["evidencia"])}">Evidência</a>']
        if linha["oferta"]:
            links.append(f'<a href="{escape(linha["oferta"])}">Complemento / oferta</a>')
        corpo.append("<tr>" + "".join(celulas) + "<td>" + " · ".join(links) + "</td></tr>")
    perguntas = "".join(f"<li>{escape(pergunta)}</li>" for pergunta in PERGUNTAS)
    return f"""<!doctype html>
<html lang="pt-BR">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Régua do Humanoide</title>
<style>
  :root{{color-scheme:light dark;--accent:light-dark(#854d0e,#facc15);--line:light-dark(#c7c3bb,#494842)}}
  body{{font:1rem/1.6 system-ui,sans-serif;max-width:75rem;padding:1rem;margin:auto}}
  a{{color:var(--accent)}} section{{margin-block:2rem}}
  meter{{width:clamp(4rem,25vw,16rem);margin-inline:.5rem}}
  .tabela{{overflow:auto;border:1px solid var(--line);border-radius:.6rem}}
  table{{border-collapse:collapse;min-width:68rem}}
  caption{{text-align:left;font-weight:bold;padding:.75rem}}
  td,th{{border-bottom:1px solid var(--line);padding:.7rem;text-align:left;vertical-align:top}}
  li+li{{margin-top:.35rem}}
</style>
<header>
  <a href="./">Guia</a>
  <h1>Régua do Humanoide</h1>
  <p>Conferência de fontes em <time datetime="2026-12-22">22/12/2026</time>.
  Use a tabela para comparar a tarefa observada, a ajuda humana e a oferta comercial.</p>
</header>
<main>
  <section aria-labelledby="amostra">
    <h2 id="amostra">Distribuição dos {len(linhas)} casos por contexto</h2>
    <p>As barras contam as linhas desta seleção. A escala vai de zero até o total de casos.
    Use os links para conferir cada caso e a data da oferta. Preço anunciado pode excluir frete e impostos.</p>
    <ul>{grafico}</ul>
    <div class="tabela" role="region" aria-label="Comparação dos humanoides" tabindex="0">
      <table>
        <caption>Evidência, controle e disponibilidade por caso</caption>
        <thead><tr>{cabecalho}</tr></thead>
        <tbody>{"".join(corpo)}</tbody>
      </table>
    </div>
  </section>
  <section>
    <h2>Oito perguntas para conferir um vídeo de robô</h2>
    <ol>{perguntas}</ol>
    <p>Para cada resposta, anote o tempo do vídeo ou o link do relato. Se faltar evidência,
    marque “não confirmado”. Um corte pode esconder uma pausa. A ausência de um operador no
    quadro deixa em aberto a possibilidade de controle remoto. Veja se o fabricante declara o modo de controle.</p>
  </section>
</main>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=ROOT / "dados" / "humanoides.csv")
    parser.add_argument("--saida", type=Path, default=ROOT / "guia" / "regua.html")
    args = parser.parse_args()
    try:
        linhas = ler_dados(args.csv)
        args.saida.parent.mkdir(parents=True, exist_ok=True)
        args.saida.write_text(renderizar(linhas), encoding="utf-8")
    except (OSError, UnicodeError, csv.Error, ValueError) as erro:
        parser.exit(2, f"Erro: {erro}\n")
    print(f"{len(linhas)} casos → {args.saida}")


if __name__ == "__main__":
    main()
