# M Rayhan Ferdous Faisal — academic portfolio

A responsive static portfolio for research and engineering, hosted on GitHub Pages.

## Editing
The shared layout and page content are maintained in `scripts/build.py`. After editing it, regenerate the static HTML files:

```sh
python scripts/build.py
```

The site has no runtime dependencies or build service. Update the styling in `assets/css/style.css` and JavaScript enhancements in `assets/js/main.js`. Existing photos remain in `assets/images/`; use original or authorized project photos and descriptive alternative text. Publication, video and contact links are maintained at the top of the generator.

The site retains the original paths: `about/`, `projects/`, `resume/`, `achievements/`, `leadership/` and `contact/`. The root now serves a landing page directly and `publications/` provides the publication list. Both homepage paths work; the root is canonical. The CV page supports browser print/save as PDF.

## Local preview

```sh
python -m http.server 8000
```

Open http://localhost:8000. No installation is required.

## Hosted portfolio

https://rf-faisal.github.io/portfolio/

GitHub Pages deploys the static HTML on changes to the main branch. Review proposed changes before merging.
