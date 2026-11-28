from pathlib import Path
from textwrap import indent


def main():
    root = Path(__file__).resolve().parent
    page_files = sorted((root / "pages").glob("[0-9][0-9]-*.html"))
    if not page_files:
        raise SystemExit("No numbered HTML files found in pages/.")

    index = root / "index.html"
    document = index.read_text(encoding="utf-8")
    start = "          <!-- BEGIN BUILT PAGES -->\n"
    end = "          <!-- END BUILT PAGES -->\n"
    before, marker, remainder = document.partition(start)
    _, closing_marker, after = remainder.partition(end)
    if not marker or not closing_marker:
        raise SystemExit("The page build markers are missing from index.html.")

    markup = "".join(
        indent(page.read_text(encoding="utf-8").strip() + "\n", "          ")
        for page in page_files
    )
    index.write_text(before + start + markup + end + after, encoding="utf-8")


if __name__ == "__main__":
    main()
