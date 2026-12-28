#!/usr/bin/env python3
"""Write dockapps/index.html and en/dockapps/index.html from dockapps.json.

The look comes from the style sheet of the home page, so a change there reaches
both pages on the next run.
"""

import json
from collections import Counter
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent
RAW = "https://raw.githubusercontent.com/big-windowmaker/big-wm/main/themes"
CENTER = "https://github.com/big-windowmaker/big-wm-dockapp-center"

INSTALLABLE = ("package", "source")
CATEGORIES = {
    "Astronomia": "Astronomy",
    "Bandeja": "Tray",
    "Bibliotecas": "Libraries",
    "Clima": "Weather",
    "Diversos": "Miscellaneous",
    "E-mail": "Mail",
    "Energia": "Power",
    "Ferramentas": "Tools",
    "Jogos e animações": "Games and animations",
    "Lançadores": "Launchers",
    "Matemática": "Mathematics",
    "Rede": "Network",
    "Relógios e agenda": "Clocks and calendar",
    "Sistema": "System",
    "Som e vídeo": "Sound and video",
    "Teclado": "Keyboard",
}
SOURCES_EN = {
    "AUR antigo": "old AUR",
    "Arquivo WM": "WM archive",
    "Central Big": "Big Center",
    "Site listado": "Listed site",
    "Site preservado": "Preserved site",
    "lista": "list",
    "versão 1.2.4": "version 1.2.4",
}

