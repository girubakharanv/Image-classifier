from pathlib import Path
from functools import lru_cache
from base64 import b64encode

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
# Masthead, headline, figure caption, paper, ink, accent
STYLES = {
    "selvedge": ("Selvedge", "Cut from<br>the cloth.", "Indigo twill / Trouser", "#fff1ca", "#302d40", "#843d21"),
}
PAGES = {"home": "Home", "prediction": "Prediction", "about": "About the model", "contact": "Contact"}

@lru_cache(maxsize=16)
def uri(filename, mime):
    data = b64encode((ASSETS / filename).read_bytes()).decode()
    return f"data:{mime};base64,{data}"

def stylesheet(style="selvedge"):
    _, _, _, paper, ink, accent = STYLES[style]
    sheet = (ROOT / "style.css").read_text()
    return f"""<style>@font-face{{font-family:Edition;src:url('{uri(style+'.ttf','font/ttf')}')}}
    :root{{--paper:{paper};--ink:{ink};--accent:{accent};--image:url('{uri(style+'.webp','image/webp')}')}}
    {sheet}</style>"""

def section(style="selvedge", page="home", preview=False):
    name, headline, caption, *_ = STYLES[style]
    def url(key):
        return f"{style}.html" if preview else f"?page={key}"
    def link(key, label):
        if preview and key != "home":
            return f'<span>{label}</span>'
        current = ' aria-current="page"' if page == key else ''
        return f'<a href="{url(key)}" target="_self"{current}>{label}</a>'
    nav = ''.join(link(k,v) for k,v in PAGES.items())
    heading = headline if page == "home" else PAGES[page]
    note = {"home":"Upload a single fashion item and let the CNN identify its category.",
            "prediction":"Inspect the image your CNN sees and compare its three closest matches.",
            "about":"Inside the convolutional network trained on Fashion-MNIST.",
            "contact":"Meet the developer behind Selvedge and Fashion-MNIST Studio."}[page]
    action = ('<span class="action">Classify an image</span>' if preview else f'<a class="action" href="{url("prediction")}" target="_self">Classify an image</a>') if page=="home" else ''
    return f"""<div class="edition {style}"><header class="mast"><b>{name}</b><nav aria-label="Sections">{nav}</nav></header>
    <section class="hero {'compact' if page!='home' else ''}"><div class="copy"><div class="eyebrow">Fashion-MNIST / Image classifier</div>
    <h1>{heading}</h1><p>{note}</p>{action}</div><figure role="img" aria-label="{caption}"><figcaption>{caption}</figcaption></figure></section></div>"""

def developer_card():
    rows = (
        ("GitHub", "github.com/girubakharanv", "https://github.com/girubakharanv", "github", True),
        ("LinkedIn", "linkedin.com/in/girubakharanv/", "https://www.linkedin.com/in/girubakharanv/", "linkedin", True),
        ("Email", "girubakharanv@gmail.com", "mailto:girubakharanv@gmail.com", "email", False),
    )
    items = "".join(
        f'<a class="dev-link" href="{href}"{" target=\"_blank\" rel=\"noopener noreferrer\"" if external else ""}>'
        f'<span class="dev-icon dev-icon-{icon}" aria-hidden="true"></span>'
        f'<span class="dev-meta"><span class="dev-title">{title}</span><span class="dev-sub">{sub}</span></span>'
        f'<span class="dev-arrow" aria-hidden="true">&#8599;</span></a>'
        for title, sub, href, icon, external in rows
    )
    return (
        '<div class="developer">'
        '<div class="eyebrow">Meet the developer</div>'
        '<h2>Girubakharan V</h2>'
        '<p class="bio">I’m a third-year B.Tech AI &amp; Data Science student and aspiring ML engineer. '
        'I built Selvedge to share my Fashion-MNIST image classification model.</p>'
        f'<div class="dev-links">{items}</div>'
        '</div>'
    )
