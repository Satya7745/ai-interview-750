"""Check the 2026 edition of AI Interview 750 using the standard library."""

import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
TOPICS = ROOT / "topics"
PATHS = ROOT / "paths"
DOWNLOADS = ROOT / "downloads"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def read(path):
    return path.read_text(encoding="utf-8")


def original():
    with ZipFile(DOWNLOADS / "questions.docx") as archive:
        tree = ET.fromstring(archive.read("word/document.xml"))
    questions = []
    for paragraph in tree.iter(W + "p"):
        txt = "".join(node.text or "" for node in paragraph.iter(W + "t"))
        if txt.endswith("?"):
            questions.append(txt)
    assert len(set(questions)) == len(questions) == 750
    return dict(enumerate(questions, 1))


def tutor_pairs(path):
    return [(int(n), q) for n, q in re.findall(
        r"^- \*\*Q(\d{3})\*\* (.+)$", read(path / "SKILL.md"), re.M
    )]


def check_topics(source):
    combined = []
    first_ids = {}
    categories = sorted(p for p in TOPICS.iterdir() if p.is_dir())
    assert len(categories) == 17
    for category in categories:
        group = []
        for unit in sorted(p for p in category.iterdir() if p.is_dir()):
            body = read(unit / "README.md")
            pairs = [(int(n), q) for n, q in re.findall(
                r"^### Q(\d{3})\n\n(.+)$", body, re.M
            )]
            assert pairs and pairs == tutor_pairs(unit), unit
            for number, _ in pairs:
                first_ids[number] = pairs[0][0]
            group.extend(pairs)
        assert group == tutor_pairs(category), category
        combined.extend(group)
    assert combined == list(source.items()), "Question order or text changed"
    assert len(set(first_ids.values())) == 61
    return first_ids


def check_deck(source, first_ids):
    content = read(DOWNLOADS / "practice.html")
    data = json.loads(content.split('type="application/json">', 1)[1].split("</script>", 1)[0])
    assert data["rows"] == [[first_ids[n], text] for n, text in source.items()]
    assert set(data["units"]) == {str(n) for n in first_ids.values()}
    assert len(data["tracks"]) == 5
    for path, track in data["tracks"].items():
        days = track["days"]
        assert len(days) == 7 and all(len(ids) == 4 for _, ids in days)
        ids = [n for _, day in days for n in day]
        assert ids == track["items"] and len(set(ids)) == 28
        assert tutor_pairs(PATHS / path) == [(n, source[n]) for n in ids]
    route = read(PATHS / "all-750" / "README.md")
    ranges = re.findall(r"\| Q(\d{3})–Q(\d{3}) \|", route)
    assert len(ranges) == 30
    assert [n for start, end in ranges for n in range(int(start), int(end)+1)] == list(source)


def check_links():
    names = set()
    checked = 0
    for page in ROOT.rglob("*.md"):
        body = read(page)
        if page.name == "SKILL.md":
            name = re.match(r'^---\nname: ([a-z0-9-]{1,64})\ndescription: "(.+)"\n---\n', body)
            assert name and name[1] not in names, page
            names.add(name[1])
        for url in re.findall(r"\]\(([^)]+)\)", body):
            if url.startswith("https://"):
                continue
            rel, _, anchor = url.partition("#")
            target = (page.parent / rel).resolve() if rel else page
            if target.is_dir():
                target = target / "README.md"
            assert ROOT in target.parents and target.is_file(), (page, url)
            if anchor:
                headings = re.findall(r"^#+ (.+)$", read(target), re.M)
                assert anchor in {h.lower().replace(" ", "-") for h in headings}, (page, url)
            checked += 1
    assert len(names) == 87
    return len(names), checked


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions remain enabled.")
    source = original()
    check_deck(source, check_topics(source))
    skills, links = check_links()
    print(f"Verified {len(source)} questions, {skills} tutors and {links} local links.")
