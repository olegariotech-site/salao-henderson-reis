"""Atualize o HTML estático com python3 tools/configure.py, sem servidor ou pacotes."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
PHONE = "5519991556904"
START_YEAR = 1998
START_CONFIRMED = False  # Confirmação direta da data de início da carreira ainda pendente.
START_REFERENCE = True  # A identidade histórica fornecida pela direção registra 'Desde 1998'.
YEARS = 28  # Publicação de novembro de 2025, sem extrapolar para o ano atual.
EMPORIO = "Empório"
SAME_ADDRESS = True  # Segundo relato presencial da direção: Empório no espaço do salão.
DOCUMENT = ("assets/images/editorial/henderson-reis-registro-trofeu.webp", 280, 396, "Henderson Reis segurando um troféu dourado", "Registro pessoal de Henderson com troféu · premiação e categoria a confirmar.")
PRESS = ()  # Pares de título e URL após verificação de identidade e autorização.
BRAND = "heritage-royal"  # ou signature-classic
MESSAGES = {
    "horario": "Olá, Henderson! Vim pelo site e gostaria de agendar um horário.",
    "habitual": "Olá, Henderson! Vim pelo site e gostaria de agendar meu corte habitual.",
    "estilo": "Olá, Henderson! Vim pelo site e gostaria de conversar sobre um novo estilo.",
    "hoje": "Olá, Henderson! Vim pelo site. Você tem algum horário disponível hoje?",
    "corte": "Olá, Henderson! Vim pelo site e gostaria de conversar sobre um corte de cabelo.",
    "referencia": "Olá, Henderson! Vim pelo site e gostaria de mostrar uma referência de corte.",
    "loja": "Olá, Henderson! Vim pelo site e gostaria de conhecer os produtos disponíveis no Empório.",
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


PRODUCT_MESSAGE = "Olá, Henderson! Vim pelo site do Empório e gostaria de saber mais sobre este produto: {}."
PRODUCTS = [
    # Arquivo sem prefixo, nome de exibição e categoria.
    ("doce-de-leite-doces-thais", "Doce de leite Doces Thais", "Doces"),
    ("azeitonas", "Azeitonas", "Conservas"),
    ("provolone-sabor-verdadeiro", "Provolone Sabor Verdadeiro", "Petiscos"),
    ("conserva-de-pimentas-milaru", "Conserva de pimentas Milaru", "Conservas"),
    ("licor-de-coco-milena-roma", "Licor de coco Milena Roma", "Bebidas"),
    ("batata-chips-brutha", "Batata chips Brutha", "Petiscos"),
    ("doces-em-pedacos-tropical", "Doces em pedaços Tropical", "Doces"),
    ("acucar-cristal-sakas", "Açúcar cristal Sakas", "Mercearia"),
    ("palmito-k30", "Palmito K30", "Conservas"),
    ("cachaca-cabana-don-rico", "Cachaça Cabana Don Rico", "Bebidas"),
]
CATEGORIES = ("Todos", "Doces", "Petiscos", "Conservas", "Mercearia", "Bebidas")
SLIDES = {"doce-de-leite-doces-thais", "conserva-de-pimentas-milaru"}


def region(html, key, markup):
    start, end = f"<!-- {key} -->", f"<!-- /{key} -->"
    before, rest = html.split(start)
    _, after = rest.split(end)
    return before + start + markup + end + after


def catalog():
    buttons, cards = [], []
    for category in CATEGORIES:
        active = str(category == "Todos").lower()
        buttons.append(f'<button type="button" aria-pressed="{active}" data-filter="{category}">{category}</button>')
    for slug, title, category in PRODUCTS:
        original = f"assets/images/emporio/emporio-{slug}.webp"
        thumb = f"assets/images/web/emporio/{slug}.webp"
        assert category in CATEGORIES[1:] and (ROOT / original).is_file() and (ROOT / thumb).is_file()
        name = escape(title)
        slide = ' data-slide' if slug in SLIDES else ''
        cards.append(f"""
          <article data-category="{category}" data-reveal>
            <a class="product-picture" href="../{original}" aria-label="Ampliar imagem de {name}">
              <img{slide} loading="lazy" src="../{thumb}" width="416" height="416" alt="{name}">
            </a>
            <small>{category}</small>
            <h3>{name}</h3>
            <a class="text-link" data-whatsapp="{slug}" href=""><svg aria-hidden="true"><use href="#wa"/></svg><span>Consultar<span class="sr-only"> {name} pelo WhatsApp</span></span></a>
          </article>""")
    return f"""
        <div class="filters" role="group" aria-label="Filtrar por categoria" hidden>
          {chr(10).join('          ' + b for b in buttons).lstrip()}
        </div>
        <p class="sr-only" role="status" id="results"></p>
        <div class="products">{''.join(cards)}
        </div>
        """


def story(html):
    if YEARS is not None and (type(YEARS) is not int or YEARS < 1):
        raise ValueError("Use um inteiro positivo ou None para desativar")
    seal = "" if START_CONFIRMED or START_REFERENCE else " hidden"
    html = re.sub(r'<span data-since.*?</span>', f'<span data-since{seal}>Desde {START_YEAR}</span>', html)
    origin = str(START_YEAR) if START_CONFIRMED or START_REFERENCE else "Valinhos"
    html = re.sub(r'<span data-origin>.*?</span>', f'<span data-origin>{origin}</span>', html)
    label = "Início da trajetória profissional" if START_CONFIRMED else ("Uma história em Valinhos" if START_REFERENCE else "O ofício de barbeiro")
    html = re.sub(r'<span data-milestone>.*?</span>', f'<span data-milestone>{label}</span>', html)
    experience = ""
    if YEARS:
        experience = (f'<p class="career" data-years="{YEARS}"><b>{YEARS}</b> anos de atuação em Valinhos'
                      '<small>Tempo de atuação citado na <a href="#reconhecimento">publicação do Óscar da Beleza</a> de novembro de 2025.</small></p>')
    html = region(html, "experiência", experience)
    photo = ""
    if DOCUMENT:
        image, w, h, alt, credit = DOCUMENT
        assert image.startswith("assets/images/") and (ROOT / image).is_file() and alt and credit
        photo = (f'<figure><img loading="lazy" src="{escape(image)}" width="{w}" height="{h}" alt="{escape(alt)}">'
                 f'<figcaption>{escape(credit)}</figcaption></figure>')
    html = region(html, "documento", photo)
    articles = ""
    if PRESS:
        links = []
        for title, url in PRESS:
            assert url.startswith("https://") and title
            links.append(f'<a class="text-link" rel="noreferrer" href="{escape(url)}">{escape(title)}</a>')
        articles = '<section class="wrap press padded"><h2>Na imprensa</h2>' + ''.join(links) + '</section>'
    return region(html, "imprensa", articles)


def contacts(html):
    if not re.fullmatch(r"55\d{11}", PHONE):
        raise ValueError("Número nacional com DDI e DDD")
    messages = dict(MESSAGES)
    messages.update({slug: PRODUCT_MESSAGE.format(name) for slug, name, _ in PRODUCTS})

    def link(match):
        key = match[1]
        message = messages[key]
        if key == "loja" or key not in MESSAGES:
            message = message.replace("Empório", EMPORIO)
        url = f"https://wa.me/{PHONE}?text={quote(message, safe='')}"
        return f'data-whatsapp="{key}" href="{url}"'

    html, count = re.subn(r'data-whatsapp="([^"]+)" href="[^"]*"', link, html)
    assert count == html.count("data-whatsapp=") == html.count('href="https://wa.me/')
    html = re.sub(r'<span data-emporio>[^<]+</span>', lambda _: f'<span data-emporio>{escape(EMPORIO)}</span>', html)
    return re.sub(r'data-phone>[^<]*<', f'data-phone>({PHONE[2:4]}) {PHONE[4:9]}-{PHONE[9:]}<', html)


def shop(html):
    html = region(html, "produtos", catalog())
    html = re.sub(r'<title>.*?</title>', lambda _: f'<title>{escape(EMPORIO)} | Henderson Reis · Valinhos, SP</title>', html)
    address = ""
    if SAME_ADDRESS and GOOGLE["directions"]:
        address = f'<a class="text-link" href="{escape(GOOGLE["directions"])}">Como chegar ao salão e ao {escape(EMPORIO)}</a>'
    return contacts(region(html, "endereço", address))


def configure(html):
    html = story(html)
    w, h = LOGOS[BRAND]
    source = f"assets/images/branding/logo-{BRAND}.webp"
    assert (ROOT / source).is_file()
    html = re.sub(r'data-brand="[^"]*"', f'data-brand="{BRAND}"', html)
    html = re.sub(r'data-logo src="[^"]*" width="\d+" height="\d+"',
                  f'data-logo src="{source}" width="{w}" height="{h}"', html)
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
    return contacts(html)


if __name__ == "__main__":
    for source, render in [("index.html", configure), ("emporio/index.html", shop)]:
        path = ROOT / source
        path.write_text(render(path.read_text(encoding="utf-8")), encoding="utf-8")
