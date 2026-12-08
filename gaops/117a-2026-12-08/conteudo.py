"""Conteúdo editorial da 117ª Reunião do GAOPS — Paraíba do Sul (08/12/2026).
Preenchido durante a reunião, à medida que as apresentações chegam. O layout e as
regras ficam em build.py (mesmo padrão da 1ª Sala de Crise da Região Norte).
"""

DATE_ISO = '2026-12-08'
DATE_LONG = '8 de dezembro de 2026'
H1 = '117ª Reunião do GAOPS'
LEAD = 'Nota Técnica — Paraíba do Sul'
PAGE_TITLE = 'Paraíba do Sul · 117ª GAOPS · Nota Técnica'
META_DESC = '117ª Reunião do GAOPS (Paraíba do Sul), 08/12/2026: Nota Técnica web com as apresentações das instituições.'
PDFNAME = 'NT_GAOPS_117_08-12-2026.pdf'
YOUTUBE = '<a href="https://www.youtube.com/@anagovbr" target="_blank" rel="noopener">canal da ANA no YouTube</a>'

# chave -> (instituição, nome do arquivo recebido). Só entram as apresentações efetivamente recebidas.
SOURCES = {
 'inpe': ('INPE/INMET', 'REUNIAO_ANA_GAOPS_08122026.pptx.pdf'),
 'cemaden': ('CEMADEN', 'Apres._CEMADEN_Paraiba_do_Sul-081226.pdf'),
 'ons': ('ONS', '117ª_Reunião_GAOPS-08-12-2026-Apresentação_ONS_FINAL.pdf'),
}
NOT_HOSTED = {}          # chave -> nº de páginas, quando houver aviso de restrição
INI = {'inpe': 'I', 'inmet': 'I', 'cemaden': 'C', 'ons': 'O', 'ana': 'A', 'sgb': 'S'}
NAVL = {'inpe': 'INPE/INMET', 'inmet': 'INPE/INMET', 'cemaden': 'CEMADEN', 'ons': 'ONS', 'ana': 'ANA', 'sgb': 'SGB'}
PENDING = ''

