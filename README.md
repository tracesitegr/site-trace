# Site do TrAce

Site do grupo de pesquisa **TrAce (Tradução e Acessibilidade)**, do Instituto de Letras da UFBA. Reúne projetos, produções, notícias e membros do grupo, em português e em inglês.

Ele é feito com [Jekyll](https://jekyllrb.com), um gerador de sites que o próprio GitHub sabe publicar. Cada projeto, produção, notícia e membro é um arquivo de texto simples, e o Jekyll monta as páginas sozinho. Você não precisa saber programar para alimentar o site: dá para editar tudo por um painel com formulários.

## Índice

1. [Editar pelo painel (o jeito mais fácil)](#1-editar-pelo-painel-o-jeito-mais-fácil)
2. [Como o conteúdo funciona](#2-como-o-conteúdo-funciona)
3. [Imagens, PDFs e vídeos](#3-imagens-pdfs-e-vídeos)
4. [Versão em inglês](#4-versão-em-inglês)
5. [Contato e formulário](#5-contato-e-formulário)
6. [Cores e aparência](#6-cores-e-aparência)
7. [Acessibilidade](#7-acessibilidade)
8. [Testar no seu computador](#8-testar-no-seu-computador)
9. [Quando algo dá errado](#9-quando-algo-dá-errado)
10. [Mapa das pastas](#10-mapa-das-pastas)

---

## 1. Editar pelo painel (o jeito mais fácil)

O arquivo `.pages.yml` já deixa tudo pronto para o **Pages CMS**, um painel gratuito em que você edita preenchendo formulários, sem abrir código.

### Entrar

1. Abra https://app.pagescms.org e clique em **Sign in with GitHub**.
2. Autorize o acesso e escolha o repositório e a branch **main**.
3. Para dar acesso a outras pessoas, use **Collaborators** no painel (e elas também precisam de escrita no GitHub).

### Usar no dia a dia

- Clique no item do menu lateral, escolha o que quer mudar (ou **Add** para criar um novo), preencha e clique em **Save**.
- Cada salvamento vira um commit no GitHub. Em 1 ou 2 minutos o site se atualiza. Acompanhe na aba **Actions**.
- Quase todo campo tem, embaixo do nome, uma frase dizendo **onde aquele texto ou imagem aparece no site**.

### O que tem em cada grupo do menu

| Grupo | O que edita |
|---|---|
| **1. Página inicial** | Textos do topo e das seções, **projetos fixos** e produções em destaque, carrossel, faixa "Quem faz o TrAce" |
| **2. Sobre o grupo** | Quem somos (foto, texto, galeria), Membros (textos, pessoas, egressos) |
| **3. Projetos** | Textos da página de lista e os projetos (criar, editar, apagar) |
| **4. Produções** | Textos da página de lista e as produções |
| **5. Notícias** | Textos da página de lista e as notícias |
| **6. Contato** | Textos da página |
| **7. Declaração de acessibilidade** | Texto da página |
| **8. Em todas as páginas** | Textos fixos (botões, filtros, avisos), rodapé, contatos, apoio, menu e página de erro |
| **9. English** | Traduções (ver [seção 4](#4-versão-em-inglês)) |

Temas, situação, categoria e função são **listas de escolha**: é só marcar. Se faltar uma opção, ela se acrescenta à lista no `.pages.yml`.

### O que o painel não faz

- **Não mostra prévia.** Para ver o resultado, espere a publicação e recarregue a página (Ctrl+Shift+R).
- **Pode apagar os comentários** (linhas com `#`) dos arquivos de `_data/` quando você salva por ali. Os textos e as imagens ficam; só os lembretes somem.
- **Não edita** o logo, o símbolo do TrAce, as cores e o desenho das páginas.

---

## 2. Como o conteúdo funciona

Dá para criar e editar tudo pelo painel. Se preferir o GitHub direto, a pasta `_modelos/` tem modelos prontos com cada campo explicado: copie o texto, crie um arquivo novo na pasta certa (**Add file > Create new file**) e troque as informações. A pasta `_modelos/` não vai para o site.

### Projetos (`_projetos/`)

Um arquivo por projeto. Nome do arquivo em letras minúsculas e hifens (`meu-projeto.md`). Os campos ficam entre os dois `---` do começo; o texto de "Sobre o projeto" fica abaixo do segundo `---`.

- **Blocos:** o formulário agrupa os campos em Cartão (resumo e imagem), Topo (subtítulo e capa), Ficha, Galeria, Vídeo e arquivo para baixar, e Equipe. Campo vazio some da página.
- **Ordem:** a lista e o menu seguem a ordem alfabética pelo título.
- **Inicial:** os projetos escolhidos em "Projetos fixos" (grupo 1 do painel) ficam nos primeiros lugares. Os lugares que sobram, até 3, são **sorteados a cada visita**.
- **Vídeo:** só o código do YouTube (o que vem depois de `v=`). Vazio esconde a seção.
- **PDF:** o botão "Baixar PDF" só aparece se o campo `pdf` estiver preenchido.
- **Equipe:** o campo `nome` precisa ser **igual** ao nome da pessoa em `_data/membros.yml` para o projeto aparecer no perfil dela.
- **Projeto guarda-chuva:** para ligar um projeto a outro maior, preencha `guarda_chuva` com o título exato do projeto-mãe. A página da mãe lista os filhos.

> **Atenção, o título é uma "chave".** O campo `projeto` das produções, o `par` da versão LLA e o `guarda_chuva` precisam ser **exatamente iguais** ao título do projeto. Se mudar um título, mude esses campos também. Se uma produção ou uma versão sumir da página do projeto, quase sempre é isso.

**Versão "Linguagem literária acessível" (LLA):** para um projeto ter duas versões, copie o arquivo dele com outro nome (ex.: `meu-projeto-lla.md`) e, no começo do arquivo novo, troque o `title` (ex.: "Meu projeto (versão LLA)"), acrescente `par:` com o título exato da versão em português padrão e `permalink: /projetos/meu-projeto/lla/`. Na lista aparecem dois cartões, com um selinho PP ou LLA, e o seletor entre as versões surge nas duas páginas.

### Produções (`_producoes/`)

Um arquivo por artigo, capítulo, TCC, dissertação ou videolivro. O campo `projeto` deve ser o título exato de um projeto para a produção aparecer na página dele e ganhar link. A autoria com vários nomes se separa com ponto e vírgula. Em `pdf`, coloque o caminho do arquivo para o botão "Baixar PDF" aparecer. A ficha ainda oferece a citação para copiar e os formatos BibTeX e RIS, para Zotero, Mendeley e EndNote.

### Notícias (`_noticias/`)

Um arquivo por notícia, com data, categoria e resumo. A lista tem filtros por categoria, ano e mês. As 3 mais recentes aparecem na página inicial.

### Membros (`_data/membros.yml`)

Cada pessoa é um bloco com nome, categoria (`orientacao`, `membros` ou `consultoria`), função, áreas, foto e contatos. Campos vazios não aparecem. Os ícones de e-mail, Lattes e LinkedIn só surgem quando o campo está preenchido, e o "+" do cartão abre o perfil com os projetos e produções da pessoa. **Peça autorização de cada pessoa antes de publicar e-mail e Lattes.**

Os egressos ficam em `_data/egressos.yml`, um nome por linha.

### Outras listas

- **Carrossel da inicial:** `_data/carrossel.yml`. Use imagens com a **mesma proporção** e um `alt` de verdade em cada uma. Ele não troca sozinho, de propósito.
- **Galeria de Quem somos:** `_data/galeria_grupo.yml`.
- **Apoio no rodapé:** `_data/apoio.yml` (nome, imagem, endereço). Enquanto a lista estiver vazia, a faixa não aparece.
- **Menu:** `_data/navegacao.yml`. O submenu "Projetos" lista os projetos sozinho.

### Onde ficam os textos

Os textos de cada página estão em `_data/textos/` (um arquivo por página). Rótulos de botões, filtros e avisos estão em `_data/textos/interface.yml`. Descrição do site, redes, contato e rodapé estão em `_data/geral.yml`. Tudo isso aparece no painel.

---

## 3. Imagens, PDFs e vídeos

### Pelo painel

1. No painel, abra a aba **Imagens** (menu à esquerda) e envie a foto original (JPG ou PNG) para a pasta certa:
   - `membros`: fotos de membros, consultores e orientação;
   - `projetos`: uma pasta para cada projeto (ex.: `projetos/o-principe-lindworm`), com `capa`, `galeria` e `equipe` dentro (equipe: quem contribuiu com o projeto, mesmo sem ser do TrAce);
   - `noticias`: carrossel da inicial e páginas de notícias;
   - `grupo`: Quem somos, galeria do grupo e logos de apoio.
   Dá para criar subpastas (ícone de pasta com "+"): elas entram no nome da imagem.
2. Espere de 1 a 2 minutos: um processo automático (aba **Actions**, "Preparar imagens novas") gera os tamanhos para o site.
3. Volte ao formulário, clique no campo da imagem e **escolha a foto na lista** (o seletor mostra as imagens das pastas acima; também dá para enviar uma foto nova direto por ali). Clique em **Save**.
4. Recarregue o site. Se a imagem não apareceu, veja se a aba Actions está com ✓ verde.

O campo guarda o caminho do original (por exemplo `/imagens/membros/maria.jpg`) e o site faz a ligação com a imagem pronta sozinho (tabela `_data/origem_imagens.yml`, gerada automaticamente: não edite).

Dicas: fotos de pessoas funcionam melhor na vertical (4 por 5). Use nomes simples; acentos e espaços se ajustam sozinhos. Escreva sempre o texto alternativo (`alt`) descrevendo a imagem para quem não enxerga; deixe vazio só se for enfeite.

### Pelo computador

Para preparar uma imagem à mão (precisa de Python e `pip install pillow pyyaml`):

```
python3 ferramentas/otimizar-imagens.py foto.jpg membros/nome-da-pessoa 240,400
```

Depois escreva `membros/nome-da-pessoa` no campo da foto (sem tamanho e sem `.webp`).

### PDFs e vídeos

- **PDF:** coloque o arquivo em `assets/docs/` e escreva `/assets/docs/nome-do-arquivo.pdf` no campo `pdf`.
- **Vídeo:** só o código do YouTube. O player só carrega depois do clique, para o site continuar leve.

---

## 4. Versão em inglês

O site em português é a fonte. Uma ferramenta (`ferramentas/gerar-ingles.py`) cria sozinha as páginas em inglês, em `/en/`, sempre que algo muda. Ela roda na aba Actions.

**Regras:**

- **Projeto e produção só aparecem em inglês se tiverem título em inglês.** Preencher "Nome do projeto (em inglês)" (ou o título da produção) liga a página; vazio, ela não existe em inglês. No português, o botão EN dessas páginas leva para a lista em inglês.
- **Textos de páginas e notícias:** campo em inglês vazio faz aparecer o português. Dá para ir traduzindo aos poucos.
- **Imagens em inglês** são opcionais: vazio usa a mesma do português.

**Onde traduzir:** no painel, grupo **9. English**, e dentro de cada projeto, produção, notícia, membro, slide do carrossel e foto da galeria, no bloco "English".

**Etiquetas** (temas, situação, tipo de produção, categoria, função, menu): item "English 13" do painel. Palavras novas entram sozinhas, com a tradução em branco para você preencher.

**Nunca edite** estes arquivos, que são gerados: `_projetos_en/`, `_producoes_en/`, `_noticias_en/`, `_data/en/` e a pasta `en/`. A próxima geração apagaria a mudança.

O seletor **PT | EN** do cabeçalho se desliga com `seletor_idioma: false` em `_data/geral.yml`.

---

## 5. Contato e formulário

O formulário só envia mensagens depois de configurado:

1. Crie uma conta gratuita em https://formspree.io e um formulário. **Confira no Formspree qual e-mail recebe as mensagens.**
2. Copie o endereço que ele dá (algo como `https://formspree.io/f/xxxxxxxx`).
3. Cole em `formulario_url`, em `_data/geral.yml` (ou no painel, grupo 8).

Enquanto estiver vazio, o formulário é só uma demonstração e não envia nada. As opções da lista "Assunto" ficam em `contato.assuntos`, no mesmo arquivo.

Na página de Contato, o **Instagram** e o **endereço** só aparecem se estiverem preenchidos em `_data/geral.yml` (`redes.instagram` e `contato.endereco`).

---

## 6. Cores e aparência

Cada página tem a sua cor, que aparece na faixa do topo, nos títulos, nos links e na barrinha do menu:

| Página | Cor |
|---|---|
| Início e Busca | verde-azulado |
| Quem somos e Membros | verde |
| Projetos | azul-índigo |
| Produções | roxo |
| Notícias | vinho |
| Contato | laranja queimado |

As cores, as fontes e as medidas ficam no começo do `assets/css/main.css`. Ao trocar uma cor, mantenha o contraste: texto sobre fundo precisa de pelo menos **4,5 para 1** (use um verificador como o contrastchecker.com). Para dar cor a uma página nova, coloque `tema: projetos` (ou outro nome da tabela) no começo do arquivo dela.

> **Botão "Cores: moderno | clássico":** é um teste provisório que aparece no canto inferior esquerdo. Depois de escolher a paleta, ele deve ser removido; peça a quem mantém o site.

---

## 7. Acessibilidade

O site foi feito para ser acessível desde o começo (nível **WCAG AA**):

- Navegação completa pelo teclado, foco sempre visível e link "pular para o conteúdo".
- Texto com bom contraste. A cor nunca é a única pista.
- Textos alternativos nas imagens, rótulos em todos os campos e um só título principal por página.
- Painel **Acessibilidade** no cabeçalho: tamanho do texto, tema escuro, fonte de leitura, mais contraste, espaçamento e menos movimento. As escolhas ficam salvas no navegador.
- O site é claro por padrão e respeita as preferências do aparelho (menos movimento, cores forçadas).
- Funciona sem JavaScript: listas, links e menus continuam usáveis (filtros e galeria ampliada são extras).
- Sem animação quando a página abre.
- Leve: sem bibliotecas de terceiros, fontes e imagens hospedadas no próprio site, vídeo só depois do clique.

**O que falta:** o site foi conferido com ferramentas automáticas (axe), mas **ainda não foi testado com leitor de tela de verdade** (NVDA no Windows, VoiceOver no Mac e iPhone, TalkBack no Android). Vale convidar alguém que use leitor de tela no dia a dia. A página **Declaração de acessibilidade** foi escrita a partir do que o site faz e **precisa ser revisada pelo grupo**; atualize a data de revisão quando mexer.

---

## 8. Testar no seu computador

Não é necessário para editar. Serve para ver mudanças antes de publicar.

1. Instale o Ruby (https://www.ruby-lang.org) e depois o Bundler: `gem install bundler`.
2. Na pasta do site: `bundle install` (só na primeira vez).
3. Gere o inglês: `python3 ferramentas/gerar-ingles.py` (precisa de `pip install pyyaml`).
4. Rode `bundle exec jekyll serve` e abra http://localhost:4000. Com `baseurl` preenchido, o endereço inclui o nome do repositório.

Se aparecer erro, copie a mensagem inteira e envie para quem está ajudando.

---

## 9. Quando algo dá errado

| Sintoma | O que fazer |
|---|---|
| **✗ vermelho na aba Actions** | Clique na execução, depois em "build", copie a mensagem de erro inteira e envie para quem mantém o site. |
| **Site sem cores, só texto** (ou depois de mudar o endereço do site) | Quase sempre é o `baseurl` do `_config.yml`. Se o endereço for `https://usuario.github.io/nome-do-repositorio`, ele precisa ser `"/nome-do-repositorio"`, com a barra no começo. Se for `https://usuario.github.io` ou um domínio próprio, deixe vazio (`""`). Ao ganhar domínio próprio, peça também o mapa do site (sitemap) e as etiquetas de compartilhamento (título e imagem no WhatsApp e no Instagram). |
| **Erro 404** | Em Settings > Pages, confira a branch `main` e a pasta `/ (root)`, e se o `index.html` está na raiz do repositório. |
| **Mudei e não apareceu** | Espere 1 a 2 minutos e recarregue com Ctrl+Shift+R. |
| **Uma produção ou versão LLA sumiu da página do projeto** | O título do projeto foi mudado; acerte `projeto`, `par` e `guarda_chuva` (ver seção 2). |
| **Mudei o inglês e não atualizou** | Confira na aba Actions se "Preparar imagens novas" terminou com ✓ e espere a publicação. |
| **Imagem enviada pelo painel não apareceu** | Mesma conferência: Actions com ✓, depois recarregar. |

---

## 10. Mapa das pastas

| Onde | O que tem |
|---|---|
| `_projetos/`, `_producoes/`, `_noticias/` | Um arquivo por item |
| `_data/` | Membros, egressos, carrossel, galeria, apoio, menu, `geral.yml` e os textos (`textos/`) |
| `_data/ingles/` | Traduções escritas por você |
| `_modelos/` | Modelos para copiar (não vão para o site) |
| `assets/img/` | Imagens já preparadas (WebP), com as mesmas pastas de `imagens/`, mais `site/` (logo, símbolo e ícone do site: não são enviadas pelo painel) |
| `assets/docs/` | PDFs |
| `assets/css/main.css` | Aparência |
| `assets/js/main.js` | Painel de acessibilidade, filtros, galeria, busca |
| `imagens/` | Originais enviadas pelo painel: `membros/`, `projetos/` (uma pasta por projeto: capa, galeria, equipe), `noticias/` e `grupo/` (não vão para o site) |
| `ferramentas/` | Scripts do processo automático |
| `.github/` | O processo automático (imagens e inglês) |
| `.pages.yml` | Configuração do painel |
| `_projetos_en/`, `_producoes_en/`, `_noticias_en/`, `_data/en/`, `en/` | **Gerados automaticamente. Não edite.** |

## Licenças

A fonte **Poppins** (e a **Atkinson Hyperlegible**, usada na opção "Fonte de leitura") têm licença livre SIL OFL 1.1. Veja `LICENSE-fontes.txt` e a pasta `assets/fonts/`.