PT = {
    "lang": "pt-BR",
    "locale": "pt_BR",
    "path": "dockapps/",
    "root": "../",
    "title": "DockApps para Window Maker: {total} programas de 64 pixels",
    "description": "{total} dockapps para Window Maker com imagem, descrição e links para baixar. {installable} instalam pela Central de DockApps do Big WindowMaker.",
    "skip": "Pular para o conteúdo",
    "dock": [
        ("inicio", "Início", RAW + "/logo/big-wm.svg"),
        ("download", "Download", "icons/gnustep-icons/FileIcon_CD.png"),
        ("funcionalidades", "Funcionalidades", RAW + "/icons/svg/apps.svg"),
        ("capturas", "Capturas de tela", RAW + "/icons/svg/xv.svg"),
        ("changelog", "Changelog", RAW + "/icons/svg/timer.svg"),
        ("howto", "How-to", "icons/windowmaker/expert.png"),
        ("comunidade", "Comunidade e fórum", "icons/gnustep-icons/MailIcon_addresses.png"),
        ("contato", "Contato", "icons/gnustep-icons/MailIcon_create.png"),
    ],
    "other": '<a href="../en/dockapps/" hreflang="en" title="English version" aria-label="EN: English version" lang="en"><img src="../icons/gnustep-icons/PrefsIcon_Localisation.png" alt=""><b>EN</b></a>',
    "window": "Big WindowMaker: DockApps",
    "intro": """<h2 id="dockapps">DockApps para Window Maker</h2>
  <p>Um dockapp é um programa que cabe num ladrilho de 64 pixels no Dock ou no Clip: um relógio, um medidor, um controle de volume, um aquário. Esta página reúne <strong>{total}</strong> deles, dos anos 1990 até hoje, com imagem, descrição e links.</p>
  <ul>
    <li><strong>{installable} instalam pela Central de DockApps</strong>: {package} em pacote e {source} compilados do código-fonte no seu computador.</li>
    <li>{manual} podem funcionar com um ajuste seu ou com o aparelho certo: baixe o código e adicione à mão.</li>
    <li>{obsolete} não funcionam mais num sistema atual, e a ficha diz por quê. Outros {library} são bibliotecas, que servem a quem escreve dockapps.</li>
    <li>De {gone} não conseguimos o código-fonte: {archive} só aparecem no arquivo histórico.</li>
  </ul>
  <h3 id="instalar">Como instalar</h3>
  <ol>
    <li>Tenha a <a href="{center}/releases">Central de DockApps</a> na versão 0.2.0 ou mais nova. No Big WindowMaker, ela chega com <code>sudo pacman -Syu big-wm-dockapp-center</code>; depois, saia e entre na sessão.</li>
    <li>Clique em <b>Instalar pela Central</b> na ficha. A Central abre no dockapp escolhido e mostra a prévia; nada é instalado sem você confirmar.</li>
    <li>Use <b>Adicionar ao Dock</b> ou <b>Adicionar ao Clip</b>, quantas vezes quiser.</li>
  </ol>
  <p>Baixou o código de outro lugar, como o <a href="https://www.dockapps.net/">DockApps.net</a>? Na Central, abra <i>Mais &gt; Adicionar dockapp local…</i> e escolha o arquivo.</p>""",
    "outro": """<h2 id="sobre">Sobre a lista</h2>
  <p>Cada nome pode reunir projetos homônimos ou forks. Páginas e downloads antigos podem estar fora do ar. “Arquivo WM” aponta para o antigo dockapps.windowmaker.org, guardado pelo Internet Archive. “Site listado” é a página indicada na ficha original.</p>
  <p>As imagens mostram programas que mantêm as próprias licenças: vêm da prévia da Central, do DockApps.net ou do código-fonte de cada um. Ladrilho com interrogação: não encontramos imagem.</p>
  <p><a href="{root}dockapps/dockapps.json" download>Baixar a lista completa em JSON</a></p>""",
    "collections": "Os {count} acervos consultados",
    "states": {
        "package": "Instala em pacote",
        "source": "Instala do código-fonte",
        "manual": "Pede ajuste ou aparelho",
        "obsolete": "Não funciona em sistema atual",
        "library": "Biblioteca",
        "lost": "Código não encontrado",
        "archive": "Só no arquivo histórico",
    },
    "modes": [
        ("", "Todos"),
        ("center", "Instaláveis"),
        ("explore", "Para explorar"),
        ("offsite", "Fora do DockApps.net"),
        ("github", "GitHub"),
        ("archive", "Só no arquivo"),
    ],
    "explore_note": "Primeiro vêm os que instalam pela Central. “Para explorar”: fora da Central e do DockApps.net, com alguma fonte além do arquivo histórico.",
    "catalog": "Catálogo",
    "selection": "Seleção",
    "search": "Buscar",
    "placeholder": "Nome, função ou link",
    "category": "Categoria",
    "all_categories": "Todas as categorias",
    "source_label": "Fonte",
    "all_sources": "Todas as fontes",
    "state": "Situação",
    "all_states": "Todas as situações",
    "clear": "Limpar",
    "count": "{n} dockapps",
    "count_one": "1 dockapp",
    "export": "Exportar a seleção",
    "none": "Nenhum dockapp encontrado. Limpe os filtros ou tente outro nome.",
    "install": "Instalar pela Central",
    "download": "Baixar o código",
    "download_folder": "Baixar a coleção",
    "folder": "A coleção traz vários dockapps; este está na pasta <code>{folder}</code>.",
    "links_of": "Links de {name}",
    "no_text": "Sem descrição: só o nome ficou nos índices que consultamos.",
    "csv": ["Nome", "Categoria", "Situação", "Descrição", "Links"],
    "footer": '<a href="../">Voltar à página inicial</a>',
}