# (chave, título, [parágrafos], [(página, título da figura, legenda)])
SECTIONS = [
 ('inpe', 'INPE/INMET — diagnóstico meteorológico e previsões', [
  'O trimestre setembro–novembro de 2026 fechou com chuva acima da média na bacia. Na série de anomalias MERGE da bacia do Paraíba do Sul, setembro (cerca de +110 mm) e outubro (cerca de +100 mm) foram os meses mais chuvosos em relação à normal, e novembro manteve anomalia positiva menor, em torno de +40 mm (leitura aproximada do gráfico). É a terceira anomalia positiva seguida, depois de um período outubro/2025–janeiro/2026 marcado por déficits.',
  'O parcial de dezembro (até 07/12) mostra pouca chuva na bacia, com acumulados abaixo de 50 mm e anomalia levemente negativa. É um corte de sete dias e não representa o fechamento do mês. A imagem GOES-19 de 08/12 não indica nebulosidade organizada sobre o Sudeste.',
  'Para 09 a 11/12, o modelo MONAN prevê retorno de chuva à bacia, mais organizada na sexta-feira (11/12), com núcleos de 35 a 55 mm em 24 horas no médio e baixo curso. A previsão subsazonal do BAM (referência 06/12) indica anomalia positiva nas semanas 1 (06–12/12) e 2 (13–19/12), anomalia negativa na semana 3 (20–26/12) e sinal fraco na semana 4 (27/12–02/01).',
  'O prognóstico multimodelo CPTEC/INMET/FUNCEME para dezembro–fevereiro 2026/27 não indica categoria dominante de chuva sobre a bacia, com áreas de leve tendência acima da normal no entorno, e aponta temperatura acima da média. A normal climatológica do trimestre na bacia fica entre 500 e 800 mm, o que torna DJF o período decisivo para a recarga de 2027.'],
  [(3,'Precipitação e anomalias — setembro a novembro de 2026','Acumulados e anomalias mensais e do trimestre SON. Predomínio de anomalia positiva sobre a bacia (contorno em vermelho).'),
   (4,'Precipitação e anomalia — parcial de dezembro (até 07/12)','Pouca chuva na bacia no início do mês. Corte parcial; não representa o fechamento de dezembro.'),
   (5,'Evolução da anomalia de chuva na bacia — outubro/2025 a novembro/2026','Série MERGE. Três meses seguidos com anomalia positiva (set–nov/2026). Valores lidos do gráfico são aproximados.'),
   (6,'Imagem do satélite GOES-19 — 08/12/2026','Contexto de nebulosidade no dia da reunião; não é acumulado de chuva.'),
   (8,'Previsão para 09 a 11/12 — modelo MONAN (CPTEC/INPE)','Chuva diária prevista; volumes maiores na sexta-feira (11/12) sobre a bacia.'),
   (9,'Previsão subsazonal de anomalia de chuva — quatro semanas (BAM, ref. 06/12)','Semanas 1 e 2 com anomalia positiva; semana 3 negativa; semana 4 próxima da normal.'),
   (11,'Normal climatológica de precipitação e temperatura — DJF (1981–2010)','Na bacia, a chuva normal do trimestre fica entre 500 e 800 mm.'),
   (12,'Prognóstico multimodelo para DJF 2026/27 — chuva e temperatura','Tercil mais provável. Chuva sem categoria dominante na bacia; temperatura acima da normal.'),
   (13,'Previsão sazonal mensal de anomalias de chuva — dezembro, janeiro e fevereiro','Desdobramento mensal (CPTEC/INMET/FUNCEME e BAM 1.2).')]),
 ('cemaden', 'CEMADEN — chuva, índice TSI, vazões e previsões hidrológicas', [
  'A chuva dos últimos 30 dias (07/11 a 07/12) somou de 150 a 300 mm na maior parte da bacia, com anomalia positiva no alto e no médio curso e manchas negativas no baixo curso. No ano hidrológico (01/10 a 07/12), a bacia acumulou 467,9 mm, praticamente igual à climatologia do trimestre outubro–dezembro inteiro (476,0 mm). Outubro e novembro ficaram bem acima da média mensal; dezembro tem 57,6 mm até o dia 07, para uma média de 211,3 mm no mês. A lâmina traz o rótulo “174 (98) % da MLT”, cuja base de cada percentual não está explícita.',
  'O índice bivariado chuva–vazão (TSI) de novembro coloca toda a bacia em excesso hídrico. Na escala de médio prazo (TSI-3), os seis recortes estão em excesso excepcional: Jaguari 2,84, Santa Cecília 2,84, Paraibuna 2,80, Funil 2,78, Santa Branca 2,71 e Ilha dos Pombos 2,53, todos acima dos valores de outubro (1,78 a 2,07). Na escala de longo prazo (TSI-6), Jaguari (2,08) e Santa Cecília (2,04) estão em excesso excepcional, e Funil (1,95), Paraibuna (1,73) e Ilha dos Pombos (1,65) em excesso extremo. Em outubro, Santa Cecília, Paraibuna e Ilha dos Pombos ainda estavam na classe normal no TSI-6; a recuperação chegou agora também à escala de seis meses.',
  'As vazões médias mensais de setembro a novembro ficaram acima do percentil 90 e do máximo histórico mensal em Jaguari, Paraibuna, Funil, Santa Cecília e Ilha dos Pombos (MLT 1991–2020). Em novembro, Santa Cecília ficou perto de 575 m³/s e Ilha dos Pombos perto de 1.150 m³/s (leitura aproximada dos gráficos).',
  'O GEFS (rodada de 08/12, 00 UTC) prevê cerca de 181 mm na bacia em 14 dias (até 22/12), acima da climatologia (cerca de 140 mm), com cerca de 79 mm até 15/12. A primeira semana tem anomalia positiva no alto curso e negativa no baixo curso; a segunda semana é positiva em toda a bacia. Para a 3ª e a 4ª semanas, CFS e ECMWF indicam chuva abaixo da média no Sudeste entre 21 e 29/12 e sinal fraco na virada do ano. O modelo hidrológico MHD (05/12 a 04/01) mantém as vazões naturais medianas acima da climatologia em Funil, Paraibuna, Santa Cecília e Ilha dos Pombos durante todo o horizonte, com Santa Cecília entre cerca de 600 e 700 m³/s.',
  'No sazonal, o GloFAS indica vazões acima ou muito acima da média em dezembro e na faixa média em janeiro e fevereiro. Os multimodelos europeu, norte-americano (NMME) e da OMM indicam chuva próxima ou acima da normal no Sudeste em DJF. O El Niño segue muito forte: anomalia de +2,4 °C no Pacífico equatorial em 06/12, com cerca de 60% de chance, segundo o CPC/NOAA, de superar os eventos históricos (RONI ≥ 2,5 °C) em OND e NDJ e transição para neutralidade prevista para o outono de 2027.'],
  [(2,'Precipitação acumulada e anomalia — 07/11 a 07/12/2026','150 a 300 mm na bacia; anomalia positiva no alto e médio curso, manchas negativas no baixo curso.'),
   (3,'Precipitação acumulada e anomalia — ano hidrológico (01/10 a 07/12)','Anomalia positiva na maior parte da bacia.'),
   (4,'Evolução mensal da precipitação na bacia — desde dezembro de 2024','467,9 mm de 01/10 a 07/12 (climatologia OND: 476,0 mm); 57,6 mm em dezembro até 07/12.'),
   (5,'TSI — escala de longo prazo (TSI-6), novembro de 2026','Jaguari e Santa Cecília em excesso excepcional; Funil, Paraibuna e Ilha dos Pombos em excesso extremo.'),
   (6,'TSI — escala de médio prazo (TSI-3), novembro de 2026','Excesso hídrico excepcional nos seis recortes (2,53 a 2,84).'),
   (7,'Monitoramento hidrológico — vazões médias mensais de 2026','Setembro a novembro acima do máximo histórico mensal nos cinco aproveitamentos.'),
   (11,'GEFS — chuva acumulada na bacia em 14 dias (08/12)','Média do conjunto em ~181 mm até 22/12, acima da climatologia.'),
   (10,'GEFS — chuva prevista e anomalia para 08 a 22/12','Volumes de 100 a 200 mm na bacia; anomalia predominantemente positiva.'),
   (12,'Tendência para a 3ª e 4ª semanas — CFS e ECMWF','Chuva abaixo da média no Sudeste entre 21 e 29/12; sinal fraco na virada do ano.'),
   (13,'MHD — previsão de vazão natural, 05/12/2026 a 04/01/2027','Medianas acima da climatologia em Funil, Paraibuna, Santa Cecília e Ilha dos Pombos.'),
   (17,'Previsão sazonal multimodelo de chuva — DJF','Modelos europeus, NMME e OMM: chuva próxima ou acima da normal no Sudeste.'),
   (18,'GloFAS — previsão sazonal de vazões naturais (dezembro a fevereiro)','Dezembro acima/muito acima da média; janeiro e fevereiro na faixa média.'),
   (15,'El Niño — probabilidades de intensidade (CPC/NOAA, novembro de 2026)','El Niño muito forte em OND–NDJ; neutralidade mais provável a partir de AMJ 2027.')]),
 ('ons', 'ONS — vazões, armazenamento, operação e curva de segurança 2027', [
  'Santa Cecília manteve vazões naturais muito acima da média. Novembro fechou em 239% da MLT, e o parcial de dezembro está em 236% (até 08/12). Setembro e outubro tinham ficado em 247% e 230%. O hidrograma mostra picos próximos de 1.000 m³/s no fim de novembro e início de dezembro, os maiores desde março, seguidos de recessão para cerca de 600 m³/s.',
  'O armazenamento equivalente chegou a 65,49% em 06/12, contra 56,5% registrados na 116ª reunião: cerca de 9 pontos percentuais a mais em um mês. Na comparação entre anos, 2026 está acima de 2024 e bem acima de 2025 para a mesma data; só 2023 era maior no início de dezembro. A recuperação começou em setembro, a partir de cerca de 40%.',
  'Por reservatório (leitura aproximada dos gráficos, dados até 06/12): Jaguari perto de 90% do volume útil, em alta contínua desde setembro e com defluência mínima; Santa Branca perto de 69%, também em alta; Funil entre 75% e 80%, oscilando junto ao volume de espera para controle de cheias (cerca de 79%), com defluências de até cerca de 590 m³/s no início de dezembro; Paraibuna perto de 55%, em subida lenta, com defluência de cerca de 35 m³/s.',
  'O ONS apresentou a curva de segurança de armazenamento para operação normal em 2027 (abril a novembro), prevista no art. 3º da Resolução Conjunta ANA/DAEE/IGAM/INEA nº 1.382/2015. A curva vai de 54,3% em abril a 11,5% no fim de novembro e fica ligeiramente abaixo da curva 2025–2026 em todos os meses (por exemplo, 47,9% contra 49,6% em junho). As premissas incorporam as atividades 1 a 3 do Plano de Ação do MME (curvas cota-área-volume, usos consuntivos e séries de vazões naturais revisadas), em atendimento ao Acórdão TCU nº 1.631/2018, com 2014 como ano crítico de abril a outubro, transposição de 5,13 m³/s em Jaguari e usos consuntivos de 4,0 a 5,6 m³/s. A curva é proposta do ONS para avaliação da ANA.'],
  [(3,'Vazão natural em Santa Cecília — outubro/2025 a dezembro/2026','Médias mensais em % da MLT: novembro em 239% e dezembro parcial em 236% (até 08/12). Linha tracejada: série de 2014.'),
   (5,'Armazenamento histórico equivalente — 1993 a 2026','65,49% em 06/12/2026, maior valor desde meados de 2025.'),
   (6,'Armazenamento equivalente e por reservatório — outubro/2025 a dezembro/2026','Equivalente em 65,49%; Jaguari próximo de 90%; Paraibuna é o reservatório com recuperação mais lenta.'),
   (7,'Evolução do armazenamento equivalente — comparação 2019–2026','2026 acima de 2024 e 2025 no início de dezembro; abaixo apenas de 2023.'),
   (9,'UHE Paraibuna — afluência, defluência e volume útil','Volume útil em subida desde setembro; defluência mantida baixa.'),
   (10,'UHE Santa Branca — afluência, defluência e volume útil','Volume útil perto de 69%, abaixo do volume de espera.'),
   (11,'UHE Jaguari — afluência, defluência e volume útil','Volume útil próximo de 90% em 06/12.'),
   (12,'UHE Funil — afluência, defluência e volume útil','Operação junto ao volume de espera (~79%), com aumento da defluência no início de dezembro.'),
   (21,'Premissas da curva de segurança 2027 — volume final e vazões críticas','Volume final de novembro fixado em 11,5% (3º estágio da Res. Conjunta nº 1.382/2015); ano crítico 2014 nos períodos de abril a outubro.'),
   (24,'Curva de segurança para operação normal — aplicação abril a novembro de 2027','De 54,3% (abril) a 11,5% (fim de novembro).'),
   (25,'Curva de segurança 2026–2027 comparada à de 2025–2026','A nova curva fica de 0,1 a 1,8 ponto percentual abaixo da anterior.')]),
]

