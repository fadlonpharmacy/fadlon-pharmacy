# Fadlon Pharmacy SEO checklist (from the Semrush "only SEO checklist you need")

Status key: AUTO = checked by `automation/seo_audit.py` on every page, every day and on every push.
MANUAL = needs a person or a login, listed with who owns it.

## Basic SEO
- Set up GSC and Bing: GSC done (MANUAL, owner Ahmed/agent). Bing Webmaster parked.
- Set up GA4: BLOCKED, needs Ahmed's OK for the tracking code.
- Install an SEO plugin: not needed (static site, tags written by generators).
- Create a sitemap: AUTO (sitemap.xml exists, every page is listed, every listed URL has a file).
- Create a robots.txt file: AUTO.
- Check manual actions: MANUAL in GSC.
- Ensure indexability: AUTO (no noindex, canonical present). Real index status is checked in GSC.

## Keyword research
- Keyword map, intent, questions (PAA): MANUAL, kept in the agent's memory and the area pages.
- AI prompts: MANUAL, logged-out AI checks.

## Technical SEO
- HTTPS, no http links: AUTO.
- Clean URLs: AUTO (lowercase, hyphens).
- Structured data: AUTO (JSON-LD parses, Breadcrumb present).
- Fix broken links, orphan pages: AUTO.
- Mobile (viewport): AUTO.
- Redirects, speed: MANUAL (PageSpeed Insights).

## Content and on-page
- Title tags (present, unique, length): AUTO.
- Meta descriptions (present, unique, length): AUTO.
- One H1 per page: AUTO.
- Alt text on every image: AUTO.
- Internal linking, orphan pages: AUTO.
- Update content regularly: MANUAL, daily agent work.

## Link building and off-page
- Backlinks, gap analysis, link tools: paid tools, not used. No link exchanges.
- Google Business Profile: MANUAL, Ahmed owns it, add-only edits with his OK.

## Agentic search (AI)
- llms.txt present: AUTO.
- for-ai-assistants page present: AUTO.
- Content structured for AI (FAQ, speakable, Pharmacy node): AUTO (FAQPage and Pharmacy checks).
- Audit AI visibility: MANUAL, logged-out Google AI Mode and ChatGPT checks.

## Brand rules checked automatically
- Phone shown is only 01040491009 / +20 10 40491009.
- No "nearest" or "best" claims (الأقرب، الأفضل، أحسن).
- No competitor names, no review schema (Review, AggregateRating).

## Local SEO skills
The 10 local SEO skills are in `automation/skills/` (index in README.md there). Data logs: `automation/data/`.
