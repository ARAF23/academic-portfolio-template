# Academic Portfolio Template

[![Live Demo](https://img.shields.io/badge/Live-Demo-blue?style=for-the-badge)](https://araf23.github.io/academic-portfolio-template/)
[![Use Template](https://img.shields.io/badge/Use-Template-green?style=for-the-badge)](https://github.com/ARAF23/academic-portfolio-template/generate)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

A customizable static academic and professional portfolio with seven pages, responsive navigation, light/dark themes, project and publication filters, BibTeX downloads, and an email-draft contact form.


## Quick start

1. Clone or download this repository.
2. Install Python 3.10 or newer. No third-party Python packages are required.
3. Edit `build.py` to replace the placeholder name, initials, email, social URLs, biography, projects, publications, teaching, experience, education, skills and achievements.
4. Add your own resume as `dist/your-resume.pdf` (optional). The download link appears after rebuilding.
5. Run `python build.py` from the repository folder.
6. Open `dist/index.html`, or run `python -m http.server 8000 --directory dist` and visit http://localhost:8000.

## Customize

- `NAME`, `INITIALS`, `email`, `profiles`: identity and social links. Social 1–4 use GitHub, LinkedIn, Scholar and ResearchGate icons by default; change labels and links as needed.
- `projects`: title, description, category, skills, and code URL.
- `papers`: one dictionary per publication; use a unique filename-safe `key`, year as a string, author names, venue, type, summary and optional full DOI URL. BibTeX is generated automatically; review it before using it in scholarly work.
- `courses` and the remaining page definitions: teaching, experience, skills, news and awards.
- `dist/style.css`: visual style; `dist/site.js` and `dist/theme.js`: interactions.

All sample entries are placeholders, not actual qualifications. Replace or remove them before publishing. Remove obsolete generated `.bib` files from `dist/` when deleting publications. The contact form opens the visitor's email application; it does not send email through a server.

## Publish on GitHub Pages

Create a public repository, upload the extracted files (including the hidden `.github` folder), and use the `main` branch. Under Settings → Pages → Build and deployment, select GitHub Actions. The included workflow rebuilds and deploys the `dist` folder. Alternatively, publish the contents of `dist` at the root of a separate GitHub Pages repository.

To let others create their own copy, enable **Template repository** in Settings → General. They can then use **Use this template**. Choose a license appropriate to the rights you hold before permitting redistribution; no license has been assumed here.
