# #481 first content release

This release rewrites 15 existing Vietnamese topic seeds and adds their 30 English/Traditional Chinese counterparts, plus two translated guide indexes. Translation URLs do not count as new independent subjects. Initial source contained 46 Vietnamese seeds; independent-topic net additions in this release: **0**.

## Included

- Practical homepage introduction and four visitor-decision links in all three languages; original introduction retained lower on the page.
- Fifteen researched topics, each with four specific sections and three visible FAQs per language; official sources, dated operating information, distinct map targets and related links.
- Matching-topic language switches; self-canonical, reciprocal vi/en/zh-Hant and x-default; 60 indexable sitemap URLs including home/legal/index pages.
- Prerendered guide routes correct the previous SSR use of getStaticPaths/props (an existing production topic returned HTTP 500 before this work).
- Thirty-one remaining generic seeds retain their URLs and source, with noindex and their own canonical. They are excluded from the sitemap and main guide index until independently researched; they are not counted as accepted expansion.
- Existing homepage photographs, file bytes, URLs and visible credits retained. Shared bridge-context photographs on new translations are explicitly labelled as archive images of the bridge, rather than nearby venue interiors.

## Validation

Using Node 24.19.0 and pnpm 11.24.0: frozen-lockfile installation, Astro check (0 errors, 0 warnings; 2 existing hints), production build and default Wrangler deploy dry-run passed. No dependency or lockfile changes. `python3 scripts/verify-release.py` validates all 60 indexed URLs, FAQ/metadata/hreflang, legacy noindex and 404 aliases against the built local Worker. Desktop 1280px and mobile 390px checks cover home and a representative cafe page; switches preserve subject and all three original image hashes match baseline.

## Remaining acceptance

Precise licensed photographs of each nearby venue remain incomplete. No unlicensed images have been added. Current Search Console access is unavailable; no search-performance improvement or current indexing is claimed. P2 must evaluate genuinely distinct place/food/itinerary candidates and overlaps before extending to 30+; remaining generic seeds and translations do not satisfy that target. P3 needs comparable later Search Console windows.

Prior production rollback reference observed in Cloudflare: main `5437186e87eaaab34b237048609dc747e9cd9545`, active version prefix `01521a26`, build `b814d1ff-1c9e-461b-a38d-5f5cdb37c8b9`. The isolated branch uploads candidate versions; a successful build is separate from production activation. See Issue #1 for the actual candidate SHA, deployment and live verification.
