# Semantic HTML5 & Accessible Component Architecture

Structural foundation for an **Enterprise Operations Dashboard** built with strict HTML5 semantic elements, WCAG 2.1 AA accessibility patterns, and a clean multi-page layout.

## Repository Structure

```text
enterprise-semantic-dashboard/
├── README.md
├── index.html                  # Page 1: Operations Overview (KPI cards, data table, native <dialog> modal)
├── analytics.html              # Page 2: Analytics & Audit (compliance matrix table, export modal)
├── settings.html               # Page 3: Access & Settings (accessible forms, <fieldset>, <legend>, validation)
├── css/
│   └── styles.css              # Responsive grid layout, high-contrast colors, :focus-visible outlines
├── js/
│   └── app.js                  # Accessible modal dialog triggers & client-side form validation
├── docs/
│   └── screenshots/
│       └── w3c-validation-proof.png
└── test/
    └── test_semantic_html.py   # Automated W3C structural & WCAG landmark validation suite
```

## Implemented Standards

1. **Multi-Page Enterprise Layout:** Includes a persistent top navigation `<header>`, collapsible `<aside>` workspace sidebar, `<main>` content area, responsive data `<table>` elements with `<caption>` and `<th scope="...">`, and native `<dialog>` modals.
2. **Semantic HTML5 Landmarks:** Uses `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, and `<footer>` with proper heading hierarchy (`<h1>` to `<h4>`) across every page.
3. **Accessible Form Controls:** Implements explicit `<label for="...">` associations, `aria-label`, `aria-describedby`, grouped `<fieldset>`/`<legend>` blocks, and HTML5 validation attributes (`required`, `minlength`, `maxlength`, `type="email"`, `type="date"`).
4. **W3C Markup Validation:** Verified with zero syntax, nesting, or duplicate ID errors via `test/test_semantic_html.py` and W3C Nu Html Checker rules.

## How to Run Locally

```bash
# 1. Start local server
python -m http.server 3000

# 2. Open http://127.0.0.1:3000 in your browser

# 3. Run automated HTML5 & WCAG validation checks
python test/test_semantic_html.py
```
