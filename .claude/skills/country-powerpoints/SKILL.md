---
name: country-powerpoints
description: Creates two detailed PowerPoint (.pptx) files about a country - one on the country as a whole (founding, full history with wars and dark periods, every ruler and the popular figures of each reign, today's politicians and parties, holidays and why they are celebrated, culture, clothes, food) and one on its regions and cities, with names also in the country's own language. Use when the user names a country, nationality or language and asks for a PowerPoint, e.g. "create a PowerPoint for Russian", "make the Chinese one", "PowerPoint about Japan".
---

# Country PowerPoints

The user names a country, nationality or language. Always produce **two** .pptx files.

"Russian" means Russia and "Chinese" means China. Ask which country only when the
word fits several with no obvious main one (e.g. "Arabic"); otherwise go ahead.

## File 1: `<Country>-1-Country.pptx` - the entire country

1. **Overview**: map position, capital, population, area, languages, currency, government today.
2. **Founding**: how, when and by whom the country was founded, and what was there before.
3. **History**: the whole history, event by event, not only a timeline. Open each era with a
   timeline, then give every major event its own page: when, why, what happened, what it cost,
   what it changed, and what is disputed.
   - Cover wars, conquests, revolts, revolutions, reforms, famines, disasters and recent history up to today.
   - Give the Second World War its own section wherever the country was involved: how it entered,
     the main battles, life at home, crimes suffered and committed, the dead, and the aftermath.
   - Tell dark periods honestly: purges, secret police, spy hunts, camps, massacres, deportations,
     slavery, colonial rule. Explain who was accused, why, and what happened to them.
   - Give disputed death tolls as ranges, and say when the country and others tell it differently.
4. **Rulers**: every king, queen, emperor or equivalent, in order, grouped by dynasty.
   Where the monarchy ended or never existed, continue with the heads of state who
   actually governed, up to today. For each ruler:
   - when their rule began and ended
   - when they died, and how
   - how they ruled (style, policies, reforms, wars)
   - what the country was like under them
   - the main events of their time
   - their whole life: birth, family, childhood, path to power, marriage and children, last years, death
   - the popular figures of their time (see below)

   **Popular figures (required for every country).** After each ruler, cover all the well-known
   people who were active during that reign: writers, artists, musicians, scientists, thinkers,
   religious figures, explorers, generals, politicians, rebels, athletes, and women as well as men.
   - Tell each person's entire life in detail: birth and family, youth and education, rise, main
     achievements, relationship with the ruler, later years, and when and how they died.
   - Give each important figure their own page, placed directly after the ruler of the time when
     they mattered most. If they lived under several rulers, name the others on the page.
   - If no well-known figure is recorded for a short or poorly documented reign, say so; never
     invent one. Say which figures were chosen, and do not claim the list is complete.
   - Include controversial figures and describe them neutrally. Mark legends as legends.
   - **Check who is missing before finishing.** Go field by field (writers, painters, composers, scientists,
     explorers, inventors, commanders, revolutionaries, saints, actors, directors, singers of every style,
     comedians, television hosts, athletes, business people, dissidents) and era by era up to this year, and
     compare with "greatest people" polls. Ask whom an ordinary person there would name. Give the best known a
     full page and put the rest in tables with name, name in the country's language, years and "known for".
5. **Politics today** (current on the day of making, checked by web search, with the date stated):
   - how power really works, and how free elections, courts and media are
   - the leader's circle: who they are, how they know the leader, and what they control, with a life page for
     each main person; family, business friends, and those who fell from favour
   - the whole government, parliament leaders, top courts, security and central bank, and every regional leader
   - **every political party**: a page for each one in parliament (founded, leader, aims, last result), tables for
     all other registered parties and for banned or merged ones, and a chart of the last election
   - the opposition, including those in prison or exile
   - Keep it neutral. Mark rumours as "reported" or "not proved", and officials in occupied land as disputed.
6. **Development**: how the country grew and changed into what it is today
   (economy, society, technology, borders, politics).
7. **Culture and traditions**: customs, religion, arts, music, etiquette, and **holidays**.
   For each holiday give the date, why it is celebrated and where it comes from, how people
   celebrate it, and what they say to each other. Give each major holiday its own page. Put the rest in
   tables: public holidays, religious and folk days, memorial and professional days, and the holidays of minority peoples.
8. **Clothes**: traditional dress and what people wear now.
9. **Food**: main dishes, drinks and eating customs.
10. **Sources**.

Do not drop rulers or popular figures to save space. Give important rulers their own slide; for short or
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

### Locator maps (required in file 2)

Every region and city section shows a map of the **whole country** with the place being
discussed highlighted:

- **Map style**: every region outlined with a thin light border, the country in one mid tone, and
  the highlight in a strongly contrasting colour. Colours can follow the deck's palette as
  long as these stay easy to tell apart.
- **Never show neighbouring countries**, not even faintly. Draw only the country the deck is
  about, on the plain slide background, with no sea colour. This includes zoomed insets.
- `locator_map.py` beside this file draws the region maps in this style (needs matplotlib,
  shapely and pyproj). `samples/primorsky-krai-map.png` shows the result. With `--city`
  it adds a zoomed inset with the city filled in (`samples/vladivostok-map.png`). Select regions by code using `--list`, and check
  that each code is the right place: for Russia the data swaps Moscow city (`RU-MOS`) and
  Moscow Oblast (`RU-MOW`), and Crimea and Sevastopol (`UA-43`, `UA-40`) go in `--disputed`.
- Region: fill its real boundary in the accent colour, with the other regions in the plain country colour.
- City: fill the city's own area in the strong accent colour, with its region in a lighter
  tint of the same colour and the rest in the plain country colour. Label it by name.
- **Never mark a place with a circle, ring, dot or pin.** Highlight by colouring the
  actual shape of the area.
- If the city is too small to see at country scale, keep the region highlighted on the
  country map and add a zoomed inset of the region with the city's shape filled in.
- Keep the map in the same position, size and style on every profile, so only the
  highlight changes. For cities covered only in tables, fill and label
  their areas together on their region's map.
- Draw maps from real boundary data, never freehand or with an image generator. Natural
  Earth works: `ne_10m_admin_1_states_provinces` and
  `ne_10m_urban_areas` in `geojson/` of github.com/nvkelso/natural-earth-vector. For city
  boundaries, try the ADM2/ADM3 files of github.com/wmgeolab/geoBoundaries first, then the
  urban areas. If neither has the city, highlight the smallest district containing it and
  say so in the caption.
  Check its regions against the current official list, as it can be out of date.
- Use a projection that suits the country, and handle ones crossing the 180° meridian
  (e.g. Russia) so they are not split. Show disputed borders as disputed. Credit the data.
- When checking the slides, confirm each highlight matches the place named on its slide.

## Names in the country's own language (required in both files)

Write the name of things in the country's own language and script beside the English: rulers,
popular figures, events, battles, holidays and greetings, regions, cities, foods, clothes, crafts and
chapter titles (Cyrillic for Russian, kanji and kana for Japanese, characters for Chinese).

- The user reads Russian, so for Russian write the names only, with no transliteration or
  pronunciation. For another script, follow what the user says; if they have not said, add a
  reading such as pinyin or romaji.
- Give the native names one consistent look (their own accent colour) so they are easy to spot.
- Take names of people and places from the matching article in that language's Wikipedia and read
  through them all: links can lead to a disambiguation page or the wrong person.
- Allow for the width of the native script, and check that long names do not wrap over other text.

## Accuracy

- Research with web search; do not rely on memory for dates, deaths, populations or areas.
- Never invent a value. Write "not recorded" or "no published figure" when that is the case.
- Where historians disagree (causes of death, legendary rulers, founding dates), say so.
- Where a city has no distinct clothes, food or language, say it shares the region's.
- Say whether an area or population is for the city proper or the metropolitan area.
- Mark disputed territories as disputed. Avoid ethnic stereotypes.

## Design

The decks must be beautiful, clearly tied to the country, well ordered, academic and
attention-grabbing. Design each country from scratch; never reuse a generic template.

- **Country identity**: before building, choose a palette, a font pairing and one or two
  motifs from the country's own art, architecture, textiles or landscape (e.g. Khokhloma or
  Gzhel patterns for Russia, porcelain blue or lattice windows for China). Do more than
  recolour slides with the flag, and avoid cliches, caricature and misused sacred symbols.
