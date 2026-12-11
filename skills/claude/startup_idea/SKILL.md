---
name: startup_idea
description: Rozpracuj startupový nápad v Notionu podle šablony v Business / Startup ideas (Lean Canvas, SWOT, konkurence, obtížnost, sales)
argument-hint: <popis nápadu>
---
Rozpracuj startupový nápad v Notionu (MCP Notion, nástroje `notion-*` načti přes ToolSearch): $ARGUMENTS

Pevná ID (nehledej je znovu, jen když fetch selže):
- Šablona: „Šablona analýzy startupového nápadu“ `4116c7cc-9c27-8134-aa69-c542e542569f`
  - 01 · Lean Canvas `4116c7cc9c27814dad5afc61ea36121d`
  - 02 · SWOT `4116c7cc9c278148ac56ca75bf7ed572`
  - 03 · Konkurence a alternativy `4116c7cc9c27813b9265cc589cc69553`
  - 04 · Obtížnost realizace `4116c7cc9c27817f98b0e8e536d51266`
  - 05 · Sales — ICP, buyer persony a scorecard `4116c7cc9c278138911cd3b8d92f3ac9`
- Rodič nových nápadů: „Business / Startup ideas / New“ `4116c7cc-9c27-8054-8d8c-f2b56e828a2c`
- Vzor hotové analýzy: „Smart Housing Alerts“ `4156c7cc9c278100a59edd509a3b958e`

Postup:
1. Když v argumentech chybí nápad, zeptej se na něj a skonči. Když je nápad velmi stručný, polož nejvýš 3 otázky (segment, geografie, omezení zakladatele); jinak neznámé věci zapiš jako otevřené otázky a pokračuj.
2. Hledej v Notionu (`notion-search`), jestli podobný nápad už pod „Startup ideas“ není. Když ano, ukaž odkaz a zeptej se, zda ho doplnit, nebo založit nový.
3. Fetchni šablonu a všech 5 podstránek. Ber jejich aktuální strukturu, ne paměť; šablona se může měnit. Šablonu nikdy nepřepisuj.
4. Rozpracuj nápad podle pokynů v šedých 🤖 calloutech šablony. Když je nápad vágní, použij skill `idea-refine` (nástroj Skill) k zúžení na první segment a MVP. Veřejné zdroje (konkurence, ceny, regulace) ověř přes WebSearch/WebFetch, každý s odkazem a datem kontroly.
5. Pravidla obsahu:
   - Česky, stručně, konkrétně. U každého tvrzení rozliš **fakt** (se zdrojem), **odhad** (s předpoklady) a **hypotézu**.
   - Nevymýšlej čísla, velikost trhu, ceny, konkurenty, citace ani aktiva zakladatele. Chybějící údaj napiš jako „neověřeno“ a navrhni, jak ho ověřit.
   - Skóre (SWOT dopad, obtížnost 1–5, ICP scorecard) vždy zdůvodni; bez důkazu ho označ jako předběžné nebo „?“.
6. Vytvoř stránky (`notion-create-pages`, Notion-flavored Markdown):
   - Hlavní stránka pod rodičem „New“: titul = krátký název nápadu, ikona = vhodné emoji, obsah = kopie hlavní stránky šablony **bez** 🤖 calloutu s pokyny, vyplněná (souhrnný callout, Rychlý verdikt, První validační krok, Vstupy, Zdroje a změny, Historie rozhodnutí s dnešním datem).
   - Volitelně `00 · Původní popis nápadu` s doslovným textem z argumentů.
   - Pod hlavní stránku podstránky `01 · Lean Canvas` až `05 · Sales — ICP, buyer persony a scorecard` se stejnými ikonami, nadpisy, tabulkami a pořadím jako šablona, bez 🤖 calloutů, s vyplněnými placeholdery.
   - Hlavní stránku plň až po podstránkách, ať verdikt odpovídá jejich obsahu.
7. Fetchni hlavní stránku a ověř, že má všech 5 podstránek a nezůstaly v ní placeholdery `[...]` z šablony.
8. Vrať odkaz na hlavní stránku, doporučení z Rychlého verdiktu a seznam nejdůležitějších neověřených domněnek.
