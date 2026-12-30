import glob
import json
import re

TERMS = [
    "MKULTRA",
    "MK-ULTRA",
    "ARTICHOKE",
    "BLUEBIRD",
    "MKDELTA",
    "MKNAOMI",
    "MKOFTEN",
    "MKCHICKWIT",
    "MKSEARCH",
    "CHATTER",
]

MEDIA_PREFIX = {
    609243321: "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-03/",
    609243523: "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-04/",
    609243959: "https://catalog.archives.gov/medialz/dc-metro/rg-046/472752610/472752610-058-06/",
    669706668: "https://catalog.archives.gov/medialz/dc-metro/rg-541/645744/338449-001-003/",
}


def compact(text):
    return re.sub(r"\s+", " ", text).strip()


with open("nara-ocr-hit-index.tsv", "w", encoding="utf-8") as output:
    output.write(
        "naId\tobjectId\tfilename\tterms\tcounts\tcatalogUrl\tmediaUrl\tfirstContext\n"
    )
    for na_id in MEDIA_PREFIX:
        paths = sorted(glob.glob(f"nara-ocr/{na_id}-*.json"))
        for path in paths:
            data = json.load(open(path, encoding="utf-8"))
            filename = data["filename"]
            if filename.lower().endswith(".pdf"):
                continue
            text = ((data["response"].get("digitalObjects") or [{}])[0].get("extractedText") or "")
            matches = []
            for term in TERMS:
                count = len(re.findall(re.escape(term), text, re.IGNORECASE))
                if count:
                    matches.append((term, count))
            if not matches:
                continue
            first_match = min(
                (
                    match
                    for term, _ in matches
                    for match in re.finditer(re.escape(term), text, re.IGNORECASE)
                ),
                key=lambda match: match.start(),
            )
            start = max(0, first_match.start() - 180)
            end = min(len(text), first_match.end() + 360)
            context = compact(text[start:end]).replace("\t", " ")
            output.write(
                "\t".join(
                    [
                        str(na_id),
                        str(data["objectId"]),
                        filename,
                        ",".join(term for term, _ in matches),
                        ",".join(f"{term}:{count}" for term, count in matches),
                        f"https://catalog.archives.gov/id/{data['objectId']}",
                        MEDIA_PREFIX[na_id] + filename,
                        context,
                    ]
                )
                + "\n"
            )

print("wrote nara-ocr-hit-index.tsv")