EXEC_TITLE = 'Bacia em excesso hídrico excepcional e armazenamento em 65%; chuva volta nas próximas duas semanas, e o ONS apresenta a curva de segurança de 2027'
EXEC_PARAS = [
 'A recuperação apontada na 116ª reunião se confirmou e se ampliou. Novembro fechou com chuva acima da média na bacia (terceiro mês seguido) e vazão natural em Santa Cecília de 239% da MLT. O dado de novembro levado à 116ª (204%) era parcial, até 09/11. Com isso, o armazenamento equivalente passou de 56,5% para 65,49% (06/12), patamar acima do registrado em 2024 e em 2025 na mesma época.',
 'O CEMADEN classifica todos os seis recortes da bacia em excesso hídrico excepcional no TSI-3 de novembro (2,53 a 2,84). No TSI-6, que em outubro ainda mostrava Santa Cecília, Paraibuna e Ilha dos Pombos na classe normal, todos passaram a excesso extremo ou excepcional. As vazões de setembro a novembro superaram o máximo histórico mensal nos principais aproveitamentos.',
 'A recuperação não é igual entre os reservatórios. Jaguari está perto de 90% e Funil opera junto ao volume de espera para controle de cheias, enquanto Paraibuna, o maior reservatório do sistema, segue perto de 55%. Dezembro começou com pouca chuva, mas as previsões do INPE e do CEMADEN convergem para a volta da chuva: o GEFS indica cerca de 181 mm na bacia em 14 dias (até 22/12), acima da climatologia, e o MHD mantém as vazões acima da média até o início de janeiro. Para 20 a 29/12, BAM, CFS e ECMWF apontam chuva abaixo da média.',
 'O ONS apresentou a curva de segurança para operação normal de 2027, de 54,3% em abril a 11,5% no fim de novembro, ligeiramente abaixo da curva vigente. O armazenamento atual está acima do ponto de partida da nova curva antes mesmo do trimestre mais chuvoso (DJF).']
