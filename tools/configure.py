"""Atualize o HTML estático com python3 tools/configure.py, sem servidor ou pacotes."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
PHONE = "5519991556904"
BRAND = "heritage-royal"  # ou signature-classic
MESSAGES = {
    "horario": "Olá, Henderson! Vim pelo site e gostaria de agendar um horário.",
    "habitual": "Olá, Henderson! Vim pelo site e gostaria de agendar meu corte habitual.",
    "estilo": "Olá, Henderson! Vim pelo site e gostaria de conversar sobre um novo estilo.",
    "hoje": "Olá, Henderson! Vim pelo site. Você tem algum horário disponível hoje?",
    "corte": "Olá, Henderson! Vim pelo site e gostaria de conversar sobre um corte de cabelo.",
    "cor": "Olá, Henderson! Vim pelo site e gostaria de consultar as opções de coloração.",
    "escova": "Olá, Henderson! Vim pelo site e gostaria de consultar a disponibilidade para escova.",
    "loja": "Olá, Henderson! Vim pelo site e gostaria de consultar os produtos da mini conveniência.",
}
# Somente links homologados. Sem coordenadas inferidas ou rotas para homônimos.
GOOGLE = {"directions": "", "reviews": "", "profile": "", "qr": ""}
LOGOS = {"heritage-royal": (380, 380), "signature-classic": (520, 347)}


def configure(html):
    if not re.fullmatch(r"55\d{11}", PHONE):
        raise ValueError("Número nacional com DDI e DDD")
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
            if target and not (GOOGLE["reviews"] and target.startswith("assets/") and (ROOT / target).is_file()):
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