EN = {
    "lang": "en",
    "locale": "en_US",
    "path": "en/dockapps/",
    "root": "../../",
    "title": "Dockapps for Window Maker: {total} programs of 64 pixels",
    "description": "{total} dockapps for Window Maker with pictures, descriptions and download links. {installable} install through the DockApp Center of Big WindowMaker.",
    "skip": "Skip to content",
    "dock": [
        ("inicio", "Home", RAW + "/logo/big-wm.svg"),
        ("download", "Download", "icons/gnustep-icons/FileIcon_CD.png"),
        ("funcionalidades", "Features", RAW + "/icons/svg/apps.svg"),
        ("capturas", "Screenshots", RAW + "/icons/svg/xv.svg"),
        ("changelog", "Changelog", RAW + "/icons/svg/timer.svg"),
        ("howto", "How-to", "icons/windowmaker/expert.png"),
        ("comunidade", "Community and forum", "icons/gnustep-icons/MailIcon_addresses.png"),
        ("contato", "Contact", "icons/gnustep-icons/MailIcon_create.png"),
    ],
    "other": '<a href="../../dockapps/" hreflang="pt-BR" title="Versão em português" aria-label="PT: Versão em português" lang="pt-BR"><img src="../../icons/gnustep-icons/PrefsIcon_Localisation.png" alt=""><b>PT</b></a>',
    "window": "Big WindowMaker: Dockapps",
    "intro": """<h2 id="dockapps">Dockapps for Window Maker</h2>
  <p>A dockapp is a program that fits in a 64-pixel tile on the Dock or the Clip: a clock, a meter, a volume control, an aquarium. This page gathers <strong>{total}</strong> of them, from the 1990s to today, with pictures, descriptions and links.</p>
  <ul>
    <li><strong>{installable} install through the DockApp Center</strong>: {package} as packages and {source} built from source on your computer.</li>
    <li>{manual} may work once you configure them, or with the right device: download the source and add it by hand.</li>
    <li>{obsolete} no longer work on a current system, and each entry says why. Another {library} are libraries, for those who write dockapps.</li>
    <li>We could not get the source code of {gone}: {archive} appear only in the historic archive.</li>
  </ul>
  <h3 id="instalar">How to install</h3>
  <ol>
    <li>Have the <a href="{center}/releases">DockApp Center</a>, version 0.2.0 or newer. On Big WindowMaker, get it with <code>sudo pacman -Syu big-wm-dockapp-center</code>, then log out and back in.</li>
    <li>Click <b>Install with the Center</b> in an entry. The Center opens on that dockapp and shows its preview; nothing is installed until you confirm.</li>
    <li>Use <b>Add to the Dock</b> or <b>Add to the Clip</b>, as many times as you like.</li>
  </ol>
  <p>Downloaded the source elsewhere, such as <a href="https://www.dockapps.net/">DockApps.net</a>? In the Center, open <i>More &gt; Add a local dockapp…</i> and choose the file.</p>""",
    "outro": """<h2 id="sobre">About the list</h2>
  <p>One name may gather projects that share it, or forks. Old pages and downloads may be offline. “WM archive” points to the former dockapps.windowmaker.org, kept by the Internet Archive. “Listed site” is the page the original entry named.</p>
  <p>The pictures show programs that keep their own licenses: they come from the preview of the Center, from DockApps.net or from the source code of each one. A tile with a question mark: we found no picture.</p>
  <p><a href="{root}dockapps/dockapps.json" download>Download the whole list as JSON</a>, with the categories and sources in Portuguese</p>""",
    "collections": "The {count} collections consulted",
    "states": {
        "package": "Installs as a package",
        "source": "Installs from source",
        "manual": "Needs setup or a device",
        "obsolete": "Does not work on a current system",
        "library": "Library",
        "lost": "Source not found",
        "archive": "Historic archive only",
    },
    "modes": [
        ("", "All"),
        ("center", "Installable"),
        ("explore", "To explore"),
        ("offsite", "Not on DockApps.net"),
        ("github", "GitHub"),
        ("archive", "Archive only"),
    ],
    "explore_note": "Those the Center installs come first. “To explore”: not in the Center nor on DockApps.net, with some source besides the historic archive.",
    "catalog": "Catalog",
    "selection": "Selection",
    "search": "Search",
    "placeholder": "Name, function or link",
    "category": "Category",
    "all_categories": "All categories",
    "source_label": "Source",
    "all_sources": "All sources",
    "state": "Status",
    "all_states": "All statuses",
    "clear": "Clear",
    "count": "{n} dockapps",
    "count_one": "1 dockapp",
    "export": "Export the selection",
    "none": "No dockapp found. Clear the filters or try another name.",
    "install": "Install with the Center",
    "download": "Download the source",
    "download_folder": "Download the collection",
    "folder": "The collection has several dockapps; this one is in the folder <code>{folder}</code>.",
    "links_of": "Links of {name}",
    "no_text": "No description: only the name was left in the indexes we consulted.",
    "csv": ["Name", "Category", "Status", "Description", "Links"],
    "footer": '<a href="../">Back to the home page</a>',
}

