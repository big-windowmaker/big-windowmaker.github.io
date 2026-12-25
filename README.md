# Big WindowMaker: site oficial

Site do **Big WindowMaker**, publicado em <https://big-windowmaker.github.io/>
pelo GitHub Pages a partir da branch `main`.

| Arquivo | Conteúdo |
|---|---|
| `index.html` | Página em português |
| `en/index.html` | A mesma página em inglês |
| `404.html` | Página de erro, nos dois idiomas |

Cada página é um arquivo único, com CSS e JavaScript embutidos, sem build,
dependências, fontes externas ou rastreadores. As capturas, o logotipo e os
ícones vêm dos repositórios [`.github`](https://github.com/big-windowmaker/.github/tree/main/profile/images)
e [`big-wm`](https://github.com/big-windowmaker/big-wm/tree/main/themes): se um
desses arquivos mudar de nome lá, o endereço precisa mudar aqui.

As duas páginas têm a mesma estrutura, os mesmos `id`, CSS e JavaScript. Toda
mudança vai para as duas, no mesmo commit.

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

## Licença das imagens

Os ícones e o logotipo são do `big-wm`, em GPL-2.0-or-later.
