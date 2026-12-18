#!/usr/bin/env python3
"""Build Reunião Extraordinária do GAOPS — Paraíba do Sul (18/12/2026) web NT.
Mesmo pipeline do padrão atual (regiao-sul/11a-2026-12-15), que reutiliza o CSS/JS da 13ª Pantanal.
Conteúdo em conteudo.py.
Usage: python3 build.py [VERSION] [andamento|final]
"""
import re, html, json, hashlib, csv, sys
from pathlib import Path
from datetime import datetime, timezone
import pymupdf as fitz

REPO = Path(__file__).resolve().parents[2]
W = Path(__file__).resolve().parent
REF = (REPO / 'pantanal/13a-2026-10-21/index.html').read_text(encoding='utf-8')
STYLES = ''.join(re.findall(r'<style[^>]*>.*?</style>', REF, re.S))
SCRIPT = re.findall(r'<script>(.*?)</script>', REF, re.S)[0]
VERSION = sys.argv[1] if len(sys.argv) > 1 else '0.1'
STATUS = sys.argv[2] if len(sys.argv) > 2 else 'andamento'
BASEURL = 'https://7it0.github.io/soe-salas-3R471L/gaops/extraordinaria-2026-12-18/'
DATE_BR = '18/12/2026'
e = html.escape

# Conteúdo editorial da reunião (verticais, cruzamentos, indicadores, anexo).
sys.path.insert(0, str(W))
from conteudo import *  # noqa
H1_HTML = e(H1).replace('Extraordinária', '<strong class="destaque-extra" style="text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:6px">Extraordinária</strong>')


def render():
    (W/'assets').mkdir(exist_ok=True)
    for key, _, _, figs in SECTIONS:
        if not figs: continue
        pdf = fitz.open(W/'fontes'/f'{key}.pdf')
        for p, _, _ in figs:
            page = pdf[p-1]; z = 1800/page.rect.width
            page.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False).save(W/'assets'/f'{key}_{p:02d}.png')

SALA_SLUG = BASEURL.rstrip('/').split('/')[-2]
_m = re.search(r'(\d+)ª', H1)
REUNIAO_NUM = _m.group(1) if _m else None   # extraordinária sem número
REUNIAO_ID = f'{REUNIAO_NUM}a' if REUNIAO_NUM else 'extraordinaria'
REUNIAO_VAL = int(REUNIAO_NUM) if REUNIAO_NUM else 'extraordinaria'

def _num(txt):
    t = str(txt).strip().replace('≈', '').replace('~', '').replace('\u2212', '-').replace('+', '').replace('%', '').strip()
    lim = t[:1] if t[:1] in '<>' else ''
    t = re.sub(r'^[<>]=?\s*', '', t)
    def conv(x):
        x = x.strip().replace('.', '').replace(',', '.')
        return float(x) if re.fullmatch(r'-?\d+(\.\d+)?', x) else None
    m = re.fullmatch(r'(-?[\d.,]+)\s*(?:a|–|-|até)\s*(-?[\d.,]+)', t)
    if m:
        a, b = conv(m.group(1)), conv(m.group(2))
        return (None, a, b) if a is not None and b is not None else (None, None, None)
    v = conv(t)
    if v is None: return (None, None, None)
    if lim == '>': return (None, v, None)
    if lim == '<': return (None, None, v)
    return (v, v, v)

def machine_rows():
    out = []
    for i, r in enumerate(IND, 1):
        v, vmin, vmax = _num(r[3])
        aprox = ('≈' in str(r[3])) or ('aproximad' in str(r[10]).lower())
        out.append({'id': f'{SALA_SLUG}-{REUNIAO_ID}-{DATE_ISO}-{i:03d}', 'sala': SALA_SLUG, 'reuniao': REUNIAO_VAL, 'data_reuniao': DATE_ISO,
                    'instituicao': r[0], 'local': r[1], 'indicador': r[2], 'valor': r[3], 'valor_num': v, 'valor_min': vmin, 'valor_max': vmax,
                    'aproximado': aprox, 'unidade': r[4], 'data_referencia': r[5], 'periodo': r[6], 'tipo': r[7],
                    'fonte': SOURCES[r[8]][0] if r[8] in SOURCES else r[8], 'fonte_chave': r[8], 'pagina_fonte': r[9],
                    'fonte_url': ('' if r[8] in NOT_HOSTED else f'{BASEURL}fontes/{r[8]}.pdf#page={r[9]}'), 'observacoes': r[10]})
    return out

def build():
    from PIL import Image
    used = {f'assets/{k}_{p:02d}.png' for k,_,_,figs in SECTIONS for p,_,_ in figs}
    for p in (W/'assets').glob('*.png'):
        if f'assets/{p.name}' not in used: p.unlink()
    SIZES = {f'assets/{p.name}': Image.open(p).size for p in (W/'assets').glob('*.png')}
    meta = {}
    for k,(lab,fn) in SOURCES.items():
        if k in NOT_HOSTED:
            meta[k] = {'institution': lab, 'filename': fn, 'sha256': None, 'pages': NOT_HOSTED[k], 'hosted': False, 'note': NOT_HOSTED_NOTE.get(k, 'Aviso de informação restrita na apresentação; não hospedada nem reproduzida.')}
            continue
        b = (W/'fontes'/f'{k}.pdf').read_bytes()
        meta[k] = {'institution': lab, 'filename': fn, 'sha256': hashlib.sha256(b).hexdigest(), 'pages': len(fitz.open(W/'fontes'/f'{k}.pdf')), 'bytes': len(b)}
    n = 0; secs = []
    for i,(key,title,paras,figs) in enumerate(SECTIONS,1):
        fl = []
        for p,t,c in figs:
            n += 1; src = f'assets/{key}_{p:02d}.png'
            fl.append(f'<figure id="fig-{n:02d}"><a class="image-link" href="{src}" data-zoom="{src}" aria-label="Ampliar {e(t)}"><img src="{src}" alt="{e(t)} — {meta[key]["institution"]}; página {p}" width="{SIZES[src][0]}" height="{SIZES[src][1]}" loading="lazy"></a><figcaption><strong>Figura {n:02d} · {e(t)}</strong>{e(c)}<span class="figsource">Fonte: {meta[key]["institution"]}, apresentação de {DATE_BR}, página {p}. Reprodução da página original.</span><span class="figlinks"><a href="{src}" data-zoom="{src}">Ampliar figura</a><a href="fontes/{key}.pdf#page={p}" target="_blank" rel="noopener">Ver página na apresentação original</a></span></figcaption></figure>')
        secs.append(f'<section class="chapter" id="{key}"><div class="section-tag">Vertical {i:02d} · {f"{len(figs)} figuras originais" if figs else "resumo em texto"}</div><h2>{e(title)}</h2>{"".join("<p>"+e(x)+"</p>" for x in paras)}{f'<h3>Evidências gráficas da instituição</h3><div class="gallery">{"".join(fl)}</div>' if figs else '<p class="note small">' + e(NOT_HOSTED_SECTION_NOTE.get(key, 'A apresentação traz aviso de informação restrita aos participantes. Por isso, esta NT não reproduz páginas nem hospeda o arquivo; o resumo acima registra o que foi exposto na reunião transmitida publicamente.')) + '</p>'}<a class="backtop" href="#topo">Voltar ao início ↑</a></section>')
    final = STATUS == 'final'
    prep = STATUS == 'preparacao'
    REFS = ', '.join(f'{INI[k]} = {SOURCES[k][0]}' for k in SOURCES)
    state = 'NT final da reunião · reunião encerrada' if final else (f'PROVISÓRIA · versão {VERSION} · reunião prevista para 18/12, às 15h, ainda não realizada' if prep else 'Versão preliminar · reunião em andamento')
    status_note = ('NT final da reunião — versão '+VERSION+'. ' if final else ('Página provisória (versão '+VERSION+'), publicada antes da reunião a partir do ofício que a motivou, dos dados da 117ª reunião e das apresentações já recebidas (' + ', '.join(SOURCES[x][0] for x in SOURCES if x not in NOT_HOSTED) + '); as demais serão incorporadas conforme o recebimento. ') if prep else 'Versão preliminar publicada durante a reunião, a partir das apresentações recebidas (' + ', '.join(SOURCES[x][0] for x in SOURCES) + '). ') + PENDING + ' O quadro de acompanhamento traz recomendações analíticas, não deliberações. Sujeita à revisão da equipe.'
    credit = '<div aria-label="Supervisão técnica e suporte de IA" class="supervision-credit"><p class="credit-name">Supervisionado por <strong>José Aguiar de Lima Jr.</strong></p><p>Especialista em Geoprocessamento<br/>Gabinete da Superintendência de Operações e Eventos Críticos — SOE/ANA</p><p class="credit-ai">Elaboração com suporte de inteligência artificial (IA).</p></div>'
    pdfname = PDFNAME
    pdfbtn = f'<a class="button primary" download="{pdfname}" href="documentos/{pdfname}">Baixar NT completa · PDF</a>' if (W/'documentos'/pdfname).exists() else ''
    buttons = f'<div aria-label="Acesso à Nota Técnica e aos indicadores" class="header-links buttons nt-actions" data-nt-actions-version="1.0" role="group">{pdfbtn}<a class="button{"" if pdfbtn else " primary"}" href="#executivo">Ler NT integral</a><a class="button" download="indicadores.csv" href="indicadores.csv">Baixar indicadores · CSV</a></div><div class="nt-secondary-actions screen-only"><button class="nt-print-button" onclick="window.print()" type="button">Imprimir / salvar PDF</button></div>'
    cross = ''.join(f'<tr><td><strong>{e(t)}</strong></td><td>{e(a)}</td><td>{e(b)}</td><td class="small"><strong>{e(k)}</strong></td><td>{e(l)}</td></tr>' for t,a,b,k,l in CROSS)
    follow = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>Recomendação de acompanhamento; não deliberação formal registrada.</td></tr>' for a,b in FOLLOW)
    srcs = ''.join((f'<li><strong>{e(m["institution"])}</strong> — {m["pages"]} página{"s" if m["pages"]!=1 else ""}. <a href="fontes/{k}.pdf" target="_blank" rel="noopener">Abrir apresentação integral</a> <span class="small">· SHA-256 {m["sha256"][:16]}…</span></li>' if m.get('sha256') else f'<li><strong>{e(m["institution"])}</strong> — {m["pages"]} página{"s" if m["pages"]!=1 else ""}. Não hospedada: {e(m["note"])}</li>') for k,m in meta.items())
    tipos = {'observado':'Observado','previsao':'Previsão','cenario':'Cenário','simulacao':'Simulação','indice_diagnostico':'Índice','restricao':'Restrição','cadastro':'Cadastro','impacto_citado':'Impacto citado','historico':'Histórico'}
    def tbl(head, rows):
        return '<div class="tablewrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    lk = lambda k,p: (f'{INI[k]}, p. {p}' if k in NOT_HOSTED else f'<a href="fontes/{k}.pdf#page={p}" target="_blank" rel="noopener">{INI[k]}, p. {p}</a>')
    rows = ''.join(f'<tr><td>{e(r[0])}</td><td>{e(r[1])}</td><td>{e(r[2])}</td><td><strong>{e(r[3])}</strong></td><td>{e(r[4])}</td><td>{e(r[5])}</td><td>{tipos.get(r[7],r[7])}</td><td>{lk(r[8],r[9])}</td><td class="small">{e(r[10])}</td></tr>' for r in IND)
    comp = tbl(COMP_HEAD, COMP_ROWS(lk)) if COMP_ROWS(lk) else ''
    annex_tables = ''.join(f'<h3>I.{i} {e(t)}</h3>' + tbl(h, r(lk)) + (f'<p class="small">{e(nt)}</p>' if nt else '') for i,(t,h,r,nt) in enumerate(ANNEX,1))
    nbase = len(ANNEX)+1
    anexo = f'<section class="chapter" id="anexo-i"><div class="section-tag">Anexo</div><h2>ANEXO I — Reunião em números</h2><p>Quadro de consulta por variável, período e fonte, também para o Relatório Anual e a Conjuntura. Observações, índices, previsões, simulações e restrições permanecem separados. Referências: {REFS}, com a página da apresentação.</p><div class="note"><strong>Dados para automação.</strong> A base completa ({len(IND)} registros) está em <a href="indicadores.csv" download>CSV</a> (separador “;”, UTF-8) e em <a href="indicadores.json">JSON</a>. Cada registro tem identificador estável, sala, número e data da reunião, tipo (observado, previsão, simulação, índice, histórico, restrição, cadastro), valor como na fonte e <code>valor_num</code> com ponto decimal, faixa (<code>valor_min</code>/<code>valor_max</code>), marca de valor aproximado e link para a página da apresentação de origem.</div>{annex_tables}<h3>I.{nbase} Base completa</h3><div class="tablewrap"><table><thead><tr><th>Instituição</th><th>Local</th><th>Indicador</th><th>Valor</th><th>Unidade</th><th>Data</th><th>Tipo</th><th>Fonte</th><th>Observação</th></tr></thead><tbody>{rows}</tbody></table></div><p><a href="#topo">Voltar ao início ↑</a></p></section>'
    nav = ''.join(f'<a href="#{k}">{NAVL[k]}</a>' for k,_,_,_ in SECTIONS)
    doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(META_DESC)}"><title>{e(PAGE_TITLE)}</title>{STYLES}<style>header a.back{{display:inline-block;border:0;padding:0;margin:0 0 18px;font:600 14px system-ui;color:#cce9ed;text-decoration:underline;text-underline-offset:3px;background:none}}header a.back:hover{{color:#fff}}@media print{{header a.back{{display:none}}}}</style></head><body id="topo"><header><a class="back" href="../../salas/#paraiba-do-sul">← Sumário geral — Salas SOE</a><div class="eyebrow">SOE/ANA · Gabinete | Acompanhamento técnico</div><h1>{H1_HTML}</h1><p class="lead"><strong>{e(LEAD)}</strong></p><p>{DATE_LONG} · {state}</p><p class="hero-meta">{len(SECTIONS)} verticais · {n} figuras originais · Edição web {VERSION}</p>{credit}{buttons}</header><nav aria-label="Navegação da Nota Técnica"><a href="#executivo">Síntese</a>{nav}<a href="#cruzamentos">Cruzamentos</a><a href="#encaminhamentos">Acompanhamento</a><a href="#fontes">Fontes</a><a href="#anexo-i">Anexo I</a></nav><main>
