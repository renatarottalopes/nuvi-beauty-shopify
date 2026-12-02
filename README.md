# Nuvi Beauty — Shopify Theme & Reels Generator

Code built for **Nuvi Beauty**, a beauty e-commerce brand on Shopify: storefront theme
customizations plus a small tool I built to generate product Reels from a catalog.

> I'm a Senior Product Designer who builds and ships UI with code and AI-assisted coding.
> This is a curated, code-only slice — brand content, strategy docs, images and video are left out.

## What's here

| Folder | What it is | Stack |
|---|---|---|
| [`tema/`](tema/) | Shopify theme snippets — SEO `meta-tags` (Open Graph, JSON-LD product schema, page-type handling) and a custom footer, with before/after (`orig-*`) versions | **Liquid** |
| [`reels-generator/`](reels-generator/) | A tool I built to turn a product catalog into Reels: an HTML renderer, scripted scenes, and a Python capture helper | HTML, **JS**, **Python**, JSON |

## Highlights

- **Shopify SEO in Liquid** — hand-written `meta-tags` snippet with structured data (JSON-LD),
  Open Graph, and page-type-aware output; iterated with original versions kept for comparison.
- **A build tool, not just screens** — `reels-generator/` renders product scenes from
  `produtos.json` / `roteiros.json` for fast social-video production.

## Note

Nuvi Beauty is a client project. Only generic code is included here; brand strategy, SEO diagnostics,
product photography and the large inline image bundle (`imgs.js`) are intentionally excluded.

---
*Renata Rotta Lopes — Senior Product Designer · builds & ships UI with code and AI-assisted coding.*
*[linkedin.com/in/renatarottalopes](https://www.linkedin.com/in/renatarottalopes/) · [portfolio](https://renatarottalopes.myportfolio.com)*
