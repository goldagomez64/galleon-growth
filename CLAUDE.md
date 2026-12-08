# Galleon Growth website

Static site for Galleon Growth (founder: Golda Gomez). Deployed on Vercel from this repo; Vercel's Root Directory is `galleon-growth-website/galleon-growth`. Every push to `main` goes live at https://galleon-growth.vercel.app within about a minute.

## Layout
- Site files live in `galleon-growth-website/galleon-growth/` (index, about, founder, wall, resources, blog pages, `styles.css`, `logos/`, `work/`).
- Shared styles: `styles.css`. Fonts: Playfair Display (headings), Montserrat (body). Pastel palette defined in `:root`.

## Blog: how to add a post
1. Write the article body as HTML (paragraphs, `<h2>`, lists; no `<h1>`) in `galleon-growth-website/galleon-growth/blog/src/<slug>.html`. Link to booking as `../index.html#contact`.
2. Add an entry at the TOP of `galleon-growth-website/galleon-growth/blog/posts.json`:
   `{"slug","title","category","date":"YYYY-MM-DD","date_label":"8 December 2026","read":<minutes>,"excerpt"}`
3. Run `python3 tools/build_blog.py`. It builds `blog/<slug>.html`, refreshes `blog.html` and the latest three on `resources.html`.
4. Commit and push to `main`.

## Blog rulebook (approved by Golda; follow strictly)

### Schedule and mode
- Twice a month (1st and 15th, morning Madrid time). One post per run.
- Byline: "By Golda Gomez" (the build script adds it).
- Rotate topics: AI for small businesses → go-to-market → lead generation → marketing → EU–Philippines market entry → repeat. Check `blog/posts.json` for the last category and pick the next.
- Mode: DRAFT until Golda approves switching to auto-publish. In draft mode, push the post to a branch named `draft/<slug>` (not `main`) and send Golda the title, summary and the Vercel preview link.

### Do
1. Write for founders, startups and small business owners. Plain English, short paragraphs, practical steps.
2. Warm, direct, senior voice, matching the existing posts in `blog/src/`.
3. 400–500 words maximum (hard limit 500). Clear `<h2>` subheadings and a short checklist or steps near the end.
4. Verify every number, trend or tool feature with a web search; link reputable sources in the article. If it cannot be verified, leave it out.
5. SEO: one main keyword (from the list below or a close variant) in the title, first paragraph and one subheading; a one-sentence excerpt; one or two internal links (`../index.html#services`, `../index.html#contact`, other posts).
6. End with a soft invitation to book a call (`../index.html#contact`). No hard sell.
7. Before writing, read existing post titles so the topic and angle are new.
8. After each run, report the title, a one-line summary and the link.

### Don't
1. No invented statistics, case studies, client results, quotes or testimonials.
2. No client names or confidential details (Tinder, ABC/Heineken, Splash, MCC, Kalinto or others) beyond what is already public on the Wall of Love page.
3. No claims about Galleon Growth's own results or prices; no promises like "double your leads".
4. No legal, tax, immigration or financial advice. EU–Philippines posts stay at marketing and market-entry strategy and suggest a local adviser for the rest.
5. No profanity, curse words or crude language.
6. Be respectful of every culture and religion. No stereotypes, no jokes about cultures, nationalities or beliefs.
7. No politics, religion as a topic, or controversial current events. No criticism of competitors or named companies.
8. No AI hype or fear; always show a human in the loop.
9. No "gold" or "gold to market" puns. Do not mention Clariscale. No copying from other articles.
10. No images from the web. Text only.
11. Change only blog files (`blog/src/`, `blog/posts.json`, and the files `tools/build_blog.py` regenerates). Never touch other pages, menus or design.

### Safety stops
- If facts cannot be verified or anything feels uncertain, save as a draft branch only and ask Golda to review.
- Never publish more than one post per run.

### Keyword bank (main keywords; pick one per post)
- AI for small businesses: AI for small business marketing; AI marketing tools for small business; how to use ChatGPT for marketing; AI agents for small business; marketing automation for small business; AI content creation for small business
- Go-to-market: go-to-market strategy for startups; go-to-market plan template; product launch strategy; how to launch a new product; positioning and messaging; startup marketing strategy
- Lead generation (incl. demand): demand generation strategy; demand generation vs lead generation; B2B marketing strategy; enterprise marketing; account-based marketing (ABM); ABM for B2B SaaS; B2B lead generation strategies; lead generation for small business; how to get more leads; LinkedIn lead generation; lead nurturing email sequence; CRM for small business
- Marketing (incl. search): SEO for small business; AEO (answer engine optimization); GEO (generative engine optimization); how to get recommended by ChatGPT and AI search; SEM (search engine marketing); Google Ads for small business; fractional CMO; fractional head of marketing; marketing strategy for startups; small business marketing plan; brand positioning for startups; marketing budget for small business
- EU–Philippines market entry: expanding to the Philippines; how to enter the Philippine market; marketing in the Philippines; Philippines consumer trends; European brands in Southeast Asia; Filipino brands expanding to Europe
