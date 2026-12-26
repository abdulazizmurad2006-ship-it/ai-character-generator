---
name: country-powerpoints
description: Creates two detailed PowerPoint (.pptx) files about a country - one on the country as a whole (founding, history, every ruler, culture, traditions, clothes, food) and one on its regions and cities. Use when the user names a country, nationality or language and asks for a PowerPoint, e.g. "create a PowerPoint for Russian", "make the Chinese one", "PowerPoint about Japan".
---

# Country PowerPoints

The user names a country, nationality or language. Always produce **two** .pptx files.

"Russian" means Russia and "Chinese" means China. Ask which country only when the
word fits several with no obvious main one (e.g. "Arabic"); otherwise go ahead.

## File 1: `<Country>-1-Country.pptx` - the entire country

1. **Overview**: map position, capital, population, area, languages, currency, government today.
2. **Founding**: how, when and by whom the country was founded, and what was there before.
3. **History**: each major era in order, with a timeline.
4. **Rulers**: every king, queen, emperor or equivalent, in order, grouped by dynasty.
   Where the monarchy ended or never existed, continue with the heads of state who
   actually governed, up to today. For each ruler:
   - when their rule began and ended
   - when they died, and how
   - how they ruled (style, policies, reforms, wars)
   - what the country was like under them
   - the main events of their time
5. **Development**: how the country grew and changed into what it is today
   (economy, society, technology, borders, politics).
6. **Culture and traditions**: customs, holidays, religion, arts, music, etiquette.
7. **Clothes**: traditional dress and what people wear now.
8. **Food**: main dishes, drinks and eating customs.
9. **Sources**.

Do not drop rulers to save space. Give important rulers their own slide; for short or
poorly recorded reigns, use tables that still cover every point above.

## File 2: `<Country>-2-Cities-and-Regions.pptx` - every region and city

Follow the country's real administrative structure (provinces, oblasts, states...).
Start with an overview of how it is divided, then one section per region. Cover every
top-level region, and inside each one its cities. For each region and city:

- languages and dialects spoken
- food
- clothes
- culture and traditions
- the people who live there and their ethnic groups (with percentages when published)
- way of living (work, housing, pace of life)
- usual temperature (typical summer and winter, in °C)
- population (with the year)
- area in km²

Give each region's capital and each major city its own slides. If a country has too many
cities for that, put the rest in per-region tables with population, area, temperature,
languages, ethnic groups and a note on what is distinctive. State in the deck and in the
reply which cities were included and the cut-off used; never imply full coverage
that is not there. End with sources.

## Accuracy

- Research with web search; do not rely on memory for dates, deaths, populations or areas.
- Never invent a value. Write "not recorded" or "no published figure" when that is the case.
- Where historians disagree (causes of death, legendary rulers, founding dates), say so.
- Where a city has no distinct clothes, food or language, say it shares the region's.
- Say whether an area or population is for the city proper or the metropolitan area.
- Mark disputed territories as disputed. Avoid ethnic stereotypes.

## Building the files

- Use the pptx skill if available, otherwise python-pptx.
- Write in English unless the user asks for another language.
- Use one consistent design across both files, with section dividers, tables, timelines
  and charts. Keep slides readable: split long content over more slides and put extra
  detail in the speaker notes.
- Save to `presentations/<Country>/`.
- Before delivering, convert to PDF with `soffice --headless --convert-to pdf`, render with
  `pdftoppm`, and look at the slides for overflowing or overlapping text. Check the ruler
  list and region list against a source for omissions.
- Send both files to the user, with a short note on any gaps or uncertain facts.
