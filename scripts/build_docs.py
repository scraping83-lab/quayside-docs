"""Render every docs/*.md page into the site template, with the sidebar built from the index."""
import re
from pathlib import Path
from string import Template

DOCS = Path("docs")
SITE = Path("site")
PAGE = Template(Path("templates/docs.html").read_text())
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+?)(\.md)(#[^)]*)?\)")


def inline(text):
    text = LINK.sub(lambda m: '<a href="' + m.group(2) + '.html">' + m.group(1) + '</a>', text)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def to_html(text):
    out = []
    in_list = False
    for line in text.splitlines():
        if line.startswith("## "):
            out.append("<h2>" + inline(line[3:]) + "</h2>")
        elif line.startswith("# "):
            out.append("<h1>" + inline(line[2:]) + "</h1>")
        elif line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append("<li>" + inline(line[2:]) + "</li>")
        elif line.strip() == "":
            if in_list:
                out.append("</ul>")
                in_list = False
        else:
            out.append("<p>" + inline(line) + "</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def main():
    pages = sorted(DOCS.glob("*.md"))
    index = (DOCS / "index.md").read_text()
    title = index.splitlines()[0].lstrip("# ").strip()
    nav = "".join('<a href="' + name + '.html">' + label + '</a>' for label, name in re.findall(r"\[([^\]]+)\]\(([^)\s]+?)\.md\)", index))
    SITE.mkdir(exist_ok=True)
    for page in pages:
        body = to_html(page.read_text())
        (SITE / (page.stem + ".html")).write_text(PAGE.substitute(body=body, nav=nav, title=title))
    missing = [page.stem for page in pages if not (SITE / (page.stem + ".html")).exists()]
    if missing:
        raise SystemExit("Site is missing pages: " + ", ".join(missing))
    print("Built the docs site: " + str(len(pages)) + " pages")


if __name__ == "__main__":
    main()
