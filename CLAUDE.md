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

## Voice and rules for posts
- Audience: founders, startups, small businesses, solo entrepreneurs. Practical, warm, plain English, short paragraphs. 600–900 words.
- Topics: AI and automation for marketing, go-to-market, fractional marketing leadership, brand and positioning, lead generation, EU–Philippines market entry.
- Never use "gold" or "gold to market" puns. Do not mention Clariscale.
- No invented statistics, client names, results or quotes. Do not name confidential clients.
- End with a soft call to action to book a call.
