#!/usr/bin/env python3
"""
Processa tudo o que está em imagens/ (usado pelo GitHub Actions, mas também roda no computador):

1. Para cada foto em imagens/<pasta>/<arquivo>, gera os tamanhos WebP e cadastra em _data/imagens.yml
   (o nome da imagem no site vira <pasta>/<nome-do-arquivo-sem-acentos>).
2. Registra em _data/origem_imagens.yml de qual original veio cada imagem pronta. O formulário do painel
   continua guardando o caminho do original (ex.: /imagens/membros/maria.jpg) e o site faz a ligação sozinho.

Pode rodar várias vezes: o que já foi preparado é pulado.
Uso (na raiz do site):  python3 ferramentas/processar-imagens-novas.py
"""
import os, re, subprocess, sys, unicodedata
import yaml

PASTA = "imagens"
EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
LARGURAS = {"membros": "240,400"}   # as demais categorias usam 480,960,1600
ONDE_TROCAR = ["_projetos", "_producoes", "_noticias", "_data"]

def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") or "imagem"

def cadastradas():
    c = os.path.join("_data", "imagens.yml")
    return yaml.safe_load(open(c, encoding="utf-8")) or {} if os.path.exists(c) else {}

def main():
    trocas, feitas = {}, []
    for raiz, _, arquivos in os.walk(PASTA):
        for f in sorted(arquivos):
            base, ext = os.path.splitext(f)
            if ext.lower() not in EXTS:
                continue
            caminho = os.path.join(raiz, f).replace(os.sep, "/")
            partes = caminho.split("/")[1:-1]   # pastas dentro de imagens/ (ex.: projetos/capas)
            grupo = partes[0] if partes else "outras"
            nome = "/".join([slug(x) for x in partes] + [slug(base)]) if partes else f"outras/{slug(base)}"
            if nome not in cadastradas():
                r = subprocess.run([sys.executable, "ferramentas/otimizar-imagens.py", caminho, nome,
                                    LARGURAS.get(grupo, "480,960,1600")], capture_output=True, text=True)
                if r.returncode != 0:
                    print(f"ERRO em {caminho}: {r.stderr.strip()}"); continue
                feitas.append(nome)
            trocas[caminho] = nome
    # Guarda de qual original veio cada imagem pronta (o formulário continua com o caminho do original).
    c = os.path.join("_data", "origem_imagens.yml")
    antigo = yaml.safe_load(open(c, encoding="utf-8")) or {} if os.path.exists(c) else {}
    novo = dict(antigo); novo.update(trocas)
    total = 0
    if novo != antigo:
        yaml.safe_dump(dict(sorted(novo.items())), open(c, "w", encoding="utf-8"), allow_unicode=True, sort_keys=False)
        total = 1
    print(f"Imagens preparadas: {', '.join(feitas) if feitas else 'nenhuma nova'}. Tabela de origens {'atualizada' if total else 'sem mudanças'}.")

if __name__ == "__main__":
    main()
