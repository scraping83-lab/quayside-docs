# quayside-docs

Quayside is a command-line tool for previewing pull requests. Its documentation lives in `docs/` as Markdown pages, rendered into `templates/docs.html` (the brand page with the sidebar) by `scripts/build_docs.py` and published as a static site from this repository.

Last month a support reply pointed a customer to a docs page that did not exist, and two pages had been written but never linked from the index, so nobody could reach them. From now on no docs change merges unless every internal link points at a real file, every page starts with a title, and every page is linked from the index. The site is rebuilt from the pages on every change.
