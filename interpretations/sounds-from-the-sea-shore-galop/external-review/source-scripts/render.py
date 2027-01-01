from lxml import etree as E
import fitz, verovio, cairosvg

from ledger import base, plan

xml = base + ".musicxml"
schema = E.XMLSchema(E.parse("musicxml.xsd"))
schema.assertValid(E.parse(xml))
tk = verovio.toolkit()
tk.setOptions(
    {
        "breaks": "encoded",
        "pageHeight": 2970,
        "pageWidth": 2100,
        "adjustPageHeight": False,
        "scale": 40,
        "footer": "none",
        "spacingStaff": 11,
        "spacingSystem": 9,
    }
)
assert tk.loadFile(xml)
doc = fitz.open()
for i in range(1, tk.getPageCount() + 1):
    svg = tk.renderToSVG(i)
    open("out/page" + str(i + 1) + ".svg", "w").write(svg)
    page = fitz.open("pdf", cairosvg.svg2pdf(bytestring=svg.encode()))
    doc.insert_pdf(page)
doc.save(base + ".pdf", deflate=True)
assert len(doc) == len(plan["pages"])
