"""Atualize o HTML estático com python3 tools/configure.py, sem servidor ou pacotes."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
PHONE = "5519991556904"
YEARS = None  # Ativar somente após confirmação de Henderson.
BRAND = "heritage-royal"  # ou signature-classic
MESSAGES = {
    "horario": "Olá, Henderson! Vim pelo site e gostaria de agendar um horário.",
    "habitual": "Olá, Henderson! Vim pelo site e gostaria de agendar meu corte habitual.",
    "estilo": "Olá, Henderson! Vim pelo site e gostaria de conversar sobre um novo estilo.",
    "hoje": "Olá, Henderson! Vim pelo site. Você tem algum horário disponível hoje?",
    "corte": "Olá, Henderson! Vim pelo site e gostaria de conversar sobre um corte de cabelo.",
    "referencia": "Olá, Henderson! Vim pelo site e gostaria de mostrar uma referência de corte.",
    "loja": "Olá, Henderson! Vim pelo site e gostaria de consultar os produtos da mini conveniência.",
}
# Perfil e rotas verificados no Maps em 18/12/2026. O WhatsApp é independente do telefone do Maps.
GOOGLE = {
    "profile": "https://www.google.com/maps/search/?api=1&query=Sal%C3%A3o+Henderson+Reis+Valinhos+SP&query_place_id=ChIJBfNp5aHNyJQRI2dM_zactqU",
    "directions": "https://www.google.com/maps/dir/?api=1&destination=Sal%C3%A3o+Henderson+Reis+Valinhos+SP&destination_place_id=ChIJBfNp5aHNyJQRI2dM_zactqU",
    "reviews": "https://www.google.com/maps/place/Sal%C3%A3o+Henderson+Reis/@-22.9405733,-46.9749221,17z/data=!4m8!3m7!1s0x94c8cda1e569f305:0xa5b69c36ff4c6723!8m2!3d-22.9405733!4d-46.9749221!9m1!1b1!16s%2Fg%2F11g72xc_mm",
    "write": "https://search.google.com/local/writereview?placeid=ChIJBfNp5aHNyJQRI2dM_zactqU",
    "qr": "assets/images/avaliar-salao.png"
}
LOGOS = {"heritage-royal": (380, 380), "signature-classic": (520, 347)}


def configure(html):
    if not re.fullmatch(r"55\d{11}", PHONE):
        raise ValueError("Número nacional com DDI e DDD")
    if YEARS is not None and (type(YEARS) is not int or YEARS < 1):
        raise ValueError("Use um inteiro positivo ou None para desativar")
    counter = 'hidden' if YEARS is None else f'data-years="{YEARS}"'
    unit = "ano" if YEARS == 1 else "anos"
    html, count = re.subn(r'<p class="career" [^>]+>.*?</p>',
                          f'<p class="career" {counter}><b>{YEARS or ""}</b> {unit} de profissão</p>', html)
    assert count == 1
    w, h = LOGOS[BRAND]
    source = f"assets/images/branding/logo-{BRAND}.webp"
    assert (ROOT / source).is_file()
    html = re.sub(r'data-brand="[^"]*"', f'data-brand="{BRAND}"', html)
    html = re.sub(r'data-logo src="[^"]*" width="\d+" height="\d+"',
                  f'data-logo src="{source}" width="{w}" height="{h}"', html)
    html = re.sub(r'data-phone>[^<]*<', f'data-phone>({PHONE[2:4]}) {PHONE[4:9]}-{PHONE[9:]}<', html)
    for key, message in MESSAGES.items():
        link = f"https://wa.me/{PHONE}?text={quote(message, safe='')}"
        html, count = re.subn(f'data-whatsapp="{key}" href="[^"]*"',
                              f'data-whatsapp="{key}" href="{link}"', html)
        assert count, key
    assert len(re.findall(r'data-whatsapp=', html)) == len(re.findall(r'href="https://wa.me/', html))
    for key, target in GOOGLE.items():
        if key == "qr":
            if target and not (GOOGLE["write"] and target.startswith("assets/") and (ROOT / target).is_file()):
                raise ValueError("QR exige imagem local e avaliações aprovadas")
            attr = "src"
        else:
            if target and not target.startswith("https://"):
                raise ValueError("Use HTTPS")
            attr = "href"
        value = f'{attr}="{escape(target)}"' if target else 'hidden'
        html, n = re.subn(f'data-google="{key}"(?: hidden| {attr}="[^"]*")',
                          f'data-google="{key}" {value}', html)
        assert n == 1, key
    return html


if __name__ == "__main__":
    path = ROOT / "index.html"
    path.write_text(configure(path.read_text(encoding="utf-8")), encoding="utf-8")
