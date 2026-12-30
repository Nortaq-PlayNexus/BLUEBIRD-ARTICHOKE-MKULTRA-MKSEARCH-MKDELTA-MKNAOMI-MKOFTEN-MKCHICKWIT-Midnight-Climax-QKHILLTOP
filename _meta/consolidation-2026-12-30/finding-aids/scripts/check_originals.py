from pathlib import Path
from urllib.request import Request, urlopen
urls = {
    'cia_mkdelta': 'https://www.cia.gov/readingroom/docs/MKULTRA-MKDELTA%5B12885159%5D.pdf',
    'cia_ig': 'https://www.cia.gov/readingroom/docs/REPORT%20OF%20INSPECTION%20OF%20M%5B15603475%5D.pdf',
    'cia_behavioral': 'https://www.cia.gov/readingroom/docs/cia%20r%26d%20and%20testing%20of%20be%5B15132315%5D.pdf',
    'cia_hearing': 'https://www.cia.gov/readingroom/docs/PROJECT%20MKULTRA%2C%20THE%20CIA%27S%20PROGRAM%20OF%20RESEARCH%20IN%20BEHAVIORAL%20MODIFICATION%5B15545700%5D.pdf',
    'dOD': 'https://www.esd.whs.mil/Portals/54/Documents/FOID/Reading%20Room/Other/02-A-0846_RELEASE.pdf',
    'ia_mkdelta': 'https://archive.org/download/cia-readingroom-document-00146164/00146164.pdf',
}
for name, url in urls.items():
    try:
        req=Request(url, headers={'User-Agent':'Mozilla/5.0 archival research'})
        with urlopen(req, timeout=45) as r:
            data=r.read(4096)
            print(name, r.status, r.headers.get('Content-Type'), r.headers.get('Content-Length'), data[:12], r.geturl())
    except Exception as e:
        print(name, type(e).__name__, str(e))
