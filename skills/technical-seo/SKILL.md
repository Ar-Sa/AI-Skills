---
name: technical-seo
description: Audit and improve technical crawlability, indexing, canonicalization, structured data, international signals, and search measurement using current evidence.
---

> **Hub safety:** Begin with read-only analysis. Do not crawl sites at scale, access Search Console or analytics accounts, change CMS/code/robots/sitemaps/structured data, request indexing, publish, or buy services without explicit authorization for the site and action. Treat query, analytics, and customer data as sensitive. Search eligibility and rich-result eligibility do not guarantee indexing, ranking, or appearance.

# Technical SEO

## Workflow

1. Confirm the site, hostnames, market and language targets, important page types, conversion goal, search engines in scope, and audit date. Establish whether the user authorized read-only account access or any changes.
2. Build a representative URL inventory: homepage, key landing pages, templates, locale variants, paginated/filter pages, and known problem URLs. Record the source and time window for each observation.
3. Check whether important pages are publicly accessible, return an appropriate success status, expose indexable content, and can be discovered through useful links. Separate crawl access, indexing directives, rendering, and search performance; they are different questions.
4. Compare robots directives, canonical hints, redirects, sitemap entries, internal links, and locale annotations. Report conflicting signals and examples. A sitemap is a discovery hint; a canonical tag expresses a preference that a search engine may choose not to follow.
5. Inspect rendered HTML and resources for client-rendering gaps, blocked assets, title/description problems, duplicate or thin templates, image text alternatives, and structured data that does not match visible content.
6. For performance, distinguish field data from lab tests. Use current Core Web Vitals definitions and thresholds from official sources, and identify device, percentile, sample, and date before interpreting results.
7. Use Search Console or another search engine’s tools only if connected and authorized. Record property, report, filters, date range, dimensions, and caveats. Do not infer query demand, rankings, clicks, or index status from an unavailable report.
8. Rank findings by user/search impact, confidence, affected URLs, effort, and dependencies. Separate confirmed defects from hypotheses. Recommend the smallest reversible fix and a way to validate it.
9. After an authorized change, verify the affected URL or template, rerun relevant checks, and wait an appropriate period before evaluating recrawl or performance effects. Do not promise a ranking outcome.

## Structured data

- Mark up facts that are visible on the page and true for the described entity. Follow the current Google feature documentation and general structured-data policies.
- Validate syntax and required properties, then verify crawl access and the rendered page. Passing a validator establishes technical eligibility only; it does not guarantee a rich result.
- Do not fabricate reviews, ratings, authors, offers, locations, or organization details. Do not add markup merely to target an unsupported result feature.

## International and duplicate URLs

- Decide the intended canonical URL for each page family; compare redirects, internal links, sitemap URLs, and canonical annotations for consistency.
- Treat canonical annotations as hints. Inspect the search engine’s selected canonical when authorized and report the observed result separately from the site’s declared preference.
- For language or regional variants, verify that each URL has appropriate content and reciprocal `hreflang` relationships. Do not canonicalize distinct localized pages to one language version without a reason.
- Check that parameter, sort, filter, print, and alternate-host URLs have an intentional crawl/indexing policy. Never block a URL before confirming that doing so will not hide content the user wants indexed.

## Reporting format

For each issue give: affected URL/template, observed evidence and timestamp, expected behavior, severity, confidence, likely impact, smallest suggested fix, owner/dependency, and verification step. Include a summary of scope and data limitations. Keep recommendations distinct from measured results.

## References

Load [official Search Central sources](references/official-sources.md) for crawl/index basics, sitemaps, canonicals, Search Console, structured data, and local signals. Verify changing requirements against the relevant search engine’s documentation at task time.