STYLE = """
/* Catalog of dockapps */
:root { --field: #fff; }
@media (prefers-color-scheme: dark) { :root { --field: #1d1d1f; } }
.filters { margin: 0 0 1rem; padding: .75rem 1rem; background: var(--well); box-shadow: var(--sunken); }
.modes, .fields, .export { display: flex; flex-wrap: wrap; gap: .5rem; }
.modes, .fields { margin-bottom: .75rem; }
.fields label { flex: 1 1 11rem; min-width: 0; font-size: .8125rem; }
.fields label:first-child { flex-basis: 100%; }
.fields :is(input, select) { display: block; width: 100%; min-height: 40px; margin-top: .2rem; padding: .25rem .5rem; border: 1px solid #000; border-radius: 0; background: var(--field); color: var(--ink); font: inherit; font-size: 1rem; }
.filters button, .apps .button {
  min-height: 40px;
  padding: .2rem .8rem;
  border: 1px solid #000;
  background: linear-gradient(var(--face-top), var(--face));
  box-shadow: var(--bevel);
  color: var(--ink);
  font: inherit;
  font-size: .875rem;
  font-weight: bold;
  cursor: pointer;
}
.filters button:hover { filter: brightness(1.08); }
.filters button:active { box-shadow: var(--sunken); }
.filters button[aria-pressed="true"] { background: #000; color: #fff; box-shadow: inset 1px 1px 0 #777; }
@media (forced-colors: active) { .filters button[aria-pressed="true"] { forced-color-adjust: none; background: Highlight; color: HighlightText; } }
.export { align-items: center; justify-content: space-between; }
.export span { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; font-size: .875rem; }
.export output { font-size: 1rem; font-weight: bold; }
.filters p { margin: 0 0 .75rem; font-size: .8125rem; }
.apps { display: grid; grid-template-columns: 1fr 1fr; gap: 0 2.25rem; max-width: none; margin: 0; padding: 0; list-style: none; }
.apps li { display: grid; grid-template-columns: 64px minmax(0, 1fr); column-gap: .9rem; align-content: start; margin: 0; padding: 1rem 0; border-bottom: 1px solid var(--rule); content-visibility: auto; contain-intrinsic-size: auto 11rem; }
.apps li[hidden] { display: none; }
.apps li:target { background: var(--well); }
.apps :is(img, .blank) { grid-row: span 9; width: 64px; height: 64px; image-rendering: pixelated; }
.apps .blank { display: grid; place-items: center; border: 1px solid #000; background: linear-gradient(135deg, var(--face-top), var(--face-bottom)); box-shadow: var(--bevel); font-size: 1.75rem; font-weight: bold; }
.apps h3 { margin: 0; font-size: 1rem; overflow-wrap: anywhere; }
.apps p { margin: 0 0 .35rem; font-size: .9375rem; }
.apps :is(.state, .folder) { font-size: .8125rem; }
.apps .get { display: flex; flex-wrap: wrap; gap: .5rem; margin: .15rem 0 .5rem; }
.apps .links { font-size: .8125rem; line-height: 1.9; }
.apps .links a { display: inline-block; margin-right: .75rem; }
@media (max-width: 720px) {
  .apps { grid-template-columns: 1fr; }
  .fields label { flex-basis: 100%; }
}
"""

