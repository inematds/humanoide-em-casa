# Régua do Humanoide

[![Régua do Humanoide](guia/assets/banner-en.jpg)](https://inematds.github.io/humanoide-em-casa/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You want to know when a robot will be able to fold laundry in your home. Régua do Humanoide brings together eight cases and shows how each task was demonstrated, what human assistance was disclosed, and whether a price is publicly available. Open the table and use the eight questions the next time you watch a video. All you need is a browser.

## User guide

- [Learning path](https://inematds.github.io/humanoide-em-casa/guia/en/)
- 🎬 Video: https://www.youtube.com/watch?v=_wnRA-iteHk (Short, 47 s, in Portuguese)
- 🎬 Video: https://www.youtube.com/watch?v=0gyZfq7FDUQ (Short, 44 s, in Portuguese)
- 🎬 Video: https://www.youtube.com/watch?v=KLzKQ0qbGa4 (explainer, 2 min 50 s, in Portuguese)
- [Table, chart, and eight questions (in Portuguese)](https://inematds.github.io/humanoide-em-casa/guia/regua.html)
- [Playbook](PLAYBOOK.en.md)
- Local kit in this repository.

## Source data

Each row in [dados/humanoides.csv](dados/humanoides.csv) lists a source and records the application, the task, the in-person demonstration, what is known about editing, the control method, the commercial offer, and any price found. The chart counts cases in this selection. The sources were checked on December 22, 2026. Prices apply to different versions and offer types. “Não encontrado” refers to the sources checked on that date.

## How much it costs

Nothing: the guide, the table, and the kit are free and open in your browser, with no usage fees. AI is optional: if you want help comparing the cases, you paste the ready-made prompt into the assistant you already use, and your plan's limit applies. The kit doesn't include a robot.

- **🧠 AI:** Optional. It reads the repository, compares the cases, and puts together a list for you to fill in. It can also help you change the kit. Uses your plan's limit.
- **⚙️ Software, no AI:** The browser opens the table, the chart, and the eight questions. Python checks the dataset, builds the page, and runs the tests on your computer, without using any AI.

## What’s in the kit

This kit helps you assess how close humanoid robots are to folding laundry in your home. Use it to check the task, how the robot was controlled, the setting, whether the robot repeated the task, and what’s on offer. Here’s what you get:

**Main components**

- **[Dataset with eight robot cases](dados/humanoides.csv)**: lists the task, how the robot was controlled, any price found, and availability for each robot, with source links and information checked on December 22, 2026.
- **[Eight questions to help you evaluate a video](gerar.py)**: shows what to check in the demonstration, including cuts, whether it runs in real time, operator involvement, how the setting was prepared, how many attempts were made, and whether the robot repeated the task.
- **[Scorecard page generator](gerar.py)**: reads the dataset and builds a Portuguese-language page with the table, the eight questions, and a chart showing how many cases fall into each setting.
- **[Dataset validation](gerar.py)**: rejects blank required fields, duplicate robot entries, and links that don’t use HTTPS, and tells you what went wrong.

**Also included**

- **[Playbook for building from scratch](PLAYBOOK.en.md)**: explains how to rebuild the scorecard in another folder and update the cases, with a ready-to-use prompt for your AI assistant.
- **[Three automated tests](test_gerar.py)**: check that the generated page contains eight cases and eight questions and that validation rejects invalid links and duplicate robot entries.

## Technical setup

Python 3.10 or later is required, using only the standard library. Verified on this machine with Python 3.12.3 on Linux on December 22, 2026. The page is generated locally at no cost.

```sh
python3 -m unittest -v
python3 gerar.py
```

The three tests cover the dataset, the counts and chart, the eight questions, text containing HTML markup, invalid URLs, and duplicate rows. Open `guia/regua.html` in your browser. The kit generates the page in Portuguese. To use different paths, run `python3 gerar.py --help`.

## The process from start to finish

1. 🧠 Check the sources in the `evidencia` and `oferta` columns and record the information in `dados/humanoides.csv`.
2. ⚙️ Validate the data and generate the page with `python3 gerar.py`. The output reports the count and the path.
3. ⚙️ Run `python3 -m unittest -v` to verify that the data is read and the page is generated correctly.
4. 🧠 Open `guia/regua.html` and check the chart and table. Use the eight questions when you watch a video.

## Self-learning

For each new case, record the robot version and the setting in which the task was performed. If the source omits details about cuts or interventions, leave those details pending.

## Lessons

Track the control method, demonstration format, and commercial stage separately. They can vary from one trial to the next, even for the same robot.