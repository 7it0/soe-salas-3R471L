"""Conteúdo editorial da 2ª Reunião Extraordinária em 2026 do GAOPS — Paraíba do Sul (18/12/2026).
Motivo: ofício da Ambev S/A — Cervejaria do Vale (Estrada do Jaguari, km 12, Jacareí/SP) pedindo redução emergencial
de vazão no rio Jaguari até 19/12 (balsa flutuante da captação danificada na madrugada de 15/12). Não publicar o CNPJ.
Reunião de referência: gaops/117a-2026-12-08/ (edição 0.2; final 1.0 pendente).
ESTRUTURA PRÉ-REUNIÃO: nada aqui foi publicado. Campos marcados com TODO esperam as apresentações
ou falas aprovadas (falas e decisões só entram após OK do usuário).
Layout e regras em build.py. Páginas = páginas físicas dos PDFs, contadas desde 1."""

DATE_ISO = '2026-12-18'
DATE_LONG = '18 de dezembro de 2026'
H1 = '2ª Reunião Extraordinária em 2026 do GAOPS — 18/12/2026'
LEAD = 'Nota Técnica PROVISÓRIA — Paraíba do Sul'
PAGE_TITLE = 'Paraíba do Sul · 2ª Reunião Extraordinária em 2026 do GAOPS (18/12/2026) · Nota Técnica'
META_DESC = ('2ª Reunião Extraordinária em 2026 do GAOPS (Paraíba do Sul), 18/12/2026: pedido da Ambev de redução '
             'emergencial de vazão no rio Jaguari (Jacareí/SP) até 19/12 para reparo da captação. Nota Técnica web com as apresentações das instituições.')
PDFNAME = 'NT_GAOPS_2a_Extraordinaria_2026_18-12-2026_FINAL.pdf'
YOUTUBE = '<a href="https://www.youtube.com/@anagovbr" target="_blank" rel="noopener">canal da ANA no YouTube</a>'

# chave -> (instituição, nome original). Só entram as apresentações efetivamente recebidas.
# Esperadas (TODO confirmar na reunião): 'ambev' (pedido e reparo), 'ons' (proposta de operação),
# 'ana' (restrições e instrumento), 'inpe'/'cemaden' (chuva e vazões no período do reparo).
SOURCES = {'ambev': ('Ambev S/A — Cervejaria do Vale (ofício de 16/12/2026)', 'AMBEV.pdf')}
NOT_HOSTED = {'ambev': 1}   # ofício citado, não hospedado (contém CNPJ e dados da empresa)
NOT_HOSTED_NOTE = {'ambev': 'Ofício de usuário com dados cadastrais da empresa; citado, não hospedado nem reproduzido.'}
NOT_HOSTED_SECTION_NOTE = {'ambev': 'O ofício contém dados cadastrais da empresa e não é hospedado nem reproduzido nesta NT; o resumo acima registra o pedido.'}
INI = {'inpe': 'I', 'inmet': 'I', 'cemaden': 'C', 'ons': 'O', 'ana': 'A', 'sgb': 'S', 'ambev': 'Of'}
NAVL = {'inpe': 'INPE/INMET', 'inmet': 'INPE/INMET', 'cemaden': 'CEMADEN', 'ons': 'ONS', 'ana': 'ANA',
        'sgb': 'SGB', 'ambev': 'Ambev (ofício)'}
PENDING = 'Apresentações, discussão, decisões e encerramento ainda não registrados.'

# (chave, título, [parágrafos], [(página, título, legenda)]). Ordem prevista; só entram as recebidas.
SECTIONS_PLAN = [
 ('ambev', 'Ambev — avaria na captação do rio Jaguari e pedido de redução de vazão',
  ['A Ambev S/A — Cervejaria do Vale, na Estrada do Jaguari, km 12, em Jacareí (SP), pediu em ofício de 16/12/2026, dirigido à Axia Energia e ao ONS, a redução emergencial '
   'da vazão no rio Jaguari. Na madrugada de 15/12, a balsa flutuante do sistema de captação foi danificada, provavelmente '
   'pelas oscilações do rio e por condições climáticas adversas. Uma das bombas de alimentação da cervejaria ficou submersa '
   'e a outra estava perto de alagar, com risco imediato de parada geral da cervejaria [ofício da Ambev].',
   'A empresa pede que a vazão seja mantida reduzida, a princípio, até 19/12, e se compromete a avisar se os planos de '
   'contenção funcionarem antes disso [ofício da Ambev]. O ofício não informa a vazão pretendida.',
   'O pedido envolve o trecho do rio Jaguari a jusante da UHE Jaguari, cuja defluência mínima é de 4 m³/s pela '
   'Res. Conjunta ANA/DAEE/IGAM/INEA nº 1.382/2015. Na 117ª reunião, o reservatório estava em cerca de 90% do volume útil '
   '(06/12), com defluência entre cerca de 4 e 6 m³/s (leitura aproximada do gráfico) [117ª, O, p. 11].']),
 ('ons', 'ONS — condição atual dos reservatórios e proposta de operação',
  ['TODO: VU por reservatório e equivalente (data); afluência e defluência do último dia; '
   'reservatório que absorve a redução, defluência proposta × mínima da Res. Conjunta 1.382/2015; '
   'efeito em Funil (volume de espera ~79% na 117ª), em Santa Cecília (jusante 71 m³/s; bombeamento 119 m³/s) '
   'e em Pereira Passos (120 m³/s); simulação: premissa de simulação, não decisão desta Sala.']),
 ('ana', 'ANA — enquadramento regulatório',
  ['TODO: instrumento previsto (operação especial do art. 4º da Res. Conjunta 1.382/2015 ou comunicado); '
   'anuência de DAEE/SP Águas, IGAM e INEA; usuários a jusante notificados.']),
 ('inpe', 'INPE/INMET — chuva prevista na janela do reparo',
  ['TODO: previsão de 7 e 15 dias; risco de chuva forte que exija defluência maior durante o reparo.']),
 ('cemaden', 'CEMADEN — vazões previstas no trecho',
  ['TODO: GEFS/MHD para o trecho da captação; comparação com a 117ª (MHD Santa Cecília 600–700 m³/s até 04/01).']),
]
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] in SOURCES]   # figuras entram com os PDFs

EXEC_TITLE = 'TODO: manchete após as apresentações (pedido da AMBEV, redução aprovada ou não, prazo)'
EXEC_PARAS = [
 'A 2ª Reunião Extraordinária em 2026 do GAOPS (18/12/2026) foi convocada para avaliar o pedido emergencial da Ambev (Cervejaria do Vale, '
 'Jacareí/SP) de redução da vazão no rio Jaguari até 19/12. A balsa flutuante da captação foi danificada em 15/12, com risco '
 'de parada geral da cervejaria [ofício da Ambev].',
 'Na 117ª reunião, a UHE Jaguari estava em cerca de 90% do volume útil (06/12), em alta contínua desde setembro, com defluência '
 'já próxima da mínima de 4 m³/s fixada pela Res. Conjunta 1.382/2015 (leitura aproximada do gráfico) [117ª, O, p. 11]. '
 'A margem para reduzir a defluência e o espaço para reter água até 19/12 são, portanto, os pontos centrais da análise.',
 'TODO: situação hidrológica atual (ONS) e confronto com a 117ª.',
 'TODO: proposta de operação e condições (vazão, duração, retorno).',
]
METRICS = [
 # TODO: ('Redução pedida', '— m³/s', 'AMBEV · trecho · duração'),
 # TODO: ('Armazenamento equivalente', '—%', 'ONS · data · 65,49% em 06/12'),
 # TODO: ('Reservatório de controle', '—% VU', 'ONS · data'),
]

COMP_TITLE = 'Comparação com a 117ª reunião (08/12/2026) — previsto × observado'
COMP_HEAD = ['Indicador', '117ª · 08/12', '2ª Extraordinária · 18/12', 'Leitura']
# (indicador, valor 117ª, chave fonte atual, página, valor atual, leitura). Linha só aparece com valor atual.
PREV = [
 ('Armazenamento equivalente', '65,49% (06/12) [117ª, O, p. 5]', 'ons', None, '', ''),
 ('Jaguari · defluência', '≈ 4–6 m³/s (mín 4) [117ª, O, p. 11]', 'ons', None, '', 'Margem de redução'),
 ('Paraibuna · VU', '≈ 55% (06/12) [117ª, O, p. 9]', 'ons', None, '', ''),
 ('Santa Branca · VU', '≈ 69% (06/12) [117ª, O, p. 10]', 'ons', None, '', ''),
 ('Jaguari · VU', '≈ 90% (06/12) [117ª, O, p. 11]', 'ons', None, '', ''),
 ('Funil · VU', '75–80%, volume de espera ~79% [117ª, O, p. 12]', 'ons', None, '', ''),
 ('Santa Cecília · dezembro', '236% MLT (até 08/12) [117ª, O, p. 3]', 'ons', None, '', ''),
 ('GEFS 14 dias (até 22/12)', '≈ 181 mm, acima da climatologia (~140 mm) [117ª, C]', 'cemaden', None, '', 'Previsto × observado: confirmar com chuva observada até 18/12'),
 ('MHD Santa Cecília (até 04/01)', '≈ 600–700 m³/s, vazão natural [117ª, C, p. 13]', 'cemaden', None, '', ''),
 ('Semana 20–29/12', 'Chuva abaixo da média (BAM, CFS, ECMWF) [117ª, I, p. 9]', 'inpe', None, '', 'Janela coincide com o reparo'),
]
def COMP_ROWS(lk):
    return [[ind, prev, f'<strong>{cur}</strong> ' + lk(k, p), leit] for ind, prev, k, p, cur, leit in PREV if cur and k in SOURCES]
COMP_NOTE = ('<p class="small">Valores da 117ª conforme a <a href="../117a-2026-12-08/index.html">NT de 08/12/2026</a> '
             '(edição 0.2). Datas de referência distintas entre instituições foram preservadas; leituras de gráfico marcadas com ≈.</p>')

CROSS_PARAS = []
# (Tema, Dado A, Dado B, Tipo, Leitura). Verificações já previstas:
CROSS_PLAN = [
 ('Jaguari: redução × mínima', 'Ambev: pede vazão reduzida no rio Jaguari até 19/12 [ofício].',
  '117ª: defluência de Jaguari ≈ 4–6 m³/s; mínima de 4 m³/s (Res. Conjunta 1.382/2015) [117ª, O, p. 11].', 'Atenção operacional', 'TODO: margem real de redução'),
 ('Vazão no ponto da captação', 'ONS: defluência de Jaguari (TODO).', 'Contribuição incremental entre a barragem e a captação (TODO).', 'Complementar', 'TODO: quanto é controlável'),
 ('Jaguari: espaço para reter', 'ONS: VU atual e afluência prevista (TODO).', '117ª: ≈ 90% VU em 06/12, em alta [117ª, O, p. 11]; GEFS ≈ 181 mm até 22/12.', 'Atenção operacional', 'TODO: risco de vertimento até 19/12'),
 ('Transposição Jaguari–Atibainha', 'Sabesp/ONS: vazão transposta atual (TODO).', '117ª: até 5,13 m³/s considerado na curva de 2027 [117ª, O, p. 21].', 'Complementar', 'TODO: alívio possível para o reservatório'),
 ('Redução × mínimas vigentes', 'ONS: defluências propostas (TODO).',
  'Res. Conjunta 1.382/2015: Paraibuna 10, Santa Branca 30, Jaguari 4, Funil 70, jusante de Santa Cecília 71, '
  'bombeamento 119 (média diária) e Pereira Passos 120 m³/s.', 'Atenção operacional', 'TODO'),
 ('Retenção × espaço nos reservatórios', 'ONS: VU atual de quem retém a água (TODO).',
  '117ª: Funil junto ao volume de espera; Jaguari ≈ 90% [117ª, O, pp. 11–12].', 'Atenção operacional', 'TODO'),
 ('Chuva prevista × janela do reparo', 'INPE/CEMADEN: previsão até o fim do reparo (TODO).',
  '117ª: GEFS ≈ 181 mm até 22/12; abaixo da média em 20–29/12.', 'Complementar', 'TODO'),
 ('Usuários a jusante', 'AMBEV: redução pedida (TODO).',
  'Demais captações no trecho e no Guandu (a apresentar).', 'Atenção operacional', 'TODO'),
]
CROSS = []
FOLLOW = [
 # TODO após OK: decisões do encerramento, com marcação [decisão da reunião].
]

# (instituição, local, indicador, valor, unidade, data, período, tipo, chave_fonte, página, observação)
IND = []

ANNEX = [
 # I.1 Pedido da AMBEV · I.2 Reservatórios (ONS) · I.3 Restrições vigentes · I.4 Previsões na janela do reparo
]

def CATALOG(n_fig, n_cross, n_ind):
    return ('Reunião extraordinária sobre o pedido emergencial da Ambev de redução de vazão no rio Jaguari (Jacareí/SP) até 19/12, após avaria na captação em 15/12. '
            f'{n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')


# ===================== PÁGINA PROVISÓRIA (preparação, antes das apresentações) =====================
# Substituir pelos blocos definitivos à medida que as apresentações chegarem.
EXEC_TITLE = 'Ambev pede redução emergencial de vazão no rio Jaguari até 19/12 após avaria na captação; Jaguari estava perto de 90% do volume útil e já perto da defluência mínima'
EXEC_PARAS = EXEC_PARAS[:2] + [
 'Esta é uma página provisória, publicada antes da reunião. As apresentações das instituições serão incorporadas conforme '
 'o recebimento; por ser uma reunião extraordinária, pode não haver material novo de INPE/INMET e CEMADEN.']
METRICS = [
 ('Prazo pedido', 'até 19/12', 'Ambev · ofício de 16/12 · vazão pretendida não informada'),
 ('UHE Jaguari · volume útil', '≈ 90%', '117ª · ONS · 06/12 · leitura do gráfico'),
 ('Jaguari · defluência mínima', '4 m³/s', 'Res. Conjunta 1.382/2015 · defluência ≈ 4–6 m³/s na 117ª'),
 ('Armazenamento equivalente', '65,49%', '117ª · ONS · 06/12'),
]
def COMP_ROWS(lk):
    return [[ind, prev, (f'<strong>{cur}</strong> ' + lk(k, p)) if cur and k in SOURCES else 'aguardando apresentação', leit]
            for ind, prev, k, p, cur, leit in PREV]
CROSS_PARAS = ['Pontos de verificação preparados para a reunião, a partir do ofício e dos dados da 117ª. '
               'O preenchimento depende das apresentações e das discussões.']
CROSS = [(t, a.replace('(TODO)', '(a apresentar)').replace('(TODO: quem informou)', '(a apresentar)'), b.replace(' (TODO)', ' (a apresentar)'),
          k, 'A confirmar na reunião') for t, a, b, k, _ in CROSS_PLAN]
FOLLOW = [
 ('Ambev', 'Informar a vazão máxima compatível com o reparo, o cronograma da contenção e o aviso de retorno à operação normal.'),
 ('ONS / Axia Energia', 'Informar a defluência atual de Jaguari, a margem até a mínima de 4 m³/s e o espaço no reservatório até 19/12.'),
 ('ANA / órgãos gestores', 'Avaliar o enquadramento de eventual redução (operação especial, art. 4º da Res. Conjunta 1.382/2015).'),
]
IND = [
 ('Ambev','Rio Jaguari · captação (Jacareí/SP)','Data da avaria na balsa de captação','15/12/2026','data','2026-12-15','Madrugada','observado','ambev',1,'Uma bomba submersa e outra perto de alagar'),
 ('Ambev','Rio Jaguari · captação (Jacareí/SP)','Prazo pedido para vazão reduzida','19/12/2026','data','2026-12-16','A princípio','cadastro','ambev',1,'Vazão pretendida não informada no ofício'),
]
ANNEX = [
 ('Pedido da Ambev (ofício de 16/12/2026)', ['Item','Conteúdo','Fonte'],
  lambda lk: [['Local','Captação no rio Jaguari, Estrada do Jaguari, km 12, Jacareí (SP)',lk('ambev',1)],
              ['Avaria','Balsa flutuante danificada na madrugada de 15/12; uma bomba submersa, outra perto de alagar',lk('ambev',1)],
              ['Pedido','Redução emergencial da vazão no rio Jaguari, a princípio até 19/12',lk('ambev',1)],
              ['Vazão pretendida','Não informada',lk('ambev',1)]], ''),
 ('Referências da 117ª reunião (08/12/2026)', ['Item','Valor','Fonte'],
  lambda lk: [['UHE Jaguari · volume útil','≈ 90% (06/12)','117ª, O, p. 11'],['UHE Jaguari · defluência','≈ 4–6 m³/s','117ª, O, p. 11'],
              ['Armazenamento equivalente','65,49% (06/12)','117ª, O, p. 5'],['Funil · volume útil','75–80%; volume de espera ~79%','117ª, O, p. 12'],
              ['Transposição Jaguari–Atibainha (curva 2027)','até 5,13 m³/s','117ª, O, p. 21']],
  'Leituras de gráfico marcadas com ≈. Valores da reunião anterior, não atualizados.'),
 ('Vazões mínimas da Res. Conjunta ANA/DAEE/IGAM/INEA nº 1.382/2015', ['Ponto','Mínima (m³/s)','Observação'],
  lambda lk: [['Paraibuna','10','instantânea'],['Santa Branca','30','instantânea'],['Jaguari','4','instantânea'],['Funil','70','instantânea'],
              ['Santa Cecília (jusante)','71','instantânea'],['Bombeamento Santa Cecília','119','média diária'],['Pereira Passos','120','instantânea']],
  'Texto vigente conforme página da ANA; não substitui a publicação no DOU de 11/12/2015.'),
]
def CATALOG(n_fig, n_cross, n_ind):
    return ('Página provisória: pedido emergencial da Ambev de redução de vazão no rio Jaguari (Jacareí/SP) até 19/12, '
            'após avaria na captação em 15/12; Jaguari perto de 90% do volume útil e da defluência mínima de 4 m³/s. Apresentações aguardadas.')

# ===================== VERSÃO 0.1 PROVISÓRIA — INPE/INMET recebido (18/12, antes da reunião) =====================
SOURCES = {'ambev': SOURCES['ambev'], 'inpe': ('INPE/INMET', 'REUNIAO_ANA_GAOPS_18122026.pdf')}
PENDING = 'Apresentações de ONS, CEMADEN e demais instituições, discussão, decisões e encerramento ainda não registrados.'
INPE_SECTION = ('inpe', 'INPE/INMET — chuva observada, previsão de curto prazo e subsazonal, prognóstico JFM 2027', [
 'A capa identifica a reunião como “2ª Reunião Extraordinária em 2026 do GAOPS”, em 18/12/2026 [I, p. 1].',
 'O trimestre setembro–novembro fechou com anomalia positiva de chuva na bacia, a mesma leitura da 117ª. Os mapas trazem caixas com as anomalias '
 'de +112,4 mm em setembro, +93,0 mm em outubro, +44,9 mm em novembro e +250,3 mm no trimestre [I, p. 3]. A série MERGE da bacia mostra '
 'cerca de +112, +100 e +38 mm nos mesmos meses (leitura aproximada do gráfico) [I, p. 5]. A lâmina não informa se as caixas dos mapas se '
 'referem à bacia ou à área do mapa; os dois conjuntos foram preservados.',
 'Dezembro, até 17/12, tem acumulados em torno de 50 a 150 mm na bacia, com anomalia positiva no trecho paulista e próxima da normal a '
 'levemente negativa no trecho fluminense (leitura aproximada do mapa). As caixas do mapa indicam média de 141,5 mm e anomalia de +27,2 mm, '
 'com a mesma ressalva sobre a área de referência [I, p. 4]. A imagem GOES-19 de 18/12 não mostra nebulosidade organizada sobre a bacia [I, p. 6].',
 'Para o período do pedido da Ambev, o MONAN prevê pouca chuva no sábado (19/12), núcleos isolados de até cerca de 25–35 mm no domingo (20/12), '
 'mais no médio e baixo curso, e chuva fraca e dispersa na segunda-feira (21/12) (leitura aproximada dos mapas) [I, p. 8]. O BAM (referência 16/12) '
 'indica a semana 1 (16–22/12) próxima da normal a levemente abaixo, a semana 2 (23–29/12) abaixo da média e sinal fraco nas semanas 3 '
 '(30/12–05/01) e 4 (06–12/01) [I, p. 9].',
 'Para janeiro–março de 2027, a normal climatológica na bacia fica entre 500 e 800 mm, com temperatura média entre 18 e 24 °C [I, p. 11]. '
 'O prognóstico multimodelo CPTEC/INMET/FUNCEME não indica categoria dominante de chuva na maior parte da bacia, com leve tendência acima '
 'da normal na porção mineira e fluminense, e aponta temperatura acima da normal [I, p. 12]. As previsões mensais do INMET e do BAM1.2 '
 'para janeiro, fevereiro e março não mostram anomalias fortes sobre a bacia [I, p. 13].'],
 [(3,'Precipitação e anomalias — setembro a novembro de 2026','Acumulado (acima) e anomalia (abaixo) por mês e no trimestre. Bacia em contorno vermelho. As caixas “Med.” e “Anom.” não informam a área de referência. Como ler: na anomalia, verde = chuva acima da média e cinza = abaixo, em mm.'),
  (4,'Precipitação e anomalia — parcial de dezembro (até 17/12/2026)','Anomalia positiva no trecho paulista e próxima da normal a negativa no fluminense. Corte parcial; não representa o fechamento do mês.'),
  (5,'Evolução da anomalia de chuva na bacia — outubro/2025 a novembro/2026','Série MERGE. Três meses seguidos com anomalia positiva (set–nov/2026). Valores lidos do gráfico são aproximados.'),
  (6,'Imagem do satélite GOES-19 — 18/12/2026','Contexto de nebulosidade no dia da reunião; não é acumulado de chuva.'),
  (8,'Previsão para 19 a 21/12 — modelo MONAN (CPTEC/INPE)','Chuva diária prevista (mm em 24 h). Mais chuva no domingo (20/12), em núcleos isolados. Coincide com o prazo pedido pela Ambev (até 19/12) e os dias seguintes.'),
  (9,'Previsão subsazonal de anomalia de chuva — quatro semanas (BAM, ref. 16/12)','Semana 1 próxima da normal a levemente abaixo; semana 2 abaixo da média; semanas 3 e 4 com sinal fraco. Como ler: tons de amarelo/laranja = chuva abaixo da média; azul = acima; branco = próximo da normal (mm na semana).'),
  (11,'Normal climatológica de precipitação e temperatura — JFM','Na bacia, chuva normal entre 500 e 800 mm no trimestre e temperatura média entre 18 e 24 °C.'),
  (12,'Prognóstico multimodelo para JFM 2027 — chuva e temperatura','Chuva sem categoria dominante na maior parte da bacia; temperatura acima da normal. Como ler: a cor indica a probabilidade (%) do tercil mais provável. Azul = acima da normal; amarelo/vermelho = abaixo; branco = as três categorias com a mesma chance. “Temp. 2m” é a temperatura do ar a 2 m do solo; vermelho = acima da normal.'),
  (13,'Previsão sazonal mensal de anomalias de chuva — janeiro a março de 2027','Previsões do INMET (acima) e do BAM1.2 (abaixo) por mês; sem anomalias fortes sobre a bacia. Como ler: azul = acima da média; laranja/vermelho = abaixo (mm no mês).')])
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] == 'ambev'] + [INPE_SECTION]

EXEC_TITLE = 'Ambev pede redução emergencial de vazão no rio Jaguari até 19/12; INPE prevê pouca chuva no período e semana de 23 a 29/12 abaixo da média'
EXEC_PARAS = EXEC_PARAS[:2] + [
 'Na apresentação do INPE/INMET, dezembro (até 17/12) segue com chuva perto da normal na bacia, positiva no trecho paulista '
 '(leitura aproximada) [I, p. 4]. Para os dias do pedido, o MONAN prevê pouca chuva em 19/12 e núcleos isolados em 20/12 [I, p. 8], '
 'e o BAM indica a semana de 23 a 29/12 abaixo da média [I, p. 9]. Isso reduz o risco de cheia no período do reparo, mas não altera '
 'o fato de Jaguari já estar perto de 90% do volume útil na 117ª.',
 'Página provisória: a reunião ainda não aconteceu. As apresentações do ONS e das demais instituições serão incorporadas se forem recebidas; '
 'por ser uma reunião extraordinária, pode não haver material novo de todas.']
METRICS = [
 ('Prazo pedido', 'até 19/12', 'Ambev · ofício de 16/12 · vazão pretendida não informada'),
 ('UHE Jaguari · volume útil', '≈ 90%', '117ª · ONS · 06/12 · leitura do gráfico'),
 ('Dezembro até 17/12 · anomalia', '+27,2 mm', 'INPE · caixa do mapa · área de referência não informada'),
 ('BAM · 23 a 29/12', 'abaixo da média', 'INPE · ref. 16/12'),
]
PREV = [r for r in PREV if r[2] != 'inpe'] + [
 ('Chuva set–nov (anomalia)', '≈ +110, +100 e +40 mm [117ª, I, p. 5]', 'inpe', 5, '≈ +112, +100 e +38 mm (série MERGE)', 'Mesmo diagnóstico; novembro consolidado'),
 ('BAM · fim de dezembro', '117ª (ref. 06/12): semana 20–26/12 negativa [117ª, I, p. 9]', 'inpe', 9, 'Semana 23–29/12 abaixo da média (ref. 16/12)', 'Previsões convergem para fim de dezembro mais seco; janelas não coincidem'),
 ('Chuva de dezembro', '117ª: parcial até 07/12 abaixo de 50 mm, anomalia levemente negativa [117ª, I, p. 4]', 'inpe', 4, '≈ 50–150 mm até 17/12; anomalia +27,2 mm (caixa do mapa)', 'Chuva da 2ª semana de dezembro recompôs o mês (previsto: BAM positivo nas semanas 1–2)'),
]
CROSS = CROSS + [
 ('Chuva na janela do pedido', 'Ambev: pede vazão reduzida até 19/12 [ofício].', 'INPE: MONAN com pouca chuva em 19/12 e núcleos isolados em 20/12 [I, p. 8].', 'Complementar', 'Baixo risco de afluência alta no prazo do pedido (previsão)'),
 ('Anomalias set–nov: dois registros', 'INPE: caixas dos mapas +112,4 / +93,0 / +44,9 mm [I, p. 3].', 'INPE: série MERGE da bacia ≈ +112 / +100 / +38 mm [I, p. 5].', 'Divergência documental', 'Confirmar se as caixas se referem à bacia ou à área do mapa'),
]
IND = IND + [
 ('INPE/INMET','Mapa (área de referência não informada)','Anomalia de precipitação','+112,4','mm','2026-09','Mensal','observado','inpe',3,'Caixa “Anom.” do mapa'),
 ('INPE/INMET','Mapa (área de referência não informada)','Anomalia de precipitação','+93,0','mm','2026-10','Mensal','observado','inpe',3,'Caixa “Anom.” do mapa'),
 ('INPE/INMET','Mapa (área de referência não informada)','Anomalia de precipitação','+44,9','mm','2026-11','Mensal','observado','inpe',3,'Caixa “Anom.” do mapa'),
 ('INPE/INMET','Mapa (área de referência não informada)','Anomalia de precipitação','+250,3','mm','2026-11-30','Set–nov/2026','observado','inpe',3,'Caixa “Anom.” do mapa'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de precipitação (MERGE)','≈ 112','mm','2026-09','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de precipitação (MERGE)','≈ 100','mm','2026-10','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de precipitação (MERGE)','≈ 38','mm','2026-11','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Mapa (área de referência não informada)','Precipitação acumulada','141,5','mm','2026-12-17','01 a 17/12','observado','inpe',4,'Caixa “Med.” do mapa; parcial'),
 ('INPE/INMET','Mapa (área de referência não informada)','Anomalia de precipitação','+27,2','mm','2026-12-17','01 a 17/12','observado','inpe',4,'Caixa “Anom.” do mapa; parcial'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Chuva diária prevista (MONAN), núcleos','≈ 25 a 35','mm','2026-12-20','20/12','previsao','inpe',8,'Núcleos isolados; leitura aproximada do mapa'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de chuva prevista (BAM, semana 2)','abaixo da média','categoria','2026-12-16','23 a 29/12','previsao','inpe',9,'Referência 16/12'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Normal climatológica de chuva JFM','500 a 800','mm','JFM','Climatologia','historico','inpe',11,''),
 ('INPE/INMET','Bacia do Paraíba do Sul','Normal de temperatura média JFM','18 a 24','°C','JFM','Climatologia','historico','inpe',11,''),
 ('CPTEC/INMET/FUNCEME','Bacia do Paraíba do Sul','Tercil mais provável de chuva JFM 2027','sem categoria dominante','categoria','2026-12','JFM 2027','previsao','inpe',12,'Leve tendência acima na porção MG/RJ'),
 ('CPTEC/INMET/FUNCEME','Bacia do Paraíba do Sul','Tercil mais provável de temperatura JFM 2027','acima da normal','categoria','2026-12','JFM 2027','previsao','inpe',12,''),
]
ANNEX = ANNEX + [
 ('INPE/INMET — chuva observada e prevista', ['Item','Valor','Período','Fonte'],
  lambda lk: [['Anomalia set / out / nov (caixas dos mapas)','+112,4 / +93,0 / +44,9 mm','2026',lk('inpe',3)],
              ['Anomalia set / out / nov (série MERGE da bacia)','≈ +112 / +100 / +38 mm','2026',lk('inpe',5)],
              ['Dezembro parcial (caixas do mapa)','141,5 mm · anomalia +27,2 mm','01–17/12',lk('inpe',4)],
              ['MONAN','pouca chuva; núcleos isolados ≈ 25–35 mm em 20/12','19–21/12',lk('inpe',8)],
              ['BAM (ref. 16/12)','S1 ≈ normal; S2 abaixo; S3–S4 sinal fraco','16/12–12/01',lk('inpe',9)],
              ['Multimodelo JFM 2027','chuva sem categoria dominante; temperatura acima','JFM 2027',lk('inpe',12)]],
  'Caixas “Med.” e “Anom.” sem área de referência explícita; leituras de mapa e gráfico marcadas com ≈.'),
]
def CATALOG(n_fig, n_cross, n_ind):
    return ('PROVISÓRIA: pedido emergencial da Ambev de redução de vazão no rio Jaguari (Jacareí/SP) até 19/12, com Jaguari perto de 90% do '
            'volume útil (117ª). INPE/INMET: dezembro perto da normal até 17/12 e semana 23–29/12 abaixo da média. '
            f'{n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')

# ===================== VERSÃO 0.2 PROVISÓRIA — CEMADEN recebido =====================
SOURCES = {'ambev': SOURCES['ambev'], 'inpe': SOURCES['inpe'], 'cemaden': ('CEMADEN', 'Apres._CEMADEN_Paraiba_do_Sul-181226_vf.pdf')}
PENDING = 'Apresentação do ONS e das demais instituições, discussão, decisões e encerramento ainda não registrados.'
CEMADEN_SECTION = ('cemaden', 'CEMADEN — chuva observada, previsão de 14 dias, vazões previstas e sazonal', [
 'Na bacia, choveu 141,6 mm de 01 a 17/12 e 552,0 mm desde 01/10, com 18,9 mm só em 17/12 [C, p. 3]. A lâmina indica “116% da MLT”, '
 'que corresponde a 552,0 mm divididos pela climatologia de outubro a dezembro completa (476,0 mm), embora os dados cheguem só a 17/12. '
 'Em dezembro, os 141,6 mm equivalem a 67% da climatologia do mês inteiro (211,3 mm), ou a cerca de 122% da climatologia proporcional '
 'a 17 dias (cálculo desta NT, indicativo) [C, p. 3]. O mapa de 02 a 17/12 mostra anomalia positiva em quase toda a bacia, '
 'mais forte no trecho paulista [C, p. 2].',
 'O GEFS (rodada de 18/12, 00 UTC) prevê cerca de 81 mm na média da bacia em 14 dias (até 01/01), abaixo da climatologia do período '
 '(cerca de 140 mm). O acumulado previsto chega a cerca de 23 mm até 20/12 e 44 mm até 24/12 (leitura aproximada do gráfico) [C, p. 6]. '
 'Na primeira semana (18 a 25/12), a chuva fica entre 30 e 80 mm, com anomalia próxima da normal no alto curso e negativa no médio e '
 'baixo curso. Na segunda semana (26/12 a 01/01), a anomalia é negativa em quase toda a bacia [C, pp. 4–5]. Para 01 a 18/01, o CFS '
 'indica chuva abaixo da média no Sudeste no início de janeiro, enquanto o ECMWF não mostra sinal significativo sobre a bacia [C, p. 7].',
 'O modelo hidrológico MHD (16/12/2026 a 15/01/2027) mostra um pico de vazão natural por volta de 17 a 19/12 em Funil (≈ 800 m³/s), '
 'Santa Cecília (≈ 1.050 m³/s), Paraibuna (≈ 250 m³/s) e Ilha dos Pombos, seguido de recessão até o início de janeiro. Em Santa Cecília, '
 'a mediana cai para cerca de 450 a 500 m³/s e se mantém acima da média climatológica (leitura aproximada dos gráficos) [C, p. 8]. '
 'O painel não inclui Jaguari, onde fica a captação da Ambev.',
 'Para janeiro–março de 2027, os conjuntos C3S, NMME e WMO não mostram sinal claro de chuva sobre a bacia [C, p. 9]. O GloFAS indica '
 'vazões acima do normal (percentis 75–90) em dezembro na bacia e vazões na faixa média em janeiro e fevereiro [C, p. 10]. '
 'A lâmina final traz a data de 15/12/2026, enquanto a capa é de 18/12/2026 [C, pp. 1, 11].'],
 [(2,'Chuva acumulada e anomalia — 02 a 17/12/2026','Bacia destacada na elipse. Como ler: no mapa da direita, azul = chuva acima da média e laranja = abaixo, em mm.'),
  (3,'Evolução mensal da chuva na bacia — desde dezembro de 2024','Barras: chuva mensal; linha: climatologia 2001–2024. Dezembro parcial (até 17/12) com 141,6 mm. O “116% da MLT” usa a climatologia de out–dez completa.'),
  (4,'GEFS — chuva prevista na primeira semana (18 a 25/12)','Acumulado (esquerda) e anomalia (direita). Anomalia próxima da normal no alto curso e negativa no médio e baixo curso.'),
  (5,'GEFS — chuva prevista na segunda semana (26/12 a 01/01)','Anomalia negativa em quase toda a bacia.'),
  (6,'GEFS — chuva acumulada prevista em 14 dias na bacia (rodada de 18/12)','Linha preta: média do conjunto (≈ 81 mm até 01/01); linha azul: climatologia (≈ 140 mm). Linhas pontilhadas: membros do conjunto.'),
  (7,'Tendência para a 3ª e a 4ª semanas — CFS e ECMWF','CFS com chuva abaixo da média no Sudeste no início de janeiro; ECMWF sem sinal significativo na bacia. Como ler: marrom/laranja = abaixo da média; verde = acima; branco = sem sinal.'),
  (8,'MHD — previsão subsazonal de vazão natural, 16/12/2026 a 15/01/2027','Pico por volta de 17–19/12 e recessão até janeiro em Funil, Santa Cecília, Paraibuna e Ilha dos Pombos. Linha verde: observado; azul: mediana prevista; faixas cinza: conjunto ECMWF-S2S.'),
  (9,'Previsão sazonal multimodelo de chuva — JFM 2027 (C3S, NMME, WMO)','Sem sinal claro sobre a bacia. Como ler: verde = tercil acima da normal; marrom/amarelo = abaixo; branco = sem categoria dominante.'),
  (10,'GloFAS — previsão sazonal de vazões naturais (dezembro a fevereiro)','Dezembro acima do normal na bacia (azul-claro: percentis 75–90); janeiro e fevereiro na faixa média (cinza). A intensidade da cor indica a incerteza.')])
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] == 'ambev'] + [INPE_SECTION, CEMADEN_SECTION]

EXEC_TITLE = 'Ambev pede redução emergencial de vazão no rio Jaguari até 19/12; INPE e CEMADEN preveem pouca chuva até o fim de dezembro e vazões em recessão após o pico de meados do mês'
EXEC_PARAS = EXEC_PARAS[:2] + [
 'INPE/INMET e CEMADEN convergem: dezembro, até 17/12, está perto ou acima da normal na bacia (141,6 mm) [C, p. 3; I, p. 4], e as '
 'previsões indicam pouca chuva no período do pedido e no restante do mês. O GEFS prevê cerca de 81 mm em 14 dias, abaixo da '
 'climatologia (≈ 140 mm) [C, p. 6], e o BAM indica a semana de 23 a 29/12 abaixo da média [I, p. 9].',
 'O MHD do CEMADEN mostra um pico de vazão natural por volta de 17 a 19/12, seguido de recessão até janeiro [C, p. 8]. O pico coincide com '
 'o período da avaria na captação (15/12) e reforça a leitura de que a vazão no rio deve cair nos próximos dias. O painel não inclui Jaguari, '
 'e a operação do reservatório depende do ONS, cuja apresentação ainda não foi recebida.',
 'Página provisória: a reunião ainda não aconteceu, e as falas e decisões só entram após o encerramento.']
METRICS = [
 ('Prazo pedido', 'até 19/12', 'Ambev · ofício de 16/12 · vazão pretendida não informada'),
 ('Chuva na bacia · 01–17/12', '141,6 mm', 'CEMADEN · climatologia de dezembro 211,3 mm'),
 ('GEFS · 14 dias', '≈ 81 mm', 'CEMADEN · até 01/01 · climatologia ≈ 140 mm'),
 ('UHE Jaguari · volume útil', '≈ 90%', '117ª · ONS · 06/12 · leitura do gráfico'),
]
PREV = [r for r in PREV if r[2] != 'cemaden'] + [
 ('GEFS · 14 dias', '≈ 181 mm até 22/12, acima da climatologia (~140 mm) [117ª, C]', 'cemaden', 6, '≈ 81 mm até 01/01, abaixo da climatologia (~140 mm)', 'Mudança de sinal: chuva prevista caiu; janelas não coincidem'),
 ('MHD · Santa Cecília', '≈ 600–700 m³/s até 04/01 [117ª, C, p. 13]', 'cemaden', 8, 'pico ≈ 1.050 m³/s em 17–19/12; ≈ 450–500 m³/s no início de janeiro', 'Pico maior que o previsto; recessão mais forte em janeiro'),
 ('Chuva desde 01/10', '—', 'cemaden', 3, '552,0 mm (116% da climatologia out–dez completa)', 'Percentual usa a climatologia do trimestre inteiro'),
]
CROSS = [c for c in CROSS if c[0] != 'Anomalias set–nov: dois registros'] + [
 ('Anomalias set–nov: dois registros', 'INPE: caixas dos mapas +112,4 / +93,0 / +44,9 mm [I, p. 3].', 'INPE: série MERGE da bacia ≈ +112 / +100 / +38 mm [I, p. 5].', 'Divergência documental', 'A caixa de dezembro (141,5 mm) coincide com o valor da bacia do CEMADEN (141,6 mm), o que sugere que as caixas se referem à bacia; confirmar'),
 ('Chuva de dezembro', 'INPE: 141,5 mm, anomalia +27,2 mm (até 17/12) [I, p. 4].', 'CEMADEN: 141,6 mm (01–17/12); climatologia do mês 211,3 mm [C, p. 3].', 'Convergência', 'Mesmo acumulado nas duas fontes'),
 ('Base do “116% da MLT”', 'CEMADEN: 552,0 mm de 01/10 a 17/12 [C, p. 3].', 'Climatologia out–dez completa: 476,0 mm [C, p. 3].', 'Divergência documental', 'Percentual compara 78 dias com os 92 dias do trimestre; confirmar a base com o CEMADEN'),
 ('Chuva prevista até o fim de dezembro', 'INPE: BAM com 23–29/12 abaixo da média [I, p. 9].', 'CEMADEN: GEFS ≈ 81 mm em 14 dias, abaixo da climatologia; 2ª semana negativa [C, pp. 5–6].', 'Convergência', 'Fim de dezembro mais seco que o normal'),
 ('Vazões após a avaria', 'Ambev: avaria em 15/12 atribuída às oscilações do rio [ofício].', 'CEMADEN: pico de vazão natural por volta de 17–19/12, seguido de recessão [C, p. 8].', 'Complementar', 'Vazões tendem a cair nos próximos dias; MHD não inclui Jaguari'),
 ('Tendência para janeiro', 'CFS: abaixo da média no Sudeste no início de janeiro [C, p. 7].', 'ECMWF: sem sinal significativo na bacia [C, p. 7].', 'Atenção operacional', 'Modelos divergem'),
 ('Datas da apresentação', 'CEMADEN: capa de 18/12/2026 [C, p. 1].', 'CEMADEN: lâmina final de 15/12/2026 [C, p. 11].', 'Divergência documental', 'Provável reaproveitamento da lâmina; sem efeito nos dados'),
]
IND = IND + [
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação acumulada','141,6','mm','2026-12-17','01 a 17/12','observado','cemaden',3,'Climatologia de dezembro 211,3 mm'),
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação acumulada','552,0','mm','2026-12-17','01/10 a 17/12','observado','cemaden',3,'Climatologia out–dez completa 476,0 mm'),
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação diária','18,9','mm','2026-12-17','Diário','observado','cemaden',3,''),
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação desde 01/10 em % da climatologia','116','% MLT','2026-12-17','01/10 a 17/12','observado','cemaden',3,'Base: climatologia out–dez completa (476,0 mm)'),
 ('CEMADEN','Bacia do Paraíba do Sul','Climatologia de dezembro','211,3','mm','2026-12','2001–2024','historico','cemaden',3,''),
 ('CEMADEN','Bacia do Paraíba do Sul','Chuva prevista GEFS (média do conjunto)','≈ 81','mm','2026-12-18','18/12 a 01/01','previsao','cemaden',6,'Climatologia ≈ 140 mm; leitura aproximada'),
 ('CEMADEN','Bacia do Paraíba do Sul','Chuva prevista GEFS até 20/12','≈ 23','mm','2026-12-18','18 a 20/12','previsao','cemaden',6,'Leitura aproximada do gráfico'),
 ('CEMADEN','UHE Santa Cecília','Vazão natural mediana prevista — pico (MHD)','≈ 1.050','m³/s','2026-12-16','17 a 19/12','previsao','cemaden',8,'Leitura aproximada do gráfico'),
 ('CEMADEN','UHE Santa Cecília','Vazão natural mediana prevista — início de janeiro (MHD)','450 a 500','m³/s','2026-12-16','01 a 15/01','previsao','cemaden',8,'Leitura aproximada; acima da média climatológica'),
 ('CEMADEN','UHE Funil','Vazão natural mediana prevista — pico (MHD)','≈ 800','m³/s','2026-12-16','17 a 19/12','previsao','cemaden',8,'Leitura aproximada do gráfico'),
 ('CEMADEN','UHE Paraibuna','Vazão natural mediana prevista — pico (MHD)','≈ 250','m³/s','2026-12-16','17 a 19/12','previsao','cemaden',8,'Leitura aproximada do gráfico'),
 ('CEMADEN','Bacia do Paraíba do Sul','Categoria de vazão GloFAS — dezembro','acima (percentis 75–90)','categoria','2026-12','Dezembro','previsao','cemaden',10,''),
 ('CEMADEN','Bacia do Paraíba do Sul','Categoria de vazão GloFAS — janeiro e fevereiro','média (percentis 25–75)','categoria','2027-01','Jan–fev','previsao','cemaden',10,''),
]
ANNEX = ANNEX + [
 ('CEMADEN — chuva e vazões', ['Item','Valor','Período','Fonte'],
  lambda lk: [['Chuva na bacia','141,6 mm (clim. dezembro 211,3 mm)','01–17/12',lk('cemaden',3)],
              ['Chuva desde 01/10','552,0 mm · “116% da MLT” (base out–dez completa, 476,0 mm)','01/10–17/12',lk('cemaden',3)],
              ['GEFS 14 dias','≈ 81 mm (clim. ≈ 140 mm)','18/12–01/01',lk('cemaden',6)],
              ['MHD Santa Cecília','pico ≈ 1.050 m³/s; ≈ 450–500 m³/s em janeiro','16/12–15/01',lk('cemaden',8)],
              ['GloFAS','dez acima; jan–fev média','dez–fev',lk('cemaden',10)]],
  'Leituras de gráfico marcadas com ≈. Rateios desta NT não entram no CSV como dado da fonte.'),
]
def CATALOG(n_fig, n_cross, n_ind):
    return ('PROVISÓRIA: pedido emergencial da Ambev de redução de vazão no rio Jaguari (Jacareí/SP) até 19/12. INPE/INMET e CEMADEN: '
            '141,6 mm na bacia até 17/12, GEFS com ≈ 81 mm em 14 dias (abaixo da climatologia) e vazões em recessão após o pico de meados de dezembro. '
            f'{n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')

# ===================== SP Águas (participação confirmada; aguardando material) =====================
INI['spaguas'] = 'SP'; NAVL['spaguas'] = 'SP Águas'
SPAGUAS_PLAN = ('spaguas', 'SP Águas — outorga e usos no rio Jaguari (trecho paulista)', [
 'A preencher com o material ou as falas aprovadas da SP Águas (antigo DAEE): outorga da captação da Ambev no rio Jaguari '
 '(vazão outorgada e ponto), outros usuários no trecho a jusante da UHE Jaguari, posição do órgão gestor sobre a redução '
 'temporária e anuência prevista no art. 1º, §2º, e no art. 4º da Res. Conjunta 1.382/2015.'])
# Para ativar quando chegar o PDF: SOURCES['spaguas'] = ('SP Águas', '<arquivo>.pdf') e
# SECTIONS.insert(1, SPAGUAS_PLAN + ([(página, título, legenda), ...],)). Falas só com OK.

# ===================== VERSÃO 0.3 PROVISÓRIA — boletim ANA (situação em 17/12) =====================
SOURCES = {'ambev': SOURCES['ambev'], 'ana': ('ANA — Acompanhamento do Sistema Hidráulico Paraíba do Sul (boletim de 18/12/2026)', 'boletim_ANA_PBS_18-12-2026.png'),
           'inpe': SOURCES['inpe'], 'cemaden': SOURCES['cemaden']}
ANA_SECTION = ('ana', 'ANA — situação do Sistema Hidráulico Paraíba do Sul em 17/12', [
 'O boletim da ANA de 18/12 (situação em 17/12) mostra o reservatório equivalente em 70,06% do volume útil (2.962,76 hm³), contra 65,49% '
 'em 06/12 registrados na 117ª [A, p. 1; 117ª, O, p. 5].',
 'Jaguari está em 98,27% do volume útil, com afluência de 97 m³/s e defluência de 8 m³/s, e a transposição para o Sistema Cantareira '
 '(PBS/SC) está em 0,00 m³/s [A, p. 1]. Com o volume útil de 792 hm³ informado nos boletins mensais da ANA, restam cerca de 13,7 hm³ '
 'até 100%. Com saldo de 89 m³/s (afluência menos defluência), esse espaço se esgota em cerca de 1,8 dia, ou seja, por volta de 19/12, '
 'se a afluência se mantiver (cálculo desta NT, indicativo). Reduzir a defluência para a mínima de 4 m³/s acrescentaria só '
 '0,35 hm³ por dia ao armazenamento e anteciparia o enchimento. A partir daí, a vazão a jusante passaria a depender do vertimento, '
 'sem controle fino.',
 'Nos demais reservatórios, em 17/12: Paraibuna com 60,55% (afluência 292 m³/s, defluência 33 m³/s), Santa Branca com 78,67% (70 e 32 m³/s) '
 'e Funil com 70,16% (508 e 160 m³/s). Santa Cecília liberava 993 m³/s para jusante, com 119 m³/s bombeados; Pereira Passos, 202 m³/s; '
 'e Ilha dos Pombos, 1.557 m³/s [A, p. 1].',
 'A vazão natural média de dezembro, até a data do boletim, está muito acima da MLT em todos os aproveitamentos: Paraibuna 156 m³/s (195%), '
 'Santa Branca 176 m³/s (192%), Jaguari 68 m³/s (206%), Funil 572 m³/s (212%) e Santa Cecília 834 m³/s (327%) [A, p. 1]. Na 117ª, '
 'o parcial de Santa Cecília até 08/12 era de 236% [117ª, O, p. 3]. O boletim informa que os dados consistidos estão sujeitos a revisão.'],
 [(1,'Acompanhamento do Sistema Hidráulico Paraíba do Sul — situação em 17/12/2026','Esquema da ANA com volume útil (verde, %), afluência (azul, m³/s) e defluência (vermelho, m³/s) por aproveitamento. Jaguari em 98,27% com defluência de 8 m³/s; transposição PBS/SC em 0,00. Como ler: triângulo = usina com reservatório; círculo = usina a fio d’água; quadrado = usina de bombeamento.')])
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] == 'ambev'] + [ANA_SECTION, INPE_SECTION, CEMADEN_SECTION]

EXEC_TITLE = 'Jaguari está em 98,27% do volume útil e deve encher por volta de 19/12; reduzir a defluência a pedido da Ambev anteciparia o vertimento, num cenário de pouca chuva prevista até o fim de dezembro'
EXEC_PARAS = [
 'A 2ª Reunião Extraordinária em 2026 do GAOPS (18/12/2026) foi convocada para avaliar o pedido emergencial da Ambev (Cervejaria do Vale, '
 'Jacareí/SP) de redução da vazão no rio Jaguari até 19/12. A balsa flutuante da captação foi danificada em 15/12, com risco de parada geral '
 'da cervejaria [ofício da Ambev].',
 'O boletim da ANA (situação em 17/12) mostra Jaguari em 98,27% do volume útil, com afluência de 97 m³/s, defluência de 8 m³/s e transposição '
 'para o Cantareira em zero [A, p. 1]. Nesse ritmo, o reservatório chega a 100% em cerca de 1,8 dia, por volta de 19/12 (cálculo desta NT, '
 'indicativo, com volume útil de 792 hm³). Reduzir a defluência para a mínima de 4 m³/s anteciparia esse momento, e a partir daí a vazão '
 'no trecho da captação dependeria do vertimento. Esse é o principal ponto de atenção para o pedido.',
 'INPE/INMET e CEMADEN convergem para pouca chuva até o fim de dezembro: o GEFS prevê cerca de 81 mm em 14 dias, abaixo da climatologia '
 '(≈ 140 mm) [C, p. 6], e o BAM indica a semana de 23 a 29/12 abaixo da média [I, p. 9]. O MHD mostra recessão das vazões após o pico de '
 'meados de dezembro [C, p. 8]. A queda da afluência a Jaguari daria algum fôlego, mas não altera o fato de o reservatório estar praticamente cheio.',
 'O armazenamento equivalente subiu para 70,06% em 17/12 [A, p. 1], e a vazão natural de dezembro em Santa Cecília está em 327% da MLT.',
 'Página provisória: a reunião está em andamento, e as falas e decisões só entram após o seu encerramento e aprovação.']
METRICS = [
 ('UHE Jaguari · volume útil', '98,27%', 'ANA · 17/12 · afluência 97 / defluência 8 m³/s'),
 ('Jaguari · tempo até 100%', '≈ 1,8 dia', 'Cálculo desta NT, indicativo · mantida a afluência de 17/12'),
 ('Armazenamento equivalente', '70,06%', 'ANA · 17/12 · 65,49% em 06/12 (117ª)'),
 ('GEFS · 14 dias', '≈ 81 mm', 'CEMADEN · até 01/01 · climatologia ≈ 140 mm'),
]
PREV = [r for r in PREV if r[2] not in ('ons',)] + [
 ('Armazenamento equivalente', '65,49% (06/12) [117ª, O, p. 5]', 'ana', 1, '70,06% (17/12)', 'Alta de 4,6 pontos em 11 dias'),
 ('Jaguari · volume útil', '≈ 90% (06/12) [117ª, O, p. 11]', 'ana', 1, '98,27% (17/12)', 'Praticamente cheio'),
 ('Jaguari · afluência / defluência', 'defluência ≈ 4–6 m³/s [117ª, O, p. 11]', 'ana', 1, '97 / 8 m³/s (17/12)', 'Saldo de 89 m³/s'),
 ('Paraibuna · volume útil', '≈ 55% (06/12) [117ª, O, p. 9]', 'ana', 1, '60,55% (17/12)', 'Em alta'),
 ('Santa Branca · volume útil', '≈ 69% (06/12) [117ª, O, p. 10]', 'ana', 1, '78,67% (17/12)', 'Em alta'),
 ('Funil · volume útil', '75–80%, volume de espera ~79% [117ª, O, p. 12]', 'ana', 1, '70,16% (17/12); defluência 160 m³/s', 'Abaixo do volume de espera'),
 ('Santa Cecília · vazão natural de dezembro', '236% MLT (até 08/12) [117ª, O, p. 3]', 'ana', 1, '834 m³/s · 327% MLT', 'Dezembro ainda mais úmido que o parcial da 117ª'),
]
CROSS = [c for c in CROSS if not c[0].startswith('Jaguari')] + [
 ('Jaguari: redução × mínima', 'Ambev: pede vazão reduzida no rio Jaguari até 19/12 [ofício].', 'ANA: defluência de 8 m³/s em 17/12; mínima de 4 m³/s (Res. Conjunta 1.382/2015) [A, p. 1].', 'Atenção operacional', 'Margem de redução de no máximo 4 m³/s'),
 ('Jaguari: espaço para reter', 'ANA: 98,27% do volume útil; afluência 97 m³/s [A, p. 1].', 'Cálculo desta NT: ≈ 13,7 hm³ livres, que se esgotam em ≈ 1,8 dia com saldo de 89 m³/s.', 'Atenção operacional', 'Risco de vertimento por volta de 19/12; reduzir a defluência antecipa o vertimento'),
 ('Transposição Jaguari–Atibainha', 'ANA: transposição PBS/SC em 0,00 m³/s em 17/12 [A, p. 1].', '117ª: até 5,13 m³/s considerado na curva de 2027 [117ª, O, p. 21].', 'Complementar', 'Bombear para o Cantareira poderia aliviar Jaguari; a confirmar com SABESP e ONS'),
 ('Vazão natural de dezembro', 'ANA: Santa Cecília 327% MLT; Jaguari 206% MLT [A, p. 1].', 'CEMADEN: chuva de 141,6 mm até 17/12 [C, p. 3].', 'Convergência', 'Dezembro muito úmido em vazão'),
]
IND = IND + [
 ('ANA','Reservatório equivalente','Volume útil','70,06','%','2026-12-17','Diário','observado','ana',1,'2.962,76 hm³'),
 ('ANA','UHE Jaguari','Volume útil','98,27','%','2026-12-17','Diário','observado','ana',1,''),
 ('ANA','UHE Jaguari','Vazão afluente','97','m³/s','2026-12-17','Diário','observado','ana',1,''),
 ('ANA','UHE Jaguari','Vazão defluente','8','m³/s','2026-12-17','Diário','observado','ana',1,'Mínima de 4 m³/s (Res. Conjunta 1.382/2015)'),
 ('ANA','Transposição PBS/SC (Jaguari–Atibainha)','Vazão transposta','0,00','m³/s','2026-12-17','Diário','observado','ana',1,''),
 ('ANA','UHE Paraibuna','Volume útil','60,55','%','2026-12-17','Diário','observado','ana',1,'Afluência 292; defluência 33 m³/s'),
 ('ANA','UHE Santa Branca','Volume útil','78,67','%','2026-12-17','Diário','observado','ana',1,'Afluência 70; defluência 32 m³/s'),
 ('ANA','UHE Funil','Volume útil','70,16','%','2026-12-17','Diário','observado','ana',1,'Afluência 508; defluência 160 m³/s'),
 ('ANA','UHE Santa Cecília','Vazão defluente para jusante','993','m³/s','2026-12-17','Diário','observado','ana',1,'Bombeamento 119 m³/s'),
 ('ANA','UHE Pereira Passos','Vazão defluente','202','m³/s','2026-12-17','Diário','observado','ana',1,''),
 ('ANA','UHE Ilha dos Pombos','Vazão defluente','1.557','m³/s','2026-12-17','Diário','observado','ana',1,'Afluência 1.408 m³/s'),
 ('ANA','UHE Lajes','Volume útil','84,70','%','2026-12-17','Diário','observado','ana',1,'Defluência 56 m³/s'),
 ('ANA','UHE Paraibuna','Vazão natural média de dezembro','195','% MLT','2026-12-17','Dezembro parcial','observado','ana',1,'156 m³/s'),
 ('ANA','UHE Santa Branca','Vazão natural média de dezembro','192','% MLT','2026-12-17','Dezembro parcial','observado','ana',1,'176 m³/s'),
 ('ANA','UHE Jaguari','Vazão natural média de dezembro','206','% MLT','2026-12-17','Dezembro parcial','observado','ana',1,'68 m³/s'),
 ('ANA','UHE Funil','Vazão natural média de dezembro','212','% MLT','2026-12-17','Dezembro parcial','observado','ana',1,'572 m³/s'),
 ('ANA','UHE Santa Cecília','Vazão natural média de dezembro','327','% MLT','2026-12-17','Dezembro parcial','observado','ana',1,'834 m³/s'),
]
ANNEX = [a for a in ANNEX if not a[0].startswith('Referências da 117ª')] + [
 ('Reservatórios em 17/12/2026 — boletim ANA', ['Aproveitamento','Volume útil','Afluência (m³/s)','Defluência (m³/s)','117ª (06/12)','Fonte'],
  lambda lk: [['Jaguari','<strong>98,27%</strong>','97','8','≈ 90%',lk('ana',1)],['Paraibuna','60,55%','292','33','≈ 55%',lk('ana',1)],
              ['Santa Branca','78,67%','70','32','≈ 69%',lk('ana',1)],['Funil','70,16%','508','160','75–80%',lk('ana',1)],
              ['Equivalente','<strong>70,06%</strong> (2.962,76 hm³)','—','—','65,49%',lk('ana',1)],['Transposição PBS/SC','—','—','0,00','—',lk('ana',1)]],
  'Tempo até 100% em Jaguari (≈ 1,8 dia) é cálculo desta NT, indicativo, com volume útil de 792 hm³ (boletins mensais da ANA) e afluência constante.'),
]
def CATALOG(n_fig, n_cross, n_ind):
    return ('PROVISÓRIA: pedido emergencial da Ambev de redução de vazão no rio Jaguari até 19/12. ANA: Jaguari em 98,27% do volume útil '
            '(afluência 97, defluência 8 m³/s) e equivalente em 70,06% em 17/12. INPE/INMET e CEMADEN: pouca chuva até o fim de dezembro. '
            f'{n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')
FOLLOW = FOLLOW + [('ONS / Axia Energia · Jaguari', 'Informar a afluência prevista e a data estimada de enchimento de Jaguari (98,27% em 17/12), a regra de vertimento e se a transposição para o Cantareira (0,00 m³/s em 17/12) pode ser usada para aliviar o reservatório durante o reparo.')]

# ===================== VERSÃO 0.4 PROVISÓRIA — só dados e pontos de atenção; quem decide =====================
# Orientação do usuário: a NT não apresenta manobra (transposição, redução etc.) como solução ou recomendação;
# registra os dados e o risco de vertimento como ponto de atenção. A decisão é da ANA, por regulação.
REGULACAO = ('A decisão sobre o pedido cabe à ANA, por regulação, construída em acordo no âmbito do GAOPS e dentro dos limites '
             'da Política Nacional de Recursos Hídricos (Lei nº 9.433/1997) e das regras de operação do sistema '
             '(Res. Conjunta ANA/DAEE/IGAM/INEA nº 1.382/2015). Esta NT registra dados e pontos de atenção e não recomenda manobras.')
ANA_SECTION = (ANA_SECTION[0], ANA_SECTION[1], [
 ANA_SECTION[2][0],
 'Jaguari está em 98,27% do volume útil, com afluência de 97 m³/s e defluência de 8 m³/s; a transposição para o Sistema Cantareira '
 '(PBS/SC) registra 0,00 m³/s [A, p. 1]. Com o volume útil de 792 hm³ informado nos boletins mensais da ANA, restam cerca de 13,7 hm³ '
 'até 100%. Com saldo de 89 m³/s (afluência menos defluência), esse espaço se esgota em cerca de 1,8 dia, ou seja, por volta de 19/12, '
 'se a afluência se mantiver (cálculo desta NT, indicativo). O risco de vertimento em Jaguari dentro do prazo pedido pela Ambev é '
 'um ponto de atenção.',
 ] + ANA_SECTION[2][2:], ANA_SECTION[3])
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] == 'ambev'] + [ANA_SECTION, INPE_SECTION, CEMADEN_SECTION]

EXEC_TITLE = 'Ambev pede redução emergencial de vazão no rio Jaguari até 19/12; Jaguari está em 98,27% do volume útil, com risco de vertimento por volta de 19/12, e a previsão é de pouca chuva até o fim de dezembro'
EXEC_PARAS = [
 EXEC_PARAS[0],
 'O boletim da ANA (situação em 17/12) mostra Jaguari em 98,27% do volume útil, com afluência de 97 m³/s e defluência de 8 m³/s, '
 'e a transposição para o Cantareira em 0,00 m³/s [A, p. 1]. Nesse ritmo, o reservatório chega a 100% em cerca de 1,8 dia, por volta '
 'de 19/12 (cálculo desta NT, indicativo, com volume útil de 792 hm³). O risco de vertimento dentro do prazo pedido é o principal ponto de atenção.',
 'INPE/INMET e CEMADEN convergem para pouca chuva até o fim de dezembro: o GEFS prevê cerca de 81 mm em 14 dias, abaixo da climatologia '
 '(≈ 140 mm) [C, p. 6], e o BAM indica a semana de 23 a 29/12 abaixo da média [I, p. 9]. O MHD mostra recessão das vazões após o pico de '
 'meados de dezembro [C, p. 8].',
 'O armazenamento equivalente subiu para 70,06% em 17/12 [A, p. 1], e a vazão natural de dezembro em Santa Cecília está em 327% da MLT.',
 REGULACAO,
 'Página provisória: a reunião está em andamento, e as falas e decisões só entram após o seu encerramento e aprovação.']
CROSS_PARAS = ['Confronto dos dados recebidos até agora com o pedido da Ambev e com a 117ª. As leituras registram dados e pontos de '
               'atenção, sem recomendar manobras. ' + REGULACAO.split(' Esta NT')[0]]
_neutro = {
 'Jaguari: redução × mínima': 'Defluência de 17/12 está 4 m³/s acima da mínima',
 'Jaguari: espaço para reter': 'Ponto de atenção: risco de vertimento por volta de 19/12',
}
CROSS = [(t, a, b, k, _neutro.get(t, l)) for t, a, b, k, l in CROSS if not t.startswith('Transposição')] + [
 ('Transposição PBS/SC (Jaguari–Atibainha)', 'ANA: 0,00 m³/s em 17/12 [A, p. 1].', '117ª: até 5,13 m³/s considerado na curva de 2027 [117ª, O, p. 21].', 'Referência', 'Registro do dado'),
]
FOLLOW = [
 ('Ambev', 'Informar a vazão compatível com o reparo, o cronograma da contenção e o aviso de retorno à operação normal.'),
 ('ONS / Axia Energia · Jaguari', 'Informar a afluência prevista, a data estimada de enchimento de Jaguari (98,27% em 17/12) e a condição de vertimento.'),
 ('ANA', REGULACAO.split(' Esta NT')[0]),
]

# ===================== VERSÃO 1.0 FINAL — folha de condução da UHE Jaguari (apresentada na reunião) e desfecho =====================
# Folha de condução apresentada na própria reunião extraordinária (18/12, dados até 14h). Desfecho informado pela supervisão
# em 22/12/2026: Jaguari verteu. Sem data/hora de início nem vazão vertida informadas: registrar sem inventar.
LEAD = 'Nota Técnica — Paraíba do Sul'
SOURCES = {'ambev': SOURCES['ambev'], 'folha': ('ANA — Folha de condução da UHE Jaguari, 18/12/2026, 15h (tendência calculada pela CORSH)', 'Folha_de_conducao_Jaguari_2026-12-18.pdf'),
           'ana': SOURCES['ana'], 'inpe': SOURCES['inpe'], 'cemaden': SOURCES['cemaden']}
INI['folha'] = 'F'; NAVL['folha'] = 'Folha de condução'
PENDING = ('A folha de condução da UHE Jaguari, apresentada na reunião, foi incorporada. O ONS, a SP Águas e a Ambev não enviaram material '
           'em separado. Falas individuais do encerramento não foram transcritas; a decisão sobre o pedido cabe à ANA, por regulação.')
DESFECHO = ('Registro posterior (22/12/2026): a UHE Jaguari verteu, como indicava a folha de condução. A informação foi repassada pela '
            'supervisão desta NT; a data e a hora do início do vertimento e a vazão vertida não foram informadas e devem ser confirmadas '
            'nos dados do ONS.')
FOLHA_SECTION = ('folha', 'Folha de condução da UHE Jaguari — faltavam 16 cm para verter (18/12, 14h)', [
 'A folha apresentada na reunião mostra o reservatório de Jaguari no nível 622,84 m às 14h de 18/12, com 98,89% do volume útil, '
 'a 16 cm da soleira do vertedouro (623,00 m). No ritmo das últimas 24 horas, cerca de 13 cm por dia, o nível chegaria à soleira '
 'no sábado, 19/12, por volta das 19h. A tendência foi calculada pela CORSH por extrapolação simples, com afluência média de 24 horas '
 'constante de 92,5 m³/s; não é previsão hidrológica, e chuva na cabeceira poderia antecipar a data [F, p. 1].',
 'A folha registra pouca margem de manobra. Voltar a defluência a 27 m³/s adiaria a chegada à soleira em cerca de 8 horas e, com a '
 'afluência daquele momento, não evitaria o vertimento. Uma das válvulas só pode operar em 4 m³/s, por dano mecânico, e a outra está '
 'indisponível; só a turbina regula a vazão. Acima de 623,00 m o vertimento é livre, e a vazão deixa de poder ser reduzida a pedido [F, p. 1].',
 'O gráfico de defluência mostra a vazão estável entre 26 e 27 m³/s de 10/12 até a noite de 15/12, quando foi reduzida a pedido da Ambev '
 'para valores perto da mínima de 4 m³/s, com uma subida breve em 17/12 (leitura aproximada do gráfico). O prazo pedido pela Ambev para '
 'a vazão reduzida, 19/12, coincidia com a data estimada de chegada à soleira [F, p. 1].',
 'A folha cita um caso anterior em sentido inverso: em novembro de 2024, com nível baixo, a defluência mínima subiu para 6 m³/s até 04/12, '
 'e o agente pediu que a empresa mudasse o ponto de captação. As fontes da folha são a base horária de Dados Abertos do ONS (operativa, '
 'não consistida), consultada em 18/12/2026, as FSAR-H 11688-2026, 11137-2026, 5167-2023, 7115-2024 e 7154-2024 e a carta da Ambev de 16/12/2026 [F, p. 1].',
 DESFECHO],
 [(1, 'UHE Jaguari: faltam 16 cm para verter — nível e defluência, 08 a 18/12/2026', 'Folha de condução apresentada na reunião (dados até 14h de 18/12). Acima: nível do reservatório, soleira do vertedouro em 623,00 m e tendência das últimas 24 h até cerca de 19h de 19/12. Abaixo: defluência, com a redução a pedido da Ambev na noite de 15/12 e a mínima de 4 m³/s. A tendência é extrapolação simples, não previsão hidrológica.')])
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] == 'ambev'] + [FOLHA_SECTION, ANA_SECTION, INPE_SECTION, CEMADEN_SECTION]

EXEC_TITLE = 'Jaguari verteu, como indicava a folha de condução apresentada na reunião: o reservatório estava a 16 cm da soleira em 18/12, e a margem para manter a vazão reduzida pedida pela Ambev se esgotava em 19/12'
EXEC_PARAS = [
 EXEC_PARAS[0],
 'A folha de condução apresentada na reunião mostrou Jaguari em 622,84 m às 14h de 18/12, com 98,89% do volume útil, a 16 cm da soleira '
 'do vertedouro (623,00 m). No ritmo das 24 horas anteriores, o nível chegaria à soleira por volta das 19h de 19/12, o mesmo dia em que '
 'terminava o prazo pedido pela Ambev [F, p. 1]. O cálculo desta NT a partir do boletim de 17/12 (98,27%) já indicava enchimento por volta de 19/12 [A, p. 1].',
 'A margem de manobra era pequena: voltar a 27 m³/s adiaria a chegada à soleira em cerca de 8 horas, sem evitar o vertimento; uma válvula '
 'está limitada a 4 m³/s e a outra indisponível, de modo que só a turbina regula a vazão; e acima de 623,00 m o vertimento é livre, sem '
 'possibilidade de redução a pedido [F, p. 1].',
 'INPE/INMET e CEMADEN previam pouca chuva até o fim de dezembro (GEFS ≈ 81 mm em 14 dias, abaixo da climatologia de ≈ 140 mm) [C, p. 6; I, p. 9], '
 'mas a afluência a Jaguari ainda estava em cerca de 92,5 m³/s na média de 24 horas [F, p. 1], e o armazenamento equivalente subia (70,06% em 17/12) [A, p. 1].',
 DESFECHO,
 REGULACAO]
METRICS = [
 ('Jaguari · nível (18/12, 14h)', '622,84 m', 'Folha de condução · soleira 623,00 m · faltavam 16 cm'),
 ('Jaguari · volume útil', '98,89%', 'Folha de condução · 18/12, 14h · 98,27% em 17/12 (ANA)'),
 ('Chegada estimada à soleira', '19/12, ≈ 19h', 'Extrapolação da CORSH · afluência média 92,5 m³/s'),
 ('Desfecho', 'verteu', 'Informado em 22/12/2026 · início e vazão a confirmar com o ONS'),
]
PREV = [r for r in PREV if not r[0].startswith('Jaguari · volume')] + [
 ('Jaguari · volume útil', '≈ 90% (06/12) [117ª, O, p. 11]', 'folha', 1, '98,89% (18/12, 14h); 98,27% em 17/12', 'Praticamente cheio; vertimento confirmado depois'),
]
CROSS_PARAS = ['Confronto dos dados apresentados com o pedido da Ambev, com a 117ª e com o desfecho informado em 22/12. As leituras registram '
               'dados e pontos de atenção, sem recomendar manobras. ' + REGULACAO.split(' Esta NT')[0]]
CROSS = [(t, a, b, k, l) for t, a, b, k, l in CROSS if t not in ('Jaguari: espaço para reter',)] + [
 ('Jaguari: data do enchimento', 'Cálculo desta NT (boletim de 17/12): ≈ 1,8 dia, por volta de 19/12 [A, p. 1].',
  'Folha de condução: soleira por volta das 19h de 19/12, com afluência média de 92,5 m³/s [F, p. 1].', 'Convergência', 'Duas estimativas independentes apontavam o mesmo dia'),
 ('Previsto × ocorrido', 'Folha de condução: vertimento não evitável com a afluência de 18/12 [F, p. 1].',
  'Registro de 22/12/2026: Jaguari verteu (informado pela supervisão; início e vazão a confirmar).', 'Convergência', 'Desfecho confirmou a leitura da reunião'),
 ('Prazo da Ambev × soleira', 'Ambev: vazão reduzida a princípio até 19/12 [ofício].',
  'Folha: chegada à soleira por volta das 19h de 19/12; acima de 623,00 m não há redução a pedido [F, p. 1].', 'Atenção operacional', 'O prazo pedido coincidia com o limite físico da redução'),
 ('Capacidade de regulação', 'Folha: uma válvula limitada a 4 m³/s e outra indisponível; só a turbina regula [F, p. 1].',
  'Res. Conjunta 1.382/2015: mínima de 4 m³/s em Jaguari.', 'Atenção operacional', 'Restrição de equipamento reduzia as opções de operação'),
 ('Chuva prevista × afluência', 'INPE/CEMADEN: pouca chuva até o fim de dezembro [I, p. 9; C, p. 6].',
  'Folha: afluência média de 24 h ainda em 92,5 m³/s em 18/12 [F, p. 1].', 'Diferença de escala', 'A recessão prevista não chegou a tempo de evitar o enchimento'),
]
CROSS = [c for c in CROSS if c[4] != 'A confirmar na reunião' and '(a apresentar)' not in c[1] + c[2]]
FOLLOW = [
 ('ONS / Axia Energia · Jaguari', 'Informar a data e a hora do início do vertimento, a vazão vertida máxima e a duração, para registro no acompanhamento da Sala.'),
 ('Ambev', 'Informar a situação da captação após o vertimento e a conclusão do reparo da balsa.'),
 ('Axia Energia', 'Informar o prazo de reparo da válvula limitada a 4 m³/s e da válvula indisponível de Jaguari.'),
 ('ANA', REGULACAO.split(' Esta NT')[0]),
]
IND = IND + [
 ('ANA (folha de condução)','UHE Jaguari','Nível do reservatório','622,84','m','2026-12-18','14h','observado','folha',1,'Base horária ONS, operativa, não consistida'),
 ('ANA (folha de condução)','UHE Jaguari','Volume útil','98,89','%','2026-12-18','14h','observado','folha',1,''),
 ('ANA (folha de condução)','UHE Jaguari','Cota da soleira do vertedouro','623,00','m','2026-12-18','Fixo','cadastro','folha',1,'Acima dessa cota o vertimento é livre'),
 ('ANA (folha de condução)','UHE Jaguari','Distância até a soleira','16','cm','2026-12-18','14h','observado','folha',1,''),
 ('ANA (folha de condução)','UHE Jaguari','Ritmo de subida do nível','13','cm/dia','2026-12-18','Últimas 24 h','observado','folha',1,''),
 ('ANA (folha de condução)','UHE Jaguari','Afluência média','92,5','m³/s','2026-12-18','Últimas 24 h','observado','folha',1,'Mantida constante na extrapolação'),
 ('ANA (folha de condução)','UHE Jaguari','Chegada estimada à soleira','19/12/2026, ≈ 19h','data','2026-12-18','Extrapolação','simulacao','folha',1,'Cálculo da CORSH; não é previsão hidrológica'),
 ('ANA (folha de condução)','UHE Jaguari','Adiamento com defluência de 27 m³/s','≈ 8','h','2026-12-18','Extrapolação','simulacao','folha',1,'Não evitaria o vertimento'),
 ('ANA (folha de condução)','UHE Jaguari','Defluência antes da redução','26 a 27','m³/s','2026-12-15','10 a 15/12','observado','folha',1,'Reduzida na noite de 15/12 a pedido da Ambev'),
 ('ANA (folha de condução)','UHE Jaguari','Vazão máxima de uma das válvulas','4','m³/s','2026-12-18','Restrição','restricao','folha',1,'Dano mecânico; a outra válvula está indisponível'),
 ('ANA (folha de condução)','UHE Jaguari','Defluência mínima no caso de nov/2024','6','m³/s','2024-12-04','Nov–dez/2024','historico','folha',1,'Nível baixo; pedido de mudança do ponto de captação'),
 ('Supervisão da NT','UHE Jaguari','Vertimento','ocorreu','evento','2026-12-22','Informado em 22/12','observado','folha',1,'Início e vazão vertida não informados; confirmar com o ONS'),
]
ANNEX = ANNEX + [
 ('UHE Jaguari — folha de condução (18/12/2026, 14h) e desfecho', ['Item','Valor','Fonte'],
  lambda lk: [['Nível do reservatório','622,84 m',lk('folha',1)],['Volume útil','98,89%',lk('folha',1)],
              ['Soleira do vertedouro','623,00 m (faltavam 16 cm)',lk('folha',1)],['Ritmo de subida','≈ 13 cm/dia (últimas 24 h)',lk('folha',1)],
              ['Afluência média de 24 h','92,5 m³/s',lk('folha',1)],['Chegada estimada à soleira','19/12, ≈ 19h (extrapolação)',lk('folha',1)],
              ['Defluência de 27 m³/s','adiaria ≈ 8 h; não evitaria o vertimento',lk('folha',1)],
              ['Válvulas','uma limitada a 4 m³/s; outra indisponível',lk('folha',1)],
              ['Desfecho','vertimento informado em 22/12/2026','supervisão da NT']],
  'Tendência e efeito da turbina calculados pela CORSH por extrapolação simples; não é previsão hidrológica. Início e vazão do vertimento a confirmar com o ONS.'),
]
def CATALOG(n_fig, n_cross, n_ind):
    return ('NT final: Jaguari estava a 16 cm da soleira (98,89% do volume útil) em 18/12, com vertimento estimado para 19/12 — o fim do prazo '
            'de vazão reduzida pedido pela Ambev. O vertimento foi confirmado depois. Equivalente em 70,06% (17/12) e pouca chuva prevista até o fim de dezembro. '
            f'{n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')

# ===================== VERSÃO 1.1 — registros posteriores ponderados e reservatório homônimo =====================
# Notas repassadas pelo usuário em 23/12 (texto de buscador com links de agregador e redes sociais). Ponderação:
# - represasbrasil.com.br (agregador) não abriu na verificação; Instagram/Facebook não são fonte oficial.
# - Portal dos Mananciais (Sabesp) e SAR/ANA não exibiram os valores na verificação (páginas dinâmicas).
# Os valores entram como "informação não oficial, a confirmar", nunca como dado observado da Sala.
HOMONIMO = ('Atenção ao nome: a UHE Jaguari desta NT fica no rio Jaguari, afluente do Paraíba do Sul, entre Jacareí e São José dos Campos (SP). '
            'O reservatório Jaguari-Jacareí, do Sistema Cantareira, é outro: fica nos rios Jaguari e Jacareí, na bacia do Piracicaba, '
            'entre Bragança Paulista, Vargem, Joanópolis e Piracaia. Os dois se ligam pela transposição Jaguari–Atibainha (PBS/SC), '
            'que estava em 0,00 m³/s em 17/12 [A, p. 1]. Notícias que falam em “represa do Jaguari” podem se referir a qualquer um dos dois.')
DESFECHO = ('Registro posterior (22 e 23/12/2026): a supervisão desta NT informou que a UHE Jaguari verteu. Informações não oficiais, '
            'repassadas em 23/12 a partir de um agregador de níveis e de redes sociais, indicam que o reservatório chegou a 100,14% do volume útil, '
            'na cota de 623,02 m (2 cm acima da soleira), com vertimento desde 20/12/2026. A data é coerente com a estimativa da folha de condução '
            '(chegada à soleira por volta das 19h de 19/12, com afluência constante); a cota e a data devem ser confirmadas nos dados do ONS ou da ANA.')
FOLHA_SECTION = (FOLHA_SECTION[0], FOLHA_SECTION[1], FOLHA_SECTION[2][:-1] + [DESFECHO, HOMONIMO], FOLHA_SECTION[3])
SECTIONS = [s + ([],) for s in SECTIONS_PLAN if s[0] == 'ambev'] + [FOLHA_SECTION, ANA_SECTION, INPE_SECTION, CEMADEN_SECTION]
EXEC_TITLE = ('Jaguari verteu, como indicava a folha de condução apresentada na reunião: o reservatório estava a 16 cm da soleira em 18/12, '
              'e informações ainda não oficiais situam o início do vertimento em 20/12')
EXEC_PARAS = EXEC_PARAS[:4] + [DESFECHO, HOMONIMO, REGULACAO]
METRICS = METRICS[:3] + [('Desfecho', 'verteu', 'Início em 20/12 e cota de 623,02 m segundo fontes não oficiais · a confirmar com ONS/ANA')]
CROSS = [c for c in CROSS if c[0] != 'Previsto × ocorrido'] + [
 ('Previsto × ocorrido', 'Folha de condução: soleira por volta das 19h de 19/12; vertimento não evitável com a afluência de 18/12 [F, p. 1].',
  'Informação não oficial (23/12): 100,14% do volume útil, cota 623,02 m, vertimento desde 20/12.', 'Convergência', 'Atraso de menos de um dia em relação à extrapolação; confirmar com dados oficiais'),
 ('Reservatório homônimo', 'UHE Jaguari (rio Jaguari, bacia do Paraíba do Sul, Jacareí/SJC): objeto desta NT.',
  'Jaguari-Jacareí (Sistema Cantareira, bacia do Piracicaba): segundo fontes não oficiais, 74,35% do volume útil em 22/12, sem vertimento.', 'Atenção de leitura', 'Não confundir; ligados pela transposição PBS/SC (0,00 m³/s em 17/12)'),
]
FOLLOW = [f for f in FOLLOW if not f[0].startswith('ONS / Axia')] + [
 ('ONS / ANA · Jaguari', 'Confirmar com dados oficiais a data e a hora do início do vertimento (informado como 20/12), a cota máxima atingida (informada como 623,02 m), a vazão vertida máxima e a duração.'),
]
IND = [r for r in IND if r[2] != 'Vertimento'] + [
 ('Fonte não oficial','UHE Jaguari (bacia do Paraíba do Sul)','Início do vertimento','20/12/2026','data','2026-12-20','Evento','observado','folha',1,'Agregador e redes sociais, repassado em 23/12; confirmar com ONS/ANA'),
 ('Fonte não oficial','UHE Jaguari (bacia do Paraíba do Sul)','Volume útil no vertimento','100,14','%','2026-12-20','Evento','observado','folha',1,'Cota 623,02 m; confirmar com ONS/ANA'),
 ('Fonte não oficial','Jaguari-Jacareí (Sistema Cantareira)','Volume útil','74,35','%','2026-12-22','Diário','observado','folha',1,'Reservatório homônimo, outra bacia; cota 839,58 m; sem vertimento; confirmar no Portal dos Mananciais'),
]
ANNEX = [a for a in ANNEX if not a[0].startswith('UHE Jaguari — folha')] + [
 ('UHE Jaguari — folha de condução (18/12/2026, 14h) e desfecho', ['Item','Valor','Fonte'],
  lambda lk: [['Nível do reservatório','622,84 m',lk('folha',1)],['Volume útil','98,89%',lk('folha',1)],
              ['Soleira do vertedouro','623,00 m (faltavam 16 cm)',lk('folha',1)],['Ritmo de subida','≈ 13 cm/dia (últimas 24 h)',lk('folha',1)],
              ['Afluência média de 24 h','92,5 m³/s',lk('folha',1)],['Chegada estimada à soleira','19/12, ≈ 19h (extrapolação)',lk('folha',1)],
              ['Defluência de 27 m³/s','adiaria ≈ 8 h; não evitaria o vertimento',lk('folha',1)],
              ['Válvulas','uma limitada a 4 m³/s; outra indisponível',lk('folha',1)],
              ['Desfecho','vertimento; início informado como 20/12, cota 623,02 m (100,14%)','não oficial; a confirmar']],
  'Tendência e efeito da turbina calculados pela CORSH por extrapolação simples; não é previsão hidrológica.'),
 ('Registros posteriores e fontes externas (não oficiais, a confirmar)', ['Reservatório','Informação','Situação da fonte','Link'],
  lambda lk: [['<strong>UHE Jaguari</strong> — bacia do Paraíba do Sul (Jacareí/SJC)','100,14% do volume útil, cota 623,02 m; vertimento desde 20/12/2026','Agregador e redes sociais; agregador não abriu na verificação de 23/12',
               '<a href="https://represasbrasil.com.br/nivel-represa/jaguari/" target="_blank" rel="noopener">Represas Brasil</a> · <a href="https://www.instagram.com/p/DhQmLGBlfMn/" target="_blank" rel="noopener">Instagram</a>'],
              ['<strong>Jaguari-Jacareí</strong> — Sistema Cantareira, bacia do Piracicaba (homônimo)','74,35% do volume útil, cota 839,58 m, em 22/12/2026; sem vertimento','Portal oficial; valores não exibidos na verificação (página dinâmica)',
               '<a href="https://mananciais.sabesp.com.br/sistemas/cantareira" target="_blank" rel="noopener">Portal dos Mananciais (Sabesp)</a> · <a href="https://www.ana.gov.br/sar/outros-sistemas-hidricos/cantareira" target="_blank" rel="noopener">SAR/ANA — Cantareira</a>']],
  'Nenhum desses valores foi apresentado na reunião. Entram como contexto e só devem ser usados após confirmação nos dados oficiais do ONS, da ANA ou da Sabesp.'),
]