SCRIPT = """
(() => {
  const text = JSON.parse(document.getElementById("text").textContent);
  const cards = [...document.querySelectorAll(".apps li")];
  const [query, category, source, state] = ["q", "category", "source", "state"].map((id) => document.getElementById(id));
  const modes = [...document.querySelectorAll(".modes button")];
  const none = document.getElementById("none");
  const plain = (string) => string.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase();
  const links = (card) => [...card.querySelectorAll('a[href^="http"]')];
  const index = cards.map((card) => plain([...card.querySelectorAll("h3, .state, .text, .why, .links")].map((part) => part.textContent).join(" ")) + " " + links(card).map((link) => link.href).join(" ").toLowerCase());
  let mode = "";

  const apply = () => {
    const words = plain(query.value).split(/\\s+/).filter(Boolean);
    let shown = 0;
    cards.forEach((card, i) => {
      const { c, s, f, m } = card.dataset;
      const match = (!category.value || c === category.value)
        && (!state.value || s === state.value)
        && (!source.value || f.split("|").includes(source.value))
        && (!mode || m.split(" ").includes(mode))
        && words.every((word) => index[i].includes(word));
      card.hidden = !match;
      shown += match;
    });
    document.getElementById("count").value = shown === 1 ? text.count_one : text.count.replace("{n}", shown);
    none.hidden = shown > 0;
  };
  const setMode = (value) => {
    mode = value;
    for (const button of modes) button.setAttribute("aria-pressed", button.value === mode);
  };
  const clear = () => {
    for (const field of [query, category, source, state]) field.value = "";
    setMode("");
    apply();
  };
  const save = (name, type, body) => {
    const link = document.createElement("a");
    link.href = URL.createObjectURL(new Blob([body], { type }));
    link.download = name;
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 1000);
  };
  const selection = () => cards.filter((card) => !card.hidden).map((card) => ({
    name: card.querySelector("h3").textContent,
    category: card.dataset.c,
    state: text.states[card.dataset.s],
    description: card.querySelector(".text")?.textContent ?? "",
    links: links(card).map((link) => ({ source: link.textContent, url: link.href })),
  }));
  const cell = (value) => `"${value.replaceAll('"', '""')}"`;

  query.addEventListener("input", apply);
  for (const field of [category, source, state]) field.addEventListener("change", apply);
  for (const button of modes) button.addEventListener("click", () => { setMode(button.value); apply(); });
  document.getElementById("clear").addEventListener("click", () => { clear(); query.focus(); });
  document.getElementById("csv").addEventListener("click", () => {
    const rows = selection().map((app) => [app.name, app.category, app.state, app.description, app.links.map((link) => link.url).join(" ")]);
    save("dockapps.csv", "text/csv", "\\ufeff" + [text.csv, ...rows].map((row) => row.map(cell).join(",")).join("\\r\\n") + "\\r\\n");
  });
  document.getElementById("json").addEventListener("click", () => save("dockapps.json", "application/json", JSON.stringify(selection(), null, 2) + "\\n"));
  addEventListener("hashchange", () => {
    if (document.querySelector(":target")?.hidden) { clear(); document.querySelector(":target").scrollIntoView(); }
  });
  document.querySelector(".filters").hidden = false;
  apply();
})();
"""


def between(text, start, end):
    """The part of text from start up to end; both must be there."""
    first = text.index(start)
    return text[first : text.index(end, first)]


def home_style():
    page = (SITE / "index.html").read_text(encoding="utf-8")
    style = between(page, ":root {", "</style>")
    return (
        between(style, ":root {", "/* Hero:")
        + between(style, "/* Content */", "table {")
        + between(style, "details {", "@media (max-width: 720px)")
        + style[style.index("@media (max-width: 720px)") :]
    )


def source_family(name):
    return name.split(" · ")[0]


def modes_of(app):
    installable = app["state"] in INSTALLABLE
    modes = []
    if installable:
        modes.append("center")
    if not app["dockapps_net"]:
        modes.append("offsite")
        if not installable and app["state"] != "archive" and app["state"] != "library":
            modes.append("explore")
    if any(source_family(link["source"]) == "GitHub" for link in app["links"]):
        modes.append("github")
    if app["state"] == "archive":
        modes.append("archive")
    return " ".join(modes)


def translate_category(category, words):
    return category if words is PT else CATEGORIES[category]


def translate_source(source, words):
    return source if words is PT else " · ".join(SOURCES_EN.get(part, part) for part in source.split(" · "))


def families_of(app, words):
    """The sources of the links, without repeats, in the order of the links."""
    return list(dict.fromkeys(translate_source(source_family(link["source"]), words) for link in app["links"]))


def card(app, words):
    language = "pt" if words is PT else "en"
    name = escape(app["name"])
    category = escape(translate_category(app["category"], words))
    families = families_of(app, words)
    if "image" in app:
        picture = f'<img src="{words["root"]}dockapps/img/{escape(app["image"])}" width="64" height="64" alt="" loading="lazy">'
    else:
        picture = '<span class="blank" aria-hidden="true">?</span>'
    parts = [
        f'<li id="{escape(app["id"])}" data-c="{category}" data-s="{app["state"]}" data-f="{escape("|".join(families))}" data-m="{modes_of(app)}">',
        picture,
        f"<h3>{name}</h3>",
        f'<p class="state">{category} · <b>{words["states"][app["state"]]}</b></p>',
    ]
    if "text" in app:
        parts.append(f'<p class="text">{escape(app["text"][language])}</p>')
    else:
        parts.append(f'<p>{words["no_text"]}</p>')
    if "why" in app:
        parts.append(f'<p class="why">{escape(app["why"][language])}</p>')
    buttons = []
    if app["state"] in INSTALLABLE:
        buttons.append(f'<a class="button" href="big-wm-dockapp:{escape(app["id"])}" aria-label="{words["install"]}: {name}">{words["install"]}</a>')
    if "download" in app:
        label = words["download_folder" if "folder" in app else "download"]
        buttons.append(f'<a class="button" href="{escape(app["download"])}" rel="noopener" aria-label="{label}: {name}">{label}</a>')
    if buttons:
        parts.append(f'<div class="get">{"".join(buttons)}</div>')
    if "folder" in app:
        parts.append(f'<p class="folder">{words["folder"].format(folder=escape(app["folder"]))}</p>')
    links = " ".join(
        f'<a href="{escape(link["url"])}" rel="noopener">{escape(translate_source(link["source"], words))}</a>' for link in app["links"]
    )
    parts.append(f'<div class="links" role="group" aria-label="{escape(words["links_of"].format(name=app["name"]))}">{links}</div></li>')
    return "".join(parts)


def options(first, values):
    rest = "".join(f'<option value="{escape(value)}">{escape(label)}</option>' for value, label in values)
    return f'<option value="">{first}</option>{rest}'


def page(data, words):
    order = ["installable", "manual", "obsolete", "library", "lost", "archive"]
    apps = sorted(
        data["dockapps"],
        key=lambda app: (order.index("installable" if app["state"] in INSTALLABLE else app["state"]), app["name"].casefold()),
    )
    states = Counter(app["state"] for app in apps)
    language = "pt" if words is PT else "en"
    numbers = {
        "total": len(apps),
        "installable": states["package"] + states["source"],
        "gone": states["lost"] + states["archive"],
        "center": CENTER,
        "root": words["root"],
        **{state: states[state] for state in words["states"]},
    }

    def say(key):
        return words[key].format(**numbers)

    address = f"https://big-windowmaker.github.io/{words['path']}"
    dock = "\n".join(
        f'  <a href="../{"" if anchor == "inicio" else "#" + anchor}" title="{label}" aria-label="{label}"><img src="{icon if icon.startswith("https:") else words["root"] + icon}" alt=""></a>'
        for anchor, label, icon in words["dock"]
    )
    categories = sorted(translate_category(name, words) for name in {app["category"] for app in apps})
    sources = Counter(source for app in apps for source in families_of(app, words))
    collections = "".join(f'<li><a href="{escape(item["url"])}" rel="noopener">{escape(item["name"][language])}</a></li>' for item in data["collections"])
    script_words = {key: words[key] for key in ("count", "count_one", "states", "csv")}
    return f"""<!DOCTYPE html>
<!-- Written by dockapps/generate.py from dockapps/dockapps.json: change those, not this file. -->
<html lang="{words["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{say("title")}</title>
<meta name="description" content="{say("description")}">
<link rel="canonical" href="{address}">
<link rel="alternate" hreflang="pt-BR" href="https://big-windowmaker.github.io/dockapps/">
<link rel="alternate" hreflang="en" href="https://big-windowmaker.github.io/en/dockapps/">
<link rel="alternate" hreflang="x-default" href="https://big-windowmaker.github.io/dockapps/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Big WindowMaker">
<meta property="og:locale" content="{words["locale"]}">
<meta property="og:url" content="{address}">
<meta property="og:title" content="{say("title")}">
<meta property="og:description" content="{say("description")}">
<meta name="theme-color" content="#52566f" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#2a2c3a" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{RAW}/logo/big-wm.svg">
<link rel="preconnect" href="https://raw.githubusercontent.com">
<style>
{home_style()}{STYLE}</style>
</head>
<body>
<svg class="drawings" aria-hidden="true">
  {between((SITE / "index.html").read_text(encoding="utf-8"), '<symbol id="icon-miniaturize"', "</svg>").strip()}
</svg>
<a class="skip" href="#conteudo">{words["skip"]}</a>

<nav class="dock" aria-label="Dock">
{dock}
  {words["other"]}
</nav>

<div class="window" id="inicio">
<div class="titlebar" aria-hidden="true"><span><svg><use href="#icon-miniaturize"/></svg></span><span class="name">{words["window"]}</span><span><svg><use href="#icon-close"/></svg></span></div>

<header>
  <h1><a href="../"><img src="{RAW}/logo/big-wm.svg" width="62" height="62" alt=""><span><b>Big</b> WindowMaker</span></a></h1>
</header>

<main id="conteudo">
<section aria-labelledby="dockapps">
  {say("intro")}
</section>

<section aria-labelledby="catalogo">
  <h2 id="catalogo">{words["catalog"]}</h2>
  <form class="filters" role="search" autocomplete="off" hidden onsubmit="return false">
    <div class="modes" role="group" aria-label="{words["selection"]}">{"".join(f'<button type="button" value="{value}" aria-pressed="{str(not value).lower()}">{label}</button>' for value, label in words["modes"])}</div>
    <p>{words["explore_note"]}</p>
    <div class="fields">
      <label>{words["search"]}<input id="q" type="search" placeholder="{words["placeholder"]}"></label>
      <label>{words["category"]}<select id="category">{options(words["all_categories"], ((name, name) for name in categories))}</select></label>
      <label>{words["state"]}<select id="state">{options(words["all_states"], words["states"].items())}</select></label>
      <label>{words["source_label"]}<select id="source">{options(words["all_sources"], ((name, name) for name, _ in sources.most_common()))}</select></label>
    </div>
    <div class="export"><span><output id="count" aria-live="polite"></output><button type="button" id="clear">{words["clear"]}</button></span><span>{words["export"]}: <button type="button" id="csv">CSV</button><button type="button" id="json">JSON</button></span></div>
  </form>
  <p id="none" class="note" hidden>{words["none"]}</p>
  <ul class="apps">
{chr(10).join(card(app, words) for app in apps)}
  </ul>
</section>

<section aria-labelledby="sobre">
  {say("outro")}
  <details><summary>{words["collections"].format(count=len(data["collections"]))}</summary><ul>{collections}</ul></details>
</section>
</main>

<footer><p>{words["footer"]}</p></footer>
<div class="resizebar" aria-hidden="true"><i></i><i></i><i></i></div>
</div>
<script id="text" type="application/json">{json.dumps(script_words, ensure_ascii=False)}</script>
<script>{SCRIPT}</script>
</body>
</html>
"""


def main():
    data = json.loads((HERE / "dockapps.json").read_text(encoding="utf-8"))
    for words in (PT, EN):
        target = SITE / words["path"] / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(data, words), encoding="utf-8")


if __name__ == "__main__":
    main()
