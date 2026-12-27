#!/usr/bin/env python3
"""Browser acceptance smoke: local PDF, read-aloud controls and network privacy."""
from pathlib import Path
from urllib.parse import urlparse
import tempfile
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765/"

FIXTURES = Path(__file__).resolve().parent / "fixtures"
CHINESE = "每一本书都是一次旅行，带我们去往未知的地方！" * 20

def assemble(objects: list[bytes]) -> bytes:
    data = b"%PDF-1.7\n"
    offsets = []
    for idx, obj in enumerate(objects, start=1):
        offsets.append(len(data))
        data += b"%d 0 obj\n" % idx + obj + b"\nendobj\n"
    xref = len(data)
    data += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    data += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
    return data + b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF" % (len(objects) + 1, xref)

def stream(content: bytes) -> bytes:
    return b"<< /Length %d >>\nstream\n" % len(content) + content + b"\nendstream"

def chinese_document() -> bytes:
    """Chinese text in a predefined encoding: PDF.js needs the bundled cMaps to read it."""
    lines = [CHINESE[i:i + 38] for i in range(0, len(CHINESE), 38)]
    text = "BT /F1 12 Tf 18 TL 60 740 Td " + " T* ".join(f"<{line.encode('utf-16-be').hex()}> Tj" for line in lines) + " ET"
    return assemble([
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Count 1 /Kids [4 0 R] >>",
        b"<< /Type /Font /Subtype /Type0 /BaseFont /STSong-Light /Encoding /UniGB-UCS2-H /DescendantFonts [6 0 R] >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> /Contents 5 0 R >>",
        stream(text.encode("ascii")),
        b"<< /Type /Font /Subtype /CIDFontType0 /BaseFont /STSong-Light /DW 1000 /CIDSystemInfo << /Registry (Adobe) /Ordering (GB1) /Supplement 2 >> >>",
    ])