METRICS = [
 ('Armazenamento equivalente', '65,49%', 'ONS · 06/12 · 56,5% na 116ª'),
 ('Santa Cecília · vazão natural', '239% MLT', 'ONS · novembro fechado'),
 ('TSI-3 · novembro', '2,53 a 2,84', 'CEMADEN · excesso excepcional nos 6 recortes'),
 ('GEFS · 14 dias', '≈ 181 mm', 'CEMADEN · 08/12 · climatologia ≈ 140 mm'),
]

COMP_TITLE = 'Comparação com a 116ª reunião (10/11/2026)'
COMP_HEAD = ['Indicador', '116ª · 10/11', '117ª · 08/12', 'Leitura']
def COMP_ROWS(lk):
    return [
     ['Armazenamento equivalente', '56,5% (marca Nov) · 57,06% (rodapé 06/09)', '<strong>65,49%</strong> (06/12) ' + lk('ons', 5), 'Alta de ~9 p.p.; datas agora explícitas no rodapé'],
     ['Santa Cecília · novembro', '204% MLT (parcial até 09/11)', '<strong>239% MLT</strong> (mês fechado) ' + lk('ons', 3), 'Novembro terminou mais úmido que o parcial indicava'],
     ['Santa Cecília · dezembro', '—', '<strong>236% MLT</strong> (até 08/12) ' + lk('ons', 3), 'Quarto mês seguido acima de 200% MLT'],
     ['Anomalia de chuva na bacia · novembro', 'Parcial até 09/11', '<strong>≈ +40 mm</strong> ' + lk('inpe', 5), 'Positiva, menor que set e out (leitura do gráfico)'],
     ['TSI-3 (CEMADEN)', 'Excesso nos seis recortes (outubro)', '<strong>Excesso excepcional</strong> nos seis (2,53–2,84) ' + lk('cemaden', 6), 'Intensificação do excesso'],
     ['TSI-6 (CEMADEN)', 'Santa Branca, Paraibuna e Ilha dos Pombos normais', '<strong>Excesso extremo a excepcional</strong> em todos ' + lk('cemaden', 5), 'Recuperação chega à escala de seis meses'],
     ['GEFS · 14 dias na bacia', '≈ 112 mm (rodada 10/11)', '<strong>≈ 181 mm</strong> (rodada 08/12) ' + lk('cemaden', 11), 'Previsão mais chuvosa; acima da climatologia'],
     ['Simulação ONS · Nov-final', '54,0%', 'Observado em 06/12: 65,49%', 'Observado superou a simulação (cenário diferente)'],
     ['Curva de segurança · Nov-final', '11,6% (curva 2026)', '<strong>11,5%</strong> (curva 2027) ' + lk('ons', 24), 'Nova curva apresentada para avaliação'],
    ]
COMP_NOTE = '<p class="small">Valores da 116ª conforme a <a href="../116a-2026-11-10/index.html">NT de 10/11/2026</a>. Datas de referência distintas entre instituições foram preservadas.</p>'

