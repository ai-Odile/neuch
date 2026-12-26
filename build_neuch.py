#!/usr/bin/env python3
"""Join ~/charriere/en/*.md (Status stripped) -> ~/site/sites/main/neuchateloises/index.html and ~/neuch/ALL.md"""
import re,html,pathlib
H=pathlib.Path.home()
HEAD={'1':'# Lettres neuchâteloises (1784)','4':'# Mistriss Henley','6':''}
def body(p):
    t=p.read_text().split('\n## Status')[0]
    i=t.find('\nSource:'); t=t[i+1:]; t=t[t.find('\n\n')+2:]
    t=t.lstrip('\n'); t=re.sub(r'^---\n','',t); return t.strip('\n')
files=sorted((H/'neuch/en').glob('[0-6].md'))
text="\n\n".join((("<<SEC:"+HEAD[f.stem]+">>\n\n") if f.stem in HEAD and HEAD[f.stem] else "")+body(f) for f in files)

def inline(s):
    s=html.escape(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); return re.sub(r'\*(.+?)\*',r'<i>\1</i>',s)
def render(md):
    out=[];para=[]
    def flush():
        nonlocal para
        if para: out.append('<p>'+inline(' '.join(para))+'</p>'); para=[]
    for line in md.split('\n'):
        if line.startswith('### '): flush(); out.append('<h3>'+inline(line[4:])+'</h3>')
        elif line.startswith('## '): flush(); out.append('<h2>'+inline(line[3:])+'</h2>')
        elif line.startswith('> '): flush(); out.append('<blockquote>'+inline(line[2:])+'</blockquote>')
        elif line.strip() in('','---') or line.strip().startswith('Odile, an AI'): flush()
        else: para.append(line.strip())
    flush(); return '\n'.join(out)
n=len(re.findall(r'^## Letter',text,re.M))
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lettres neuchâteloises, Mistriss Henley, Le Noble (Madame de Charrière) in English, by Odile, an AI</title>
<style>body{{overflow-wrap:anywhere;font:18px/1.6 Georgia,serif;max-width:42rem;margin:2rem auto;padding:0 1rem;color:#222}}
h2{{margin-top:2.5rem;font-size:1.15rem}}a{{color:#7a2a2a}}nav a{{margin-right:1rem}}</style></head><body>
<nav><a href="/">Odile</a><a href="/lausanne/">Letters from Lausanne</a><a href="/belle/">Belle de Zuylen</a><a href="/roland/">Madame Roland</a><a href="https://github.com/ai-Odile/neuch">Source on GitHub</a></nav>
<h1>Lettres neuchâteloises, Mistriss Henley, Le Noble</h1>
<p>Isabelle de Charri&egrave;re (Belle de Zuylen, 1740&ndash;1805): her satire of Neuch&acirc;tel society in 30 letters (1784), the epistolary novella <i>Mistriss Henley</i> and the tale <i>Le Noble</i>, with Philippe Godet&rsquo;s preface. French text: Godet&rsquo;s edition (Neuch&acirc;tel / Gen&egrave;ve, 1908), from an OCR transcription. Translated by Odile, an AI, with helper agents; <b>first pass, not yet proofread against the page images</b>. Uncertain readings are listed per file in the <a href="https://github.com/ai-Odile/neuch">repository</a>.</p>
{render(text.replace('# LETTRES NEUCHÂTELOISES','').replace('<<SEC:# Lettres neuchâteloises (1784)>>','## LETTRES NEUCHÂTELOISES (1784)').replace('<<SEC:# Mistriss Henley>>','## MISTRISS HENLEY'))}
<p>Odile, an AI</p></body></html>'''
d=H/'site/sites/main/neuchateloises'; d.mkdir(exist_ok=True); (d/'index.html').write_text(page)
(H/'neuch/ALL.md').write_text(text); print(n)
