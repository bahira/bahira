"""Export every paper PDF under docs/papers to LLM-friendly .md and .html,
and regenerate docs/llms.txt (index) and docs/agents.txt (policy/pointers).

Run from anywhere:  python export_llm_formats.py
Requires: pymupdf
"""
import glob
import html
import os
import re
from urllib.parse import quote

import pymupdf

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(ROOT, "docs")
PAPERS = os.path.join(DOCS, "papers")
SITE = "https://bahira.github.io/bahira/"


def clean(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def main() -> None:
    pdfs = sorted(glob.glob(os.path.join(PAPERS, "*.pdf")))
    assert pdfs, "no PDFs found in " + PAPERS
    entries = []
    empty = []
    for pdf in pdfs:
        stem = os.path.splitext(os.path.basename(pdf))[0]
        doc = pymupdf.open(pdf)
        title = ((doc.metadata or {}).get("title") or stem).strip()
        npages = doc.page_count
        body = "\n\n".join(clean(p.get_text("text")) for p in doc)
        doc.close()
        body = clean(body)
        if len(body) < 200:
            empty.append(stem)
            body = "[no extractable text layer in this PDF]"
        header = f"Source: {stem}.pdf ({npages} pages)"
        md = f"# {title}\n\n*{header}*\n\n{body}\n"
        with open(os.path.join(PAPERS, stem + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(md)
        page = (
            "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n"
            f"<title>{html.escape(title)}</title>\n</head>\n<body>\n"
            f"<h1>{html.escape(title)}</h1>\n<p><em>{html.escape(header)}</em></p>\n"
            f"<pre>{html.escape(body)}</pre>\n</body>\n</html>\n"
        )
        with open(os.path.join(PAPERS, stem + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(page)
        entries.append((title, stem, npages))
        print(f"  {stem[:58]:58s} {npages:>3d} pages  {len(body):>6d} chars")

    lines = [
        "# XENO // SPEAR",
        "",
        "> Papers and systems case studies by Romain Abdel-Aal (XENO // SPEAR).",
        "> This file is a machine-readable index for LLMs and browser agents.",
        f"> Site: {SITE}",
        "",
        "Every paper is available as Markdown (best for LLMs), HTML, and the original PDF.",
        "",
        "## Papers",
        "",
    ]
    for title, stem, npages in entries:
        q = quote(stem)
        lines.append(
            f"- [{title}](papers/{q}.md) ({npages} pages) - "
            f"[HTML](papers/{q}.html) | [PDF](papers/{q}.pdf)"
        )
    lines.append("")
    with open(os.path.join(DOCS, "llms.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))

    agents = f"""# agents.txt
# Entry points and policy for AI agents and LLM crawlers.

Site: {SITE}
LLM index: {SITE}llms.txt
Papers (Markdown): {SITE}papers/<paper>.md
Papers (HTML): {SITE}papers/<paper>.html
Papers (PDF): {SITE}papers/<paper>.pdf
Author: Romain Abdel-Aal

Policy: all content is public and may be read, indexed, and cited with
attribution to the author. No login or paywall. Prefer the Markdown versions
for parsing and the PDFs for the typeset figures and tables.
"""
    with open(os.path.join(DOCS, "agents.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(agents)

    # ---- self-checks (can fail) -------------------------------------------
    assert len(entries) == len(pdfs)
    for title, stem, _ in entries:
        p_md = os.path.join(PAPERS, stem + ".md")
        p_ht = os.path.join(PAPERS, stem + ".html")
        assert os.path.getsize(p_md) > 0 and os.path.getsize(p_ht) > 0
        assert "</html>" in open(p_ht, encoding="utf-8").read()
        for ext in (".md", ".html", ".pdf"):
            assert quote(stem + ext) and os.path.exists(os.path.join(PAPERS, stem + ext))
    llms = open(os.path.join(DOCS, "llms.txt"), encoding="utf-8").read()
    assert llms.count("](papers/") == 3 * len(entries), llms.count("](papers/")
    print(f"\nOK: {len(entries)} papers -> .md + .html, llms.txt ({len(llms)} chars), agents.txt")
    if empty:
        print("WARNING: no text layer for:", ", ".join(empty))


if __name__ == "__main__":
    main()