CROSS_PARAS = [
 'Convergência: o INPE/INMET mostra três meses seguidos de chuva acima da média na bacia, e o ONS registra vazões naturais acima de 200% da MLT em Santa Cecília no mesmo período, com o armazenamento equivalente em alta contínua desde setembro.',
 'Diferença de escala: o parcial de dezembro (até 07/12) tem pouca chuva, mas a vazão de dezembro ainda está em 236% da MLT. É efeito da recessão dos picos do fim de novembro, não indicação de chuva recente.',
 'Convergência hidrológica: o TSI do CEMADEN (excesso excepcional no TSI-3) e as vazões acima do máximo histórico mensal confirmam, por outra fonte, o quadro do ONS. O MHD mantém Santa Cecília entre cerca de 600 e 700 m³/s até o início de janeiro, coerente com o patamar atual.',
 'Ponto de atenção: com Funil junto ao volume de espera e Jaguari perto de 90%, novas chuvas fortes (GEFS com ~181 mm em 14 dias; BAM positivo nas semanas 1 e 2) tendem a exigir defluências maiores nesses reservatórios, enquanto Paraibuna ainda tem espaço para armazenar.',
 'Ressalvas do CEMADEN: no painel do TSI-6, os valores de outubro de Santa Cecília (0,57, normal) diferem da classificação registrada na 116ª (excesso), Santa Branca não aparece e Ilha dos Pombos tem dois rótulos de outubro (1,08 e 0,69); o rótulo “174 (98) % da MLT” da evolução mensal não explicita a base. Os valores foram preservados como estão.',
 'Ressalva documental do ONS: os valores da curva de segurança 2025–2026 mostrados hoje (56,1% em abril; 16,4% em novembro) diferem dos apresentados na 116ª para 2026 (57,7% em abril; 16,7% em novembro). Os dois conjuntos são preservados; convém confirmar com o ONS qual curva está vigente.',
]
CROSS = [
 ('Chuva observada × vazão', 'INPE/INMET: anomalia positiva em set, out e nov na bacia [I, pp. 3, 5].', 'ONS: Santa Cecília em 247%, 230% e 239% da MLT nos mesmos meses [O, p. 3].', 'Convergência', 'Recuperação hidrológica consistente no trimestre.'),
 ('Dezembro parcial', 'INPE/INMET: pouca chuva até 07/12, anomalia levemente negativa [I, p. 4].', 'ONS: vazão de dezembro em 236% da MLT até 08/12 [O, p. 3].', 'Diferença de escala', 'Vazão ainda sustentada pela recessão dos picos de fim de novembro.'),
 ('Chuva prevista × reservatórios cheios', 'INPE: MONAN com 35–55 mm/dia em 11/12; BAM positivo nas semanas 1 e 2 [I, pp. 8–9].', 'ONS: Funil junto ao volume de espera; Jaguari perto de 90% [O, pp. 11–12].', 'Atenção operacional', 'Acompanhar defluências em Funil e Jaguari; Paraibuna ainda com espaço.'),
 ('TSI × vazões × armazenamento', 'CEMADEN: TSI-3 excepcional nos seis recortes; vazões set–nov acima do máximo histórico [C, pp. 6–7].', 'ONS: Santa Cecília 239% MLT em novembro; equivalente em 65,49% [O, pp. 3, 5].', 'Convergência', 'Excesso hídrico confirmado por índice, vazão e estoque.'),
 ('Chuva prevista — duas semanas', 'CEMADEN (GEFS): ~181 mm em 14 dias, acima da climatologia; 1ª semana negativa no baixo curso [C, pp. 8–11].', 'INPE (MONAN/BAM): chuva a partir de 09/12; semanas 1 e 2 positivas [I, pp. 8–9].', 'Convergência', 'Chuva acima da média até ~22/12 na maior parte da bacia.'),
 ('3ª e 4ª semanas', 'CEMADEN: CFS e ECMWF abaixo da média no Sudeste em 21–29/12 [C, p. 12].', 'INPE: BAM negativo em 20–26/12 [I, p. 9].', 'Convergência', 'Janela mais seca no fim de dezembro.'),
 ('Vazão prevista × atual', 'CEMADEN (MHD): Santa Cecília ~600–700 m³/s até 04/01 [C, p. 13].', 'ONS: recessão para ~600 m³/s após picos de ~1.000 m³/s [O, p. 4].', 'Convergência', 'Patamar acima da média mantido; MHD é vazão natural, não defluência.'),
 ('Armazenamento × curva 2027', 'ONS: equivalente em 65,49% em 06/12 [O, p. 5].', 'ONS: curva 2027 começa em 54,3% (abril) [O, p. 24].', 'Referência', 'Situação confortável hoje; a curva só se aplica a partir de abril de 2027.'),
 ('Curva 2025–2026: dois registros', '116ª: 57,7% (abr) a 16,7% (nov) e 11,6% (Nov-final) [116ª, O, p. 14].', '117ª: 56,1% (abr) a 16,4% (nov) e 11,6% (Nov-final) [O, p. 25].', 'Divergência documental', 'Confirmar com o ONS qual curva vigorou em 2026.'),
 ('Sazonal DJF', 'INPE/INMET: chuva sem categoria dominante na bacia; temperatura acima [I, p. 12].', 'CEMADEN: multimodelos próximos ou acima da normal no Sudeste; GloFAS médio em jan–fev [C, pp. 17–18].', 'Convergência parcial', 'Sem sinal de déficit para DJF; calor eleva a evaporação.'),
 ('TSI-6 · outubro: dois registros', '116ª: Santa Cecília em excesso no TSI-6 de outubro.', '117ª: painel indica Santa Cecília 0,57 (normal) em outubro; Ilha dos Pombos com dois rótulos [C, p. 5].', 'Divergência documental', 'Confirmar com o CEMADEN a identificação dos painéis.'),
]
FOLLOW = [
 ('ONS', 'Acompanhar as defluências de Funil e Jaguari durante os eventos de chuva previstos para 11/12 e para as semanas de 06 a 19/12.'),
 ('ONS / ANA', 'Confirmar qual curva de segurança vigorou em 2026 (valores da 116ª × valores de 2025–2026 apresentados hoje).'),
 ('ANA', 'Avaliar a curva de segurança 2027 apresentada pelo ONS (art. 3º da Res. Conjunta nº 1.382/2015).'),
 ('INPE/INMET', 'Verificar na próxima reunião a realização das anomalias positivas previstas para as semanas 1 e 2 e do sinal negativo da semana 3.'),
 ('CEMADEN', 'Confirmar a identificação dos painéis do TSI-6 (Santa Cecília × Santa Branca; dois rótulos de outubro em Ilha dos Pombos) e a base do rótulo “174 (98) % da MLT”.'),
 ('CEMADEN / ONS', 'Comparar na próxima reunião as vazões previstas pelo MHD até 04/01 com as observadas em Santa Cecília e nos reservatórios.'),
]

# (instituição, local, indicador, valor, unidade, data, período, tipo, chave_fonte, página, observação)
IND = [
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de precipitação (MERGE)','110','mm','2026-09','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de precipitação (MERGE)','100','mm','2026-10','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia de precipitação (MERGE)','40','mm','2026-11','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Precipitação acumulada','< 50','mm','2026-12-07','Parcial 01–07/12','observado','inpe',4,'Corte parcial; anomalia levemente negativa'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Chuva prevista (MONAN) — núcleos','35 a 55','mm/24 h','2026-12-11','Dia 11/12','previsao','inpe',8,'Maior volume dos três dias previstos'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia subsazonal (BAM) semana 1','positiva','categoria','2026-12-06','06–12/12','previsao','inpe',9,'Ref. 06/12'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia subsazonal (BAM) semana 2','positiva','categoria','2026-12-06','13–19/12','previsao','inpe',9,'Ref. 06/12'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia subsazonal (BAM) semana 3','negativa','categoria','2026-12-06','20–26/12','previsao','inpe',9,'Ref. 06/12'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Anomalia subsazonal (BAM) semana 4','próxima da normal','categoria','2026-12-06','27/12–02/01','previsao','inpe',9,'Ref. 06/12'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Normal climatológica DJF','500 a 800','mm','1981-2010','Trimestre DJF','historico','inpe',11,'Faixa indicada na lâmina'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Tercil mais provável DJF — chuva','sem categoria dominante','categoria','2026-11','DJF 2026/27','previsao','inpe',12,'Multimodelo CPTEC/INMET/FUNCEME'),
 ('INPE/INMET','Bacia do Paraíba do Sul','Tercil mais provável DJF — temperatura','acima da normal','categoria','2026-11','DJF 2026/27','previsao','inpe',12,'Multimodelo CPTEC/INMET/FUNCEME'),
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação acumulada','467,9','mm','2026-12-07','01/10 a 07/12','observado','cemaden',4,'Climatologia OND: 476,0 mm'),
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação acumulada','57,6','mm','2026-12-07','01 a 07/12','observado','cemaden',4,'Climatologia de dezembro: 211,3 mm'),
 ('CEMADEN','Bacia do Paraíba do Sul','Precipitação diária','5,9','mm','2026-12-07','Dia 07/12','observado','cemaden',4,''),
 ('CEMADEN','UHE Jaguari','TSI-3','2,84','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',6,'Excesso excepcional; outubro 1,91'),
 ('CEMADEN','UHE Funil','TSI-3','2,78','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',6,'Excesso excepcional; outubro 2,07'),
 ('CEMADEN','UHE Santa Branca','TSI-3','2,71','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',6,'Excesso excepcional; outubro 1,78'),
 ('CEMADEN','UHE Paraibuna','TSI-3','2,80','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',6,'Excesso excepcional; outubro 1,89'),
 ('CEMADEN','UHE Santa Cecília','TSI-3','2,84','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',6,'Excesso excepcional; outubro 2,03'),
 ('CEMADEN','UHE Ilha dos Pombos','TSI-3','2,53','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',6,'Excesso excepcional; outubro 1,79'),
 ('CEMADEN','UHE Jaguari','TSI-6','2,08','adimensional','2026-11','Longo prazo','indice_diagnostico','cemaden',5,'Excesso excepcional; outubro 1,44'),
 ('CEMADEN','UHE Funil','TSI-6','1,95','adimensional','2026-11','Longo prazo','indice_diagnostico','cemaden',5,'Excesso extremo; outubro 1,15'),
 ('CEMADEN','UHE Santa Cecília','TSI-6','2,04','adimensional','2026-11','Longo prazo','indice_diagnostico','cemaden',5,'Excesso excepcional; outubro 0,57 conforme painel'),
 ('CEMADEN','UHE Paraibuna','TSI-6','1,73','adimensional','2026-11','Longo prazo','indice_diagnostico','cemaden',5,'Excesso extremo; outubro 0,65'),
 ('CEMADEN','UHE Ilha dos Pombos','TSI-6','1,65','adimensional','2026-11','Longo prazo','indice_diagnostico','cemaden',5,'Excesso extremo; dois rótulos de outubro (1,08 e 0,69)'),
 ('CEMADEN','Bacia do Paraíba do Sul','Chuva prevista (GEFS, média do conjunto)','181','mm','2026-12-08','14 dias (até 22/12)','previsao','cemaden',11,'Climatologia ≈ 140 mm (leitura do gráfico)'),
 ('CEMADEN','Bacia do Paraíba do Sul','Chuva prevista (GEFS, média do conjunto)','79','mm','2026-12-08','Até 15/12','previsao','cemaden',11,''),
 ('CEMADEN','UHE Santa Cecília','Vazão natural mediana prevista (MHD)','600 a 700','m³/s','2026-12-05','05/12 a 04/01','previsao','cemaden',13,'Leitura aproximada; acima da climatologia'),
 ('CEMADEN','Pacífico Equatorial','Anomalia de TSM','2,4','°C','2026-12-06','Diário','observado','cemaden',14,'El Niño muito forte'),
 ('ONS','Santa Cecília','Vazão natural média','247','% MLT','2026-09','Mensal','observado','ons',3,''),
 ('ONS','Santa Cecília','Vazão natural média','230','% MLT','2026-10','Mensal','observado','ons',3,''),
 ('ONS','Santa Cecília','Vazão natural média','239','% MLT','2026-11','Mensal','observado','ons',3,'Na 116ª: 204% parcial até 09/11'),
 ('ONS','Santa Cecília','Vazão natural média','236','% MLT','2026-12-08','Parcial até 08/12','observado','ons',3,''),
 ('ONS','Reservatório equivalente','Armazenamento','65,49','%','2026-12-06','Diário','observado','ons',5,'56,5% na 116ª'),
 ('ONS','UHE Jaguari','Volume útil','≈ 90','%','2026-12-06','Diário','observado','ons',11,'Leitura aproximada do gráfico'),
 ('ONS','UHE Santa Branca','Volume útil','≈ 69','%','2026-12-06','Diário','observado','ons',10,'Leitura aproximada do gráfico'),
 ('ONS','UHE Funil','Volume útil','75 a 80','%','2026-12-06','Diário','observado','ons',12,'Oscila junto ao volume de espera (~79%)'),
 ('ONS','UHE Funil','Defluência máxima recente','≈ 590','m³/s','2026-12','Início de dezembro','observado','ons',12,'Leitura aproximada do gráfico'),
 ('ONS','UHE Paraibuna','Volume útil','≈ 55','%','2026-12-06','Diário','observado','ons',9,'Leitura aproximada do gráfico'),
 ('ONS','Reservatório equivalente','Curva de segurança 2027 — abril','54,3','%VU','2027-04','Curva 2027','restricao','ons',24,'Proposta para avaliação da ANA'),
 ('ONS','Reservatório equivalente','Curva de segurança 2027 — junho','47,9','%VU','2027-06','Curva 2027','restricao','ons',24,'2025–2026: 49,6%'),
 ('ONS','Reservatório equivalente','Curva de segurança 2027 — setembro','29,3','%VU','2027-09','Curva 2027','restricao','ons',24,'2025–2026: 30,2%'),
 ('ONS','Reservatório equivalente','Curva de segurança 2027 — novembro','16,4','%VU','2027-11','Curva 2027','restricao','ons',24,'2025–2026: 16,4%'),
 ('ONS','Reservatório equivalente','Curva de segurança 2027 — Nov-final','11,5','%VU','2027-11-30','Curva 2027','restricao','ons',24,'3º estágio da Res. Conjunta nº 1.382/2015'),
 ('ONS','UHE Jaguari','Transposição considerada na curva','5,13','m³/s','2027','Abr–Nov','cadastro','ons',21,'Valor máximo, todos os meses'),
 ('ONS','Bacia até Santa Cecília','Usos consuntivos considerados (Abr–Nov)','4,68','m³/s','2027','Média abr–nov','cadastro','ons',21,'Varia de 4,01 (abr) a 5,55 (nov)'),
]

# (título, cabeçalho, função(lk) -> linhas, nota)
ANNEX = [
 ('ONS — vazão natural em Santa Cecília (% MLT)', ['Mês','Vazão natural','Fonte'],
  lambda lk: [['Mai/26','69%',lk('ons',3)],['Jun/26','79%',lk('ons',3)],['Jul/26','78%',lk('ons',3)],['Ago/26','72%',lk('ons',3)],['Set/26','247%',lk('ons',3)],['Out/26','230%',lk('ons',3)],['Nov/26','<strong>239%</strong>',lk('ons',3)],['Dez/26 (até 08/12)','<strong>236%</strong>',lk('ons',3)]], ''),
 ('ONS — armazenamento em 06/12/2026', ['Reservatório','Volume útil','Natureza','Fonte'],
  lambda lk: [['Equivalente','<strong>65,49%</strong>','Valor rotulado',lk('ons',5)],['Jaguari','≈ 90%','Leitura do gráfico',lk('ons',11)],['Funil','75–80%','Leitura do gráfico',lk('ons',12)],['Santa Branca','≈ 69%','Leitura do gráfico',lk('ons',10)],['Paraibuna','≈ 55%','Leitura do gráfico',lk('ons',9)]], 'Valores aproximados foram lidos das curvas e não substituem os dados diários do ONS.'),
 ('ONS — curva de segurança para operação normal (%VU)', ['Mês','2026–2027','2025–2026 (lâmina de hoje)','Fonte'],
  lambda lk: [[m,a,b,lk('ons',25)] for m,a,b in [('Abr','54,3','56,1'),('Mai','53,3','55,0'),('Jun','47,9','49,6'),('Jul','42,5','43,9'),('Ago','36,2','37,4'),('Set','29,3','30,2'),('Out','22,6','23,4'),('Nov','16,4','16,4'),('Nov-final','11,5','11,6')]],
  'Na 116ª, a curva de 2026 foi apresentada com 57,7% em abril e 16,7% em novembro; ver Cruzamentos.'),
 ('CEMADEN — índice TSI, novembro de 2026', ['Recorte','TSI-3 (out → nov)','TSI-6 (out → nov)','Classe em novembro','Fonte'],
  lambda lk: [['Jaguari','1,91 → <strong>2,84</strong>','1,44 → <strong>2,08</strong>','Excepcional (3 e 6 meses)',lk('cemaden',5)+'; '+lk('cemaden',6)],['Santa Cecília','2,03 → <strong>2,84</strong>','0,57* → <strong>2,04</strong>','Excepcional (3 e 6 meses)',lk('cemaden',5)+'; '+lk('cemaden',6)],['Paraibuna','1,89 → <strong>2,80</strong>','0,65 → <strong>1,73</strong>','Excepcional (3) · extremo (6)',lk('cemaden',5)+'; '+lk('cemaden',6)],['Funil','2,07 → <strong>2,78</strong>','1,15 → <strong>1,95</strong>','Excepcional (3) · extremo (6)',lk('cemaden',5)+'; '+lk('cemaden',6)],['Santa Branca','1,78 → <strong>2,71</strong>','— (não consta no painel)','Excepcional (3)',lk('cemaden',6)],['Ilha dos Pombos','1,79 → <strong>2,53</strong>','1,08 ou 0,69* → <strong>1,65</strong>','Excepcional (3) · extremo (6)',lk('cemaden',5)+'; '+lk('cemaden',6)]],
  '* Valores de outubro do painel TSI-6 com ressalva de identificação; ver Cruzamentos.'),
 ('CEMADEN — chuva na bacia', ['Período','Observado / previsto','Referência','Fonte'],
  lambda lk: [['01/10 a 07/12','467,9 mm (observado)','Climatologia OND: 476,0 mm',lk('cemaden',4)],['01 a 07/12','57,6 mm (observado)','Climatologia de dezembro: 211,3 mm',lk('cemaden',4)],['08 a 15/12','~79 mm (GEFS)','—',lk('cemaden',11)],['08 a 22/12','<strong>~181 mm</strong> (GEFS)','Climatologia ≈ 140 mm',lk('cemaden',11)]], ''),
 ('INPE/INMET — previsões para a bacia', ['Produto','Período','Sinal','Fonte'],
  lambda lk: [['MONAN (diária)','09 a 11/12','Chuva em retorno; núcleos de 35–55 mm em 11/12',lk('inpe',8)],['BAM subsazonal','06–12/12','Anomalia positiva',lk('inpe',9)],['BAM subsazonal','13–19/12','Anomalia positiva',lk('inpe',9)],['BAM subsazonal','20–26/12','Anomalia negativa',lk('inpe',9)],['BAM subsazonal','27/12–02/01','Próximo da normal',lk('inpe',9)],['Multimodelo sazonal','DJF 2026/27','Chuva sem categoria dominante; temperatura acima',lk('inpe',12)]], ''),
]


def CATALOG(n_fig, n_cross, n_ind):
    return ('INPE/INMET, CEMADEN e ONS: excesso hídrico excepcional no TSI-3 dos seis recortes, armazenamento equivalente em 65,49%, Santa Cecília em 239% da MLT em novembro, '
            f'~181 mm previstos em 14 dias e curva de segurança 2027. {n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')