- **Both files match**: same visual identity, with an accent colour per era (file 1) or
  per region (file 2) so the viewer always knows where they are.
- **Grabs attention**: a striking cover, bold section openers, large relevant images, and
  a compelling fact, question or quote to open each section. Quotes must be real and sourced.
- **Academic**: precise neutral wording, short source references on the slides, captions on
  images and charts, full source list at the end.
- **Ordered**: contents slide, numbered sections, slide numbers, history strictly
  chronological, and the same layout for every ruler, for every popular figure and for every city.
- **Readable**: headline states the slide's main point; little text per slide; strong
  contrast; body text at least 16 pt and tables at least 12 pt. Vary layouts between
  sections (timeline, map, profile, chart, full-page image). Avoid walls of bullets.
- **Images**: use real, freely licensed photos, maps and portraits, with credit. Never pass
  off a generated image as a real person, place or artefact. If images cannot be
  downloaded, use drawn motifs, maps and charts, and tell the user.
- Use fonts that work on a normal PowerPoint install, and that support the country's script.

## Building the files

- Use the pptx skill if available, otherwise python-pptx.
- Write in English unless the user asks for another language.
- Split long content over more slides and put extra detail in the speaker notes.
- Save to `presentations/<Country>/`.
- **Long decks fail on phones.** A 322-slide file opened in PowerPoint on Android; a 710-slide one gave "Can't
  open file". When a tidied deck passes about 280 slides, also cut it at chapter breaks with `split_pptx.py`
  into parts of at most 280 slides, save them in `phone/`, and send those parts first.
- Run `tidy_pptx.py` (beside this file) on each finished .pptx, so that strict phone and web
  apps can open it, and also send a PDF copy of each file.
- Before delivering, convert to PDF with `soffice --headless --convert-to pdf`, render with
  `pdftoppm`, and look at the slides for overflowing or overlapping text,
  weak contrast and dull or repetitive slides; fix them and render again. Check the ruler
  list, popular figures and region list against a source for omissions.
- Send both files to the user, with a short note on any gaps or uncertain facts.