<section class="chapter" id="executivo"><div class="section-tag">Síntese</div><h2>Síntese executiva</h2><h3>{e(EXEC_TITLE)}</h3>{"".join("<p>"+e(x)+"</p>" for x in EXEC_PARAS)}<div class="metrics">{"".join(f'<div class="metric"><span>{e(a)}</span><b>{e(b)}</b><small>{e(c)}</small></div>' for a,b,c in METRICS)}</div><div class="note{"" if final else " warning"}"><strong>Escopo e registro.</strong> {e(status_note)}</div>{f'<h3>{e(COMP_TITLE)}</h3>'+comp+COMP_NOTE if comp else ""}</section>
{"".join(secs)}
<section class="chapter" id="cruzamentos"><div class="section-tag">Integração entre instituições</div><h2>Cruzamentos técnicos e consequências operacionais</h2>{"".join("<p>"+e(x)+"</p>" for x in CROSS_PARAS)}<h3>Confronto de dados entre instituições</h3><p>Referências: {REFS}, com a página da apresentação.</p><div class="tablewrap"><table><thead><tr><th>Tema</th><th>Dado A</th><th>Dado B</th><th>Tipo</th><th>Leitura</th></tr></thead><tbody>{cross}</tbody></table></div></section>
<section class="chapter" id="encaminhamentos"><div class="section-tag">Acompanhamento</div><h2>Quadro de acompanhamento</h2><div class="tablewrap"><table><thead><tr><th>Referência</th><th>Acompanhamento proposto</th><th>Status</th></tr></thead><tbody>{follow}</tbody></table></div></section>
<section class="chapter" id="fontes"><div class="section-tag">Documentação e rastreabilidade</div><h2>Fontes e apresentações integrais</h2><p>As figuras reproduzem páginas das apresentações recebidas para a reunião de {DATE_BR}. As cópias abaixo são os arquivos usados nesta edição, identificados por SHA-256 no <a href="manifesto.json">manifesto</a>. Cortes de observação e previsão são os de cada instituição. {PENDING}</p><ul class="source-list">{srcs}</ul><h3>Registro da reunião e referências</h3><ul class="source-list"><li><strong>Apresentações das reuniões (ANA)</strong> — <a href="https://www.gov.br/ana/pt-br/assuntos/monitoramento-e-eventos-criticos/eventos-criticos/apresentacoes-das-reunioes/apresentacoes-das-reunioes" target="_blank" rel="noopener">gov.br/ana · apresentações das reuniões</a></li><li><strong>Transmissão e gravação (YouTube da ANA)</strong> — {YOUTUBE}</li><li><strong>Boletins diários da Sala de Situação</strong> — <a href="https://www.gov.br/ana/pt-br/sala-de-situacao/todos-os-boletins-diarios" target="_blank" rel="noopener">gov.br/ana · todos os boletins diários</a></li><li><strong>Painel El Niño — boletim mensal</strong> — <a href="https://www.gov.br/ana/pt-br/sala-de-situacao/painel-el-nino/el-nino-boletim-mensal" target="_blank" rel="noopener">gov.br/ana · Painel El Niño</a></li></ul><p><a href="#anexo-i">Anexo I — Reunião em números ({len(IND)} registros)</a> · <a href="indicadores.csv" download>Indicadores · CSV</a> · <a href="https://www.gov.br/ana/pt-br/assuntos/monitoramento-e-eventos-criticos/eventos-criticos/apresentacoes-das-reunioes/apresentacoes-das-reunioes" target="_blank" rel="noopener">Apresentações das reuniões — ANA</a></p></section>
{anexo}
</main><footer>{credit}<p>{DATE_LONG} · {H1} · Edição web {VERSION}.<br/>Protótipo técnico em ambiente pessoal, sem valor de publicação institucional da ANA. Esta publicação não substitui ato administrativo, ata ou manifestação institucional formal.</p><p><a href="../../salas/#paraiba-do-sul">← Sumário geral — Salas SOE (Paraíba do Sul · GAOPS)</a> · <a href="#topo">Voltar ao início</a></p></footer><dialog id="zoom" aria-label="Figura ampliada"><button type="button">Fechar ×</button><img alt="Figura ampliada"><p id="zoom-caption"></p></dialog><script>{SCRIPT}</script></body></html>'''
    (W/'index.html').write_text(doc, encoding='utf-8')
    with open(W/'indicadores.csv','w',encoding='utf-8-sig',newline='') as f:
        cols = ['instituicao','local','indicador','valor','unidade','data_referencia','periodo','tipo','fonte','pagina_fonte','fonte_url','observacoes',
                'valor_num','valor_min','valor_max','aproximado','sala','reuniao','data_reuniao','id']
        wr = csv.writer(f, delimiter=';'); wr.writerow(cols)
        fmt = lambda x: '' if x is None else (('%g' % x) if isinstance(x, float) else ('sim' if x is True else 'nao' if x is False else x))
        for m in machine_rows(): wr.writerow([fmt(m[c]) for c in cols])
    (W/'indicadores.json').write_text(json.dumps({'schema':'soe-salas/indicadores/1.0','sala':SALA_SLUG,'reuniao':REUNIAO_VAL,'data_reuniao':DATE_ISO,
      'titulo':H1,'versao':VERSION,'estado':('NT final da reunião' if final else ('Em preparação' if prep else 'Versão preliminar · reunião em andamento')),
      'campos':{'valor':'texto como na fonte','valor_num':'número com ponto decimal (vazio se não numérico ou faixa)','valor_min/valor_max':'limites de faixas; iguais a valor_num em valores simples',
                'aproximado':'true quando lido de gráfico ou mapa','tipo':'observado | previsao | simulacao | indice_diagnostico | historico | restricao | cadastro'},
      'registros':machine_rows()},ensure_ascii=False,indent=1),encoding='utf-8')
    (W/'manifesto.json').write_text(json.dumps({'publication_version':VERSION,'version':VERSION,'date':DATE_ISO,
      'status':('NT final da reunião' if final else ('Em preparação' if prep else 'Versão preliminar · reunião em andamento')),
      **({'editorial_state':'preparation','state_label':'PROVISÓRIA — reunião ainda não realizada','edition_label':'Página provisória · versão '+VERSION} if prep else {}),
      'catalog_description':CATALOG(n,len(CROSS),len(IND)),
      'meeting':DATE_ISO+' / '+H1,'generated_at_utc':datetime.now(timezone.utc).isoformat(),
      'figure_count':n,'indicator_rows':len(IND),'indicators_csv':'indicadores.csv','indicators_json':'indicadores.json','sources':meta,'missing_sources':[],'not_hosted_sources':list(NOT_HOSTED)},ensure_ascii=False,indent=2),encoding='utf-8')
    print('ok', n, 'figs', len(IND), 'ind')

if __name__ == '__main__':
    render(); build()
