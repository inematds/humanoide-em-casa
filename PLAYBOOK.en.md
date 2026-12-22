# Rebuild the Régua do Humanoide

You’ll turn a source register into a comparison page you can open locally.

```text
Manufacturer documents → dados/humanoides.csv → gerar.py → guia/regua.html
                                      └─────────────────────→ test_gerar.py
```

## Before you begin

You’ll need Python 3.10+ and a browser. There are no external dependencies or costs to run it. Tested locally on Linux with Python 3.12 on December 22, 2026.

## Files

- `dados/humanoides.csv` stores the sample and its links.
- `gerar.py` validates fields and URLs, tallies cases by application, and writes HTML.
- `test_gerar.py` checks the sample and tests different inputs.
- `guia/regua.html` is the Portuguese-language output you can open in your browser.

## From an empty folder to a comparison page

1. 🧠 Create a folder with `mkdir -p minha-regua/dados`. From a copy of this repository, copy `dados/humanoides.csv` to `minha-regua/dados/` and copy `gerar.py` and `test_gerar.py` to `minha-regua/`. Change into the folder with `cd minha-regua`.
2. ⚙️ Run `python3 -m unittest -v`. The output for the original sample ends with `Ran 3 tests` and `OK`.
3. ⚙️ Run `python3 gerar.py`. The output starts with `8 casos` and shows `guia/regua.html`.
4. 🧠 Open the page. Check that it has four bars, eight rows, and eight questions. Use each case’s evidence link when you need to confirm the context.

To modify the structure with an assistant, ask “Read gerar.py and dados/humanoides.csv. Keep using the standard library, preserve the sources for each row, and show me how to generate the same result in another folder. Verify that prices are stored as text and preserve the currency and product version.”

## Updating and verifying

Update the sample manually. Use the existing header and keep one case per model name. If you use a different sample, update the expected counts in the tests and update the date in the template inside `gerar.py` and the corresponding test expectation before running the generator.

If you get a header or column count error, compare your CSV with the original. CSV fields containing commas must be enclosed in quotes. Use HTTPS sources and leave the `oferta` column blank when there is no supplementary page.