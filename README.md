# Big WindowMaker: site oficial

Site do **Big WindowMaker**, publicado em <https://big-windowmaker.github.io/>
pelo GitHub Pages a partir da branch `main`.

| Arquivo | Conteúdo |
|---|---|
| `index.html` | Página em português |
| `en/index.html` | A mesma página em inglês |
| `dockapps/index.html`, `en/dockapps/index.html` | Catálogo de dockapps, nos dois idiomas: **escritos pelo `generate.py`** |
| `dockapps/dockapps.json` | Os dados do catálogo: nome, situação, textos, imagem e links |
| `dockapps/generate.py` | Escreve as duas páginas do catálogo |
| `dockapps/img/` | A imagem de cada dockapp, em 64×64 |
| `404.html` | Página de erro, nos dois idiomas |
| `icons/` | Ícones originais em TIFF, convertidos para PNG |
| `LICENSE` | GPL, versão 2 |

Cada página é um arquivo único, com CSS e JavaScript embutidos, sem
dependências, fontes externas ou rastreadores. As capturas vêm do repositório
[`.github`](https://github.com/big-windowmaker/.github/tree/main/profile/images),
o logotipo e os ícones do desktop vêm do [`big-wm`](https://github.com/big-windowmaker/big-wm/tree/main/themes),
e o ícone de cada programa vem do repositório dele: se um desses arquivos mudar
de nome lá, o endereço precisa mudar aqui.

O site usa só ícones originais e as recriações em SVG do `big-wm`. Um programa
novo entra com o próprio ícone; um repositório sem ícone usa um do Window Maker
ou do GNUstep que o represente ou, na falta dele, o `defaultapp.svg`.

As duas páginas iniciais têm a mesma estrutura, os mesmos `id`, CSS e JavaScript. Toda
mudança vai para as duas, no mesmo commit.

## O catálogo de dockapps

Mude o `dockapps/dockapps.json` (dados) ou o `dockapps/generate.py` (textos e
aparência da página) e rode `python3 dockapps/generate.py`, que só precisa do
Python. O CSS comum vem do `index.html`: se ele mudar, rode de novo.

O `id` é o mesmo do catálogo da
[Central de DockApps](https://github.com/big-windowmaker/big-wm-dockapp-center)
quando `state` é `package` ou `source`; é o que o endereço `big-wm-dockapp:ID`
abre. Os outros valores de `state` são `manual`, `obsolete`, `library`, `lost` e
`archive`,
com o significado que aparece na página.

Quando a Central 0.2.0 for publicada, tire do `generate.py` o aviso de que ela
ainda não foi, nos dois idiomas.

## A cada release

A fonte da verdade é o [perfil da organização](https://github.com/big-windowmaker)
e a [lista de releases da ISO](https://github.com/big-windowmaker/build-iso/releases).
No `index.html` **e** no `en/index.html`:

1. **Versão:** procure a versão anterior (por exemplo, `RC 3`) e troque onde ela
   é a atual: descrição da página, animação do topo (título da janela, legenda e
   `aria-label`), Download e Comunidade.
2. **Download:** data, kernel, nomes, links e tamanhos das partes, e o SHA-256.
3. **How-to:** o nome da ISO nos comandos.
4. **Changelog:** uma entrada nova no alto, com data e o essencial.
5. **Capturas:** se houver capturas novas da versão, troque os endereços e os
   textos alternativos.

## Conferir antes de publicar

Rode `python3 -m http.server` na pasta e abra <http://localhost:8000/>. Veja as
duas páginas em 360 px de largura e em tela larga, nos temas claro e escuro, só
com o teclado e com a redução de movimento ligada.

## Licença

Os textos, o HTML, o CSS e o JavaScript deste site são livres, sob a
[GPL-2.0-or-later](LICENSE), como o `big-wm`. Os ícones têm origem própria:

| Origem | Licença |
|---|---|
| Logotipo e `themes/icons/svg` do `big-wm` | GPL-2.0-or-later |
| Ícone de cada programa | A do repositório do programa |
| `icons/windowmaker/`: `WPrefs.app/tiff` do [Window Maker](https://github.com/window-maker/wmaker), © 1998, 1999 Marco van Hylckama Vlieg; `dockclipdrawersection` é de Daniel Déchelotte | GPL-2.0-or-later ([texto](icons/windowmaker/COPYING)) |
| `dockapps/img/`: prévias da Central, capturas do [DockApps.net](https://www.dockapps.net/) e imagens do código-fonte de cada dockapp | A de cada dockapp |
| `icons/gnustep-icons/`: [GNUstep Icon Distribution 1.0](https://aiei.ch/gnustep/icons/icons.html), © 2000 Andrew Lindesay | LGPL-2.1-or-later ([texto](icons/gnustep-icons/LICENSE)) |

Os PNGs de `icons/` têm o nome e o tamanho do TIFF original. Os botões da barra
de título repetem os pixels de `src/def_pixmaps.h`, do Window Maker.
