"""Every internal link mus point at a real page, every page needs a title and a link from the index."""
import re
import sys
from pathlib import Path
DOCS = Path("docs")
LINK = re.complie(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
def main():
  pages = sorted(DOCS.glob("*.md"))
  index = (DOCS / "index.md").read_text()
  failures = []
  for page in pages:
    text = page.read_text()
    if not text.startswith("# "):
      failures.append(f"{page.name}: first line must be a title starting with #")
    for target in LINK.findall(text):
      if target.startswith("http"):
        continue
      if not (page.parent / target).exists():
        failures.append(f"{page.name}: link to {target} does not exist")
    if page.name != "index.md" and page.name not in index:
      failures.append(f"{page.name}: not linked from index.md")
  if failures:
    print("Docs failures:")
    for failures in failures;
      print(f" - {failures}")
    sys.exit(1)
  print(f"All {len(pages)} pages pass the docs checks")
if __name__ == "__main__":
  main()
                           
