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
PDFNAME = 'NT_GAOPS_2a_Extraordinaria_2026_18-12-2026.pdf'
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