def large_document(pages: int, size: int) -> bytes:
    """Many pages plus an unused attachment-like stream that brings the file up to the given size."""
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Count %d /Kids [" % pages + b" ".join(b"%d 0 R" % (5 + i * 2) for i in range(pages)) + b"] >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        stream(b"0" * size),
    ]
    for number in range(1, pages + 1):
        objects.append(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> /Contents %d 0 R >>" % (len(objects) + 2))
        objects.append(stream(b"BT /F1 12 Tf 60 700 Td (Pagina numero %d del documento grande.) Tj ET" % number))
    return assemble(objects)

def document(text: str) -> bytes:
    stream = f"BT /F1 12 Tf 60 700 Td ({text}) Tj ET" if text is not None else "0.9 g 70 650 150 40 re f"
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Count 1 /Kids [4 0 R] >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R >> >> /Contents 5 0 R >>",
        f"<< /Length {len(stream)} >>\nstream\n{stream}\nendstream",
    ]
    data = "%PDF-1.7\n"
    offsets = [0]
    for idx, obj in enumerate(objects, start=1):
        offsets.append(len(data))
        data += f"{idx} 0 obj\n{obj}\nendobj\n"
    xref = len(data)
    data += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n"
    data += "".join(f"{offset:010d} 00000 n \n" for offset in offsets[1:])
    data += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF"
    return data.encode("latin-1")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
    context = browser.new_context(viewport={"width": 390, "height": 844})
    page = context.new_page()
    requests = []
    page.on("request", lambda req: requests.append(req.url))
    response = page.goto(BASE, wait_until="domcontentloaded", timeout=30000)
    assert response and response.status == 200
    assert page.title()
    assert page.locator("#file-input").get_attribute("accept").find(".pdf") >= 0

    for width in (320, 390, 768, 1280):
        page.set_viewport_size({"width": width, "height": 844})
        overflow = page.evaluate("document.documentElement.scrollWidth - window.innerWidth")
        assert overflow <= 2, ("horizontal overflow", width, overflow)

    # Help and keyboard affordances work without uploading anything.
    page.locator("#help").click()
    assert page.locator("#help-dialog").is_visible()
    page.locator("#close-help").click()

    with tempfile.TemporaryDirectory() as tmp:
        file = Path(tmp) / "prueba-local.pdf"
        file.write_bytes(document("Hola SonoPDF"))
        page.locator("#file-input").set_input_files(str(file))
        page.locator("#reader").wait_for(state="visible", timeout=30000)
        page.wait_for_function("document.querySelector('#reading-text')?.textContent?.includes('Hola SonoPDF')", timeout=30000)
        assert page.locator("#document-name").inner_text().strip()
        assert page.locator("#play").is_enabled() or page.locator("#speech-warning").is_visible()

    # A damaged but correctly named PDF must report an error while retaining
    # the last successfully opened document; no fake narration is generated.
    with tempfile.TemporaryDirectory() as tmp:
        broken = Path(tmp) / "archivo-danado.pdf"
        broken.write_bytes(b"%PDF-1.7\\nbroken content\\n%%EOF")
        page.locator("#file-input").set_input_files(str(broken))
        page.locator("#message.error").wait_for(state="visible", timeout=30000)
        assert page.locator("#document-name").inner_text() == "prueba-local.pdf"
        assert "Hola SonoPDF" in page.locator("#reading-text").inner_text()

        # A graphic-only PDF is readable as a document, but no OCR is claimed.
        graphic = Path(tmp) / "pagina-sin-texto.pdf"
        graphic.write_bytes(document(None))
        page.locator("#file-input").set_input_files(str(graphic))
        page.locator("#reading-text .blank-page").wait_for(state="visible", timeout=30000)
        assert "no contiene texto seleccionable" in page.locator("#reading-text").inner_text().lower()
        assert "OCR" in page.locator("#message").inner_text()
        assert page.locator("#play").is_disabled()

        empty = Path(tmp) / "archivo-vacio.pdf"
        empty.write_bytes(b"")
        page.locator("#file-input").set_input_files(str(empty))
        assert "vacío" in page.locator("#message.error").inner_text()
        assert page.locator("#document-name").inner_text() == "pagina-sin-texto.pdf"

        # A password-protected PDF is refused with its reason, keeping the open document.
        page.locator("#file-input").set_input_files(str(FIXTURES / "con-contrasena.pdf"))
        page.wait_for_function("document.querySelector('#message.error')?.textContent.includes('contraseña')", timeout=30000)
        assert page.locator("#document-name").inner_text() == "pagina-sin-texto.pdf"

        # Restricted permissions alone (no opening password) do not prevent reading.
        page.locator("#file-input").set_input_files(str(FIXTURES / "permisos-restringidos.pdf"))
        page.wait_for_function("document.querySelector('#reading-text').textContent.includes('Solo permisos restringidos.')", timeout=30000)

        # Chinese has no spaces: fragments end at sentence marks and the duration is realistic.
        chinese = Path(tmp) / "chino.pdf"
        chinese.write_bytes(chinese_document())
        page.locator("#file-input").set_input_files(str(chinese))
        page.wait_for_function("document.querySelector('#document-name').textContent === 'chino.pdf'", timeout=30000)
        fragments = page.locator(".reading-chunk").all_text_contents()
        assert "".join(fragments) == CHINESE, fragments
        assert len(fragments) > 1 and all(fragment.endswith("！") for fragment in fragments), fragments
        minutes, seconds = page.locator("#progress-label").inner_text().split(" / ")[1].split(":")
        assert int(minutes) * 60 + int(seconds) > 60, (minutes, seconds)

        # Close to the 30 MB limit and with many pages: first and last pages are readable.
        large = Path(tmp) / "grande.pdf"
        large.write_bytes(large_document(400, 29 * 1024 * 1024))
        assert 29 * 1024 * 1024 < large.stat().st_size <= 30 * 1024 * 1024
        page.locator("#file-input").set_input_files(str(large))
        page.wait_for_function("document.querySelector('#document-name').textContent === 'grande.pdf'", timeout=60000)
        assert "Pagina numero 1 del" in page.locator("#reading-text").inner_text()
        page.locator("#page-select").select_option("399")
        assert "Pagina numero 400 del" in page.locator("#reading-text").inner_text()

        oversized = Path(tmp) / "excesivo.pdf"
        oversized.write_bytes(large_document(1, 30 * 1024 * 1024))
        page.locator("#file-input").set_input_files(str(oversized))
        page.wait_for_function("document.querySelector('#message.error')?.textContent.includes('30 MB')", timeout=30000)
        assert page.locator("#document-name").inner_text() == "grande.pdf"

    # PDF bytes stay in browser memory: network requests may load only app assets.
    escaped = [url for url in requests if urlparse(url).netloc != urlparse(BASE).netloc]
    assert not escaped, ("third-party requests", escaped)
    assert not any("prueba-local.pdf" in url for url in requests)
    print("SonoPDF: local, protected, Chinese and large PDFs, privacy boundary, help controls and 320–1280 px validated")
    browser.close()
