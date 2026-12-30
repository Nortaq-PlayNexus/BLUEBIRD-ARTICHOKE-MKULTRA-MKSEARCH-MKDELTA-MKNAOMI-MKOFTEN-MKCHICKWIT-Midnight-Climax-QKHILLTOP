import json
import math
import urllib.parse
import urllib.request

TERMS = [
    '"MKULTRA"',
    '"PROJECT MKULTRA"',
    '"MK-ULTRA"',
    '"PROJECT ARTICHOKE"',
    '"PROJECT BLUEBIRD"',
    '"MKDELTA"',
    '"MKNAOMI"',
    '"MKSEARCH"',
    '"MKOFTEN"',
    '"MKCHICKWIT"',
    '"PROJECT CHATTER"',
]

ENDPOINT = "https://catalog.archives.gov/proxy/records/search?"


def search(term, page):
    query = urllib.parse.urlencode({"q": term, "page": page})
    with urllib.request.urlopen(ENDPOINT + query, timeout=60) as response:
        return json.load(response)["body"]["hits"]


def status(record, key):
    value = record.get(key) or {}
    return value.get("status", "not stated")


with open("nara-exact-title-dump.txt", "w", encoding="utf-8") as output:
    for term in TERMS:
        first = search(term, 1)
        total = first["total"]["value"]
        pages = max(1, math.ceil(total / 20))
        records = []
        for page in range(1, pages + 1):
            hits = first if page == 1 else search(term, page)
            records.extend(hit["_source"]["record"] for hit in hits["hits"])

        output.write(f"TERM {term}\tTOTAL {total}\tRECORDS ENUMERATED {len(records)}\n")
        for record in records:
            output.write(
                "\t".join(
                    [
                        str(record.get("naId", "")),
                        record.get("title", ""),
                        record.get("levelOfDescription", ""),
                        status(record, "accessRestriction"),
                        status(record, "useRestriction"),
                        str(len(record.get("digitalObjects", []))),
                    ]
                )
                + "\n"
            )
        output.write("\n")

print("wrote nara-exact-title-dump.txt")
