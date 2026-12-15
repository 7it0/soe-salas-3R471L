"""Conteúdo editorial da 11ª Reunião em 2026 da Sala de Crise da Região Sul (15/12/2026).
Reunião anterior: regiao-sul/10a-2026-11-24/ (v1.1, consolidação documental após encerramento).
Layout e regras em build.py (padrão build.py + conteudo.py)."""

DATE_ISO = '2026-12-15'
DATE_LONG = '15 de dezembro de 2026'
H1 = '11ª Reunião em 2026 da Sala de Crise da Região Sul'
LEAD = 'Nota Técnica — Região Sul'
PAGE_TITLE = 'Região Sul · 11ª Sala de Crise · Nota Técnica'
META_DESC = '11ª Reunião em 2026 da Sala de Crise da Região Sul, 15/12/2026: Nota Técnica web com as apresentações de INMET, CEMADEN, ONS e SGB.'
PDFNAME = 'NT_RegiaoSul_11a_15-12-2026.pdf'
YOUTUBE = '<a href="https://www.youtube.com/@anagovbr" target="_blank" rel="noopener">canal da ANA no YouTube</a>'

SOURCES = {
 'inmet': ('INMET', 'SALA_CRISE_JFM_2027_INMET_V1.pdf'),
 'cemaden': ('CEMADEN', 'Cemaden-Região_SUL_151226_vf_1.pdf'),
 'ons': ('ONS', 'ONS_Bacias_do_Sul_-_2026_12_15.pdf'),
 'sgb': ('SGB', '2026_12_15_Sala_de_Crise_ANA_Sul_SGB.pdf'),
}
NOT_HOSTED = {}
INI = {'inmet': 'I', 'inpe': 'I', 'cemaden': 'C', 'ons': 'O', 'sgb': 'S', 'ana': 'A'}
NAVL = {'inmet': 'INMET', 'inpe': 'INPE', 'cemaden': 'CEMADEN', 'ons': 'ONS', 'sgb': 'SGB', 'ana': 'ANA'}
PENDING = ''

SECTIONS = [
 ('inmet', 'INMET — condições observadas e prognóstico climático JFM/2027', [
  'A chuva dos últimos 30 dias (15/11 a 14/12) foi muito volumosa no norte e noroeste do Rio Grande do Sul, no oeste de Santa Catarina e no noroeste do Paraná. Trinta estações automáticas somaram mais de 250 mm no período, com destaque para Porto Xavier/RS (429,4 mm), Santo Augusto/RS (401,5 mm), Cidade Gaúcha/PR (394 mm), Maringá/PR (384,8 mm) e Dionísio Cerqueira/SC (357,4 mm) [I, p. 5]. No acumulado de 90 dias, o oeste gaúcho, o oeste catarinense e o Paraná aparecem com os maiores totais do país [I, p. 4]. Novembro teve anomalia positiva no Paraná, em Santa Catarina e no norte gaúcho, e negativa no sul do Rio Grande do Sul [I, p. 3].',
  'Para 15 a 21/12, COSMO 7 km, GFS e o conjunto do GFS concentram a chuva no Paraná, em Santa Catarina e em São Paulo, com núcleos acima de 150 mm no Paraná nos modelos determinísticos; o Rio Grande do Sul recebe volumes menores na semana [I, p. 6]. Em 15 dias (até 30/12), o conjunto do GFS indica de 150 a mais de 250 mm no oeste de Santa Catarina, no Paraná e no norte gaúcho (leitura aproximada do mapa) [I, p. 7]. O Modo Anular Antártico está em fase negativa, com previsão de permanência negativa, padrão que favorece a passagem de sistemas frontais pelo Sul [I, p. 8].',
  'O Pacífico equatorial segue com aquecimento forte (anomalias acima de 3 °C na segunda quinzena de novembro), e o Atlântico junto ao Sul do Brasil também está mais quente que a média [I, p. 9]. Na rodada de 15/12 do CFSv2, o Niño 3.4 está perto do pico (≈ 3,5 °C) e cai para valores próximos de zero no fim do inverno de 2027 (leitura aproximada) [I, p. 22].',
  'A normal climatológica de chuva no Sul varia de 100 a 220 mm em dezembro, 120 a 260 mm em janeiro, 140 a 220 mm em fevereiro e 100 a 220 mm em março [I, p. 25]. O prognóstico do INMET para JFM/2027, atualizado em dezembro, indica chuva próxima ou acima da normal no Paraná e em Santa Catarina, com quadro misto no Rio Grande do Sul, e temperatura acima da média em quase todo o país [I, p. 29]. Os modelos internacionais (CFS, CAN, NMME, IRI e ECMWF) indicam chuva acima da normal no Sul em DJF e JFM, em linha com os anos análogos de El Niño forte (1973, 1983, 1988, 1998 e 2016) [I, pp. 30–32].',
  'A capa da apresentação identifica a reunião como “12ª Reunião da Sala de Crise da Região Sul”, enquanto as demais apresentações e a convocação tratam da 11ª reunião de 2026 [I, p. 1].'],
  [(3,'Anomalias mensais de chuva e temperatura — agosto a novembro de 2026','Novembro com anomalia positiva no PR, SC e norte do RS e negativa no sul gaúcho; temperatura acima da média na maior parte do país.'),
   (4,'Chuva acumulada nos últimos 30 e 90 dias — até 14/12','Maiores totais no oeste do RS, oeste de SC e PR.'),
   (5,'Estações com maior chuva — 15/11 a 14/12/2026','Trinta estações acima de 250 mm; Porto Xavier/RS lidera com 429,4 mm.'),
   (6,'Previsão de chuva para 15 a 21/12 — COSMO 7 km, GFS e GFS ensemble','Chuva concentrada no PR, SC e SP; RS com volumes menores na semana.'),
   (7,'GFS ensemble — chuva acumulada em 15 dias (até 30/12)','150 a mais de 250 mm no oeste de SC, PR e norte do RS (leitura aproximada).'),
   (8,'Modo Anular Antártico — observado e previsto','Fase negativa, com previsão de manutenção negativa.'),
   (9,'Anomalia de temperatura da superfície do mar — 16 a 30/11/2026','Pacífico equatorial com anomalias acima de 3 °C; Atlântico Sul aquecido junto à costa.'),
   (22,'Projeções do Niño 3.4 e do Niño 1+2 — CFSv2','Niño 3.4 perto do pico em dezembro e queda ao longo de 2027.'),
   (25,'Normais climatológicas de chuva — dezembro a março','Dezembro 100–220 mm; janeiro 120–260 mm; fevereiro 140–220 mm; março 100–220 mm.'),
   (29,'Prognóstico climático do INMET — JFM 2026/2027 (atualização de dezembro)','Chuva próxima ou acima da normal no PR e SC, quadro misto no RS; temperatura acima da média.'),
   (31,'Prognósticos de chuva para DJF 2026/2027 — INMET e modelos internacionais','IRI, CFS, CAN e composto de anos análogos com sinal úmido no Sul.'),
   (32,'Prognósticos de chuva para JFM 2027 — CFS, CAN, NMME, ECMWF e IRI','Sinal úmido no Sul do Brasil na maioria dos modelos.')]),
 ('cemaden', 'CEMADEN — monitoramento e previsões hidrometeorológicas', [
  'Nos últimos 30 dias (14/11 a 14/12), o Paraná, Santa Catarina e o norte do Rio Grande do Sul receberam de 150 a mais de 300 mm, com anomalia de +50 a +200 mm; o sul gaúcho ficou abaixo da média, com acumulados de 20 a 80 mm [C, p. 2]. No ano hidrológico (01/10 a 14/12), o contraste se mantém: 400 a 800 mm no norte da região e déficit no sul do Rio Grande do Sul (leitura aproximada dos mapas) [C, p. 3].',
  'O GEFS (rodada de 15/12) concentra a chuva da primeira semana (15 a 22/12) no Paraná, Santa Catarina e São Paulo, com 60 a 100 mm e anomalia positiva; na segunda semana (23 a 29/12), o eixo passa para o Rio Grande do Sul, com 60 a mais de 100 mm e anomalia positiva [C, pp. 4–5]. Em 14 dias, a média do conjunto prevê 161 mm no Paranapanema, 158 mm em Itaipu, 178 mm no Iguaçu, 151 mm no Uruguai e 148 mm no Jacuí, todos acima da climatologia do período [C, pp. 6–8]. No Uruguai e no Jacuí, quase toda a chuva prevista cai depois de 20/12 [C, p. 8]. Para a 3ª e a 4ª semanas (28/12 a 11/01), CFS e ECMWF indicam sinal úmido no Sul [C, p. 9].',
  'O modelo hidrológico MHD (14 a 24/12) prevê picos de cota por volta de 16–17/12 em Iraí, Jaguari, São Borja e Dona Francisca; em São Borja, a faixa de membros supera a linha de inundação (leitura aproximada) [C, p. 10]. Na previsão de vazão natural de 30 dias (12/12 a 11/01), Foz do Chapecó, Porto Lucena, Salto Pilão e Passo Real têm pico na segunda quinzena de dezembro e recessão em seguida, acima do esperado para o período [C, p. 11].',
  'O El Niño está em +2,5 °C (09/12). Na atualização de 10/12, o CPC/NOAA reduziu para 1 em 4 a chance de um evento histórico (RONI ≥ 2,5 °C) em NDJ, com faixa de 90% entre ≈ 2,0 e 2,7 °C, e prevê enfraquecimento ao longo do primeiro semestre de 2027 [C, pp. 13–14]. Os multimodelos europeu, norte-americano e da OMM indicam chuva acima da normal no Sul em JFM [C, p. 15].'],
  [(2,'Chuva acumulada e anomalia — 14/11 a 14/12/2026','Norte da região muito úmido; sul do RS abaixo da média.'),
   (3,'Chuva acumulada e anomalia — ano hidrológico (01/10 a 14/12)','Contraste entre o norte úmido e o sul gaúcho com déficit.'),
   (4,'GEFS — chuva e anomalia na 1ª semana (15 a 22/12)','60 a 100 mm no PR, SC e SP; anomalia positiva.'),
   (5,'GEFS — chuva e anomalia na 2ª semana (23 a 29/12)','Eixo da chuva no RS; anomalia positiva.'),
   (6,'GEFS — chuva prevista na bacia do Paranapanema (14 dias)','161 mm até 29/12.'),
   (7,'GEFS — chuva prevista nas bacias de Itaipu e do Iguaçu (14 dias)','158 mm em Itaipu e 178 mm no Iguaçu.'),
   (8,'GEFS — chuva prevista nas bacias do Uruguai e do Jacuí (14 dias)','151 mm no Uruguai e 148 mm no Jacuí, concentrados depois de 20/12.'),
   (9,'Tendência para a 3ª e 4ª semanas — CFS e ECMWF','Sinal úmido no Sul entre 28/12 e 11/01.'),
   (10,'MHD — previsão de cota em 10 dias (14 a 24/12)','Picos perto de 16–17/12; São Borja com membros acima da inundação.'),
   (11,'MHD — previsão de vazão natural em 30 dias (12/12 a 11/01)','Pico na segunda quinzena de dezembro e recessão.'),
   (13,'Status do El Niño — anomalia de TSM em 09/12','Niño em +2,5 °C.'),
   (14,'CPC/NOAA — perspectiva oficial do ENSO (10/12)','Chance de evento histórico reduzida para 1 em 4 em NDJ.'),
   (15,'Previsão sazonal multimodelo de chuva — JFM 2027','Sinal úmido no Sul nos três conjuntos.')]),
 ('ons', 'ONS — condições hidrológicas e armazenamento no Subsistema Sul', [
  'Com dados até 13/12, a energia natural afluente de dezembro está em 235% da MLT no Taquari-Antas, 199% no Iguaçu, 196% no Uruguai, 168% no Jacuí, 165% no Ijuí e 146% no Capivari [O, p. 5]. Todas seguem acima da média, mas recuaram em relação a novembro, quando o Uruguai passou de 380% da MLT (leitura aproximada do gráfico).',
  'Os armazenamentos estão altos no Iguaçu e no Uruguai: G. B. Munhoz com 92% e Salto Santiago com 88% do volume útil; Barra Grande com 89% no gráfico e 90% no diagrama; Machadinho com 78% no gráfico, 79% no diagrama e 80% no gráfico de operação; Passo Fundo com 75%; Campos Novos com 73%; e Itá com 55%. No Jacuí, Passo Real está em 63% e Ernestina em 107% [O, pp. 6, 10, 13–14, 17].',
  'As vazões até 13/12 mostram defluências próximas ou acima das afluências: G. B. Munhoz recebia 878 m³/s e liberava 920 m³/s; Salto Santiago, 1.378 e 1.355 m³/s; Barra Grande, 149 e 278 m³/s; Machadinho, 774 e 950 m³/s; Itá, 1.073 e 1.299 m³/s; Passo Fundo, 50 e 64 m³/s; Passo Real, 375 e 354 m³/s [O, pp. 10, 13–14, 17].',
  'Os cenários de vazão natural com o ECMWF indicam nova subida a partir de 16/12: a mediana chega a ≈ 2.600 m³/s em Baixo Iguaçu, ≈ 2.900 m³/s em Foz do Chapecó e ≈ 870 m³/s em Dona Francisca, com caudas superiores bem mais altas (leitura aproximada) [O, pp. 11, 15, 18]. Seguem válidas as restrições do PAPC: 17.000 e 19.000 m³/s em Salto Santiago, 2.400 m³/s em Passo Real e 1.450 m³/s em Dona Francisca de novembro a abril; no Uruguai não há restrição de defluência máxima [O, pp. 9, 12, 16].'],
  [(5,'Energia natural afluente nas bacias da Região Sul — até 13/12','Todas acima da MLT em dezembro, mas abaixo do pico de novembro.'),
   (6,'Evolução dos armazenamentos nos principais reservatórios','Iguaçu e Uruguai perto de 90%; Passo Real em 63%; Ernestina em 107%.'),
   (7,'Balanço energético dos subsistemas','Geração hidráulica predominante no Sul no segundo semestre.'),
   (10,'Bacia do Iguaçu — operação dos reservatórios','G. B. Munhoz 92% e Salto Santiago 88% do volume útil.'),
   (11,'Bacia do Iguaçu — cenários de vazão natural em Baixo Iguaçu','Mediana com nova subida a partir de 16/12.'),
   (13,'Bacia do Uruguai — operação de Barra Grande e Machadinho','Defluência acima da afluência nos dois reservatórios.'),
   (14,'Bacia do Uruguai — operação de Itá e Passo Fundo','Itá com 55% e Passo Fundo com 75% do volume útil.'),
   (15,'Bacia do Uruguai — cenários de vazão natural em Foz do Chapecó','Mediana com pico perto de 19/12.'),
   (16,'Bacias do Jacuí e Taquari-Antas — restrições de defluência','Passo Real 2.400 m³/s; Dona Francisca 1.450 m³/s (nov–abr).'),
   (17,'Bacia do Jacuí — operação de Passo Real','Volume útil em 63%; afluência 375 m³/s e defluência 354 m³/s.'),
   (18,'Bacia do Jacuí — cenários de vazão natural em Dona Francisca','Mediana com pico perto de 19/12.'),
   (19,'Capivari e Itajaí — cenários em G. P. Souza e Salto Pilão','Subida moderada da mediana e caudas altas.')]),
 ('sgb', 'SGB — sistemas de alerta hidrológico do Caí, Taquari, Guaíba e Uruguai', [
  'O SGB já emitiu mais de 290 boletins de alerta hidrológico em 2026 nos quatro sistemas que opera no Sul [S, p. 2]. Na situação de 15/12, o sistema Uruguai tem pontos em inundação e alerta no médio curso; Taquari e Guaíba têm pontos em atenção; o Caí está normal [S, p. 3]. Nas últimas 96 horas, choveu de 100 a mais de 200 mm no médio e alto Uruguai e de 30 a 95 mm na bacia do Guaíba [S, p. 4]. No mapa de percentis, as estações do Uruguai e do norte gaúcho estão nas faixas mais altas para o dia [S, p. 5].',
  'No Guaíba, a Usina do Gasômetro marcava 39 cm às 7h15 de 15/12, em situação normal [S, p. 8].',
  'Nos cotagramas emitidos em 15/12 às 9h, Passo São Borja subiu de ≈ 4 m em 14/12 para acima da cota de inundação (≈ 9 m) em 15/12, com pico previsto de ≈ 10,5 m entre 16 e 17/12 e volta para baixo da inundação por volta de 19/12; Uruguaiana deve passar da cota de inundação (≈ 8,5 m) a partir de 16/12, com pico de ≈ 10 m perto de 18/12 e permanência acima da inundação até ≈ 21/12. Itapiranga teve pico de ≈ 6,3 m em 15/12, acima do alerta e abaixo da inundação, e está em recessão (leituras aproximadas dos gráficos) [S, p. 10].',
  'Na bacia do Guaíba, Estrela (Taquari) está perto da cota de atenção (≈ 15 m) e Passo Montenegro (Caí) abaixo dela; os cenários com ICON e ETA voltam a subir a partir de 20 a 23/12, com Passo Montenegro passando do alerta no ICON e da inundação no ETA em 24–25/12. O Gasômetro segue abaixo da atenção em todos os cenários [S, p. 10]. Os acumulados observados em 120 horas chegaram a 98 mm nas bacias de São Borja e Uruguaiana [S, p. 10].'],
  [(3,'Situação dos sistemas de alerta em 15/12/2026','Uruguai com pontos em inundação e alerta; Taquari e Guaíba com pontos em atenção.'),
   (4,'Chuva observada em 48 e 96 horas — SAH Guaíba e Uruguai','Até mais de 200 mm em 96 h no médio e alto Uruguai.'),
   (5,'Mapa de percentis do nível — 15/12/2026','Estações do Uruguai e do norte gaúcho nas faixas mais altas para o dia.'),
   (8,'SAH Guaíba — nível no Gasômetro','39 cm em 15/12, 7h15; situação normal.'),
   (9,'SAH Uruguai — níveis observados em Itapiranga, Uruguaiana e Alegrete','Subidas recentes no Uruguai.'),
   (10,'Prognósticos de nível — SAH Guaíba e SAH Uruguai (15/12, 9h)','São Borja acima da inundação; Uruguaiana passa da inundação a partir de 16/12.')]),
]

EXEC_TITLE = 'Rio Uruguai em inundação em São Borja e com cheia prevista em Uruguaiana a partir de 16/12; nova rodada de chuva forte no Sul até o fim do mês'
EXEC_PARAS = [
 'O ponto central da reunião é o rio Uruguai. Depois de 100 a mais de 200 mm em 96 horas no médio e alto curso [S, p. 4], Passo São Borja já está acima da cota de inundação, com pico previsto de ≈ 10,5 m entre 16 e 17/12; Uruguaiana deve passar da inundação a partir de 16/12, com pico de ≈ 10 m perto de 18/12 e permanência acima da cota até ≈ 21/12 (leituras aproximadas) [S, p. 10]. O MHD do CEMADEN converge, com membros acima da inundação em São Borja [C, p. 10].',
 'A chuva dos últimos 30 dias foi muito alta no norte do Rio Grande do Sul, no oeste de Santa Catarina e no Paraná, com estações acima de 400 mm, enquanto o sul gaúcho segue abaixo da média [I, p. 5; C, p. 2]. Os reservatórios estão altos no Iguaçu e no Uruguai (G. B. Munhoz 92%, Salto Santiago 88%, Barra Grande 89–90%), e a ENA de dezembro segue acima da média em todas as bacias, entre 146% e 235% da MLT [O, pp. 5–6].',
 'Há nova rodada de chuva: o GEFS prevê de 148 a 178 mm em 14 dias nas bacias do Sul, acima da climatologia, primeiro no Paraná e em Santa Catarina (15 a 22/12) e depois no Rio Grande do Sul (23 a 29/12) [C, pp. 4–8]. Os cenários do ONS e do SGB indicam nova subida de vazões e níveis a partir de 20/12 no Iguaçu, no Uruguai e no Jacuí/Guaíba [O, pp. 11, 15, 18; S, p. 10].',
 'No sazonal, o El Niño (+2,5 °C) está perto do pico; o CPC reduziu para 1 em 4 a chance de evento histórico [C, pp. 13–14]. INMET, CEMADEN e os modelos internacionais indicam chuva acima ou próxima da normal no Sul em JFM/2027 [I, pp. 29–32; C, p. 15].']
METRICS = [
 ('Passo São Borja · pico previsto', '≈ 10,5 m', 'SGB · 16–17/12 · inundação ≈ 9 m'),
 ('Uruguaiana · pico previsto', '≈ 10 m', 'SGB · ≈ 18/12 · inundação ≈ 8,5 m'),
 ('GEFS 14 dias · Uruguai / Jacuí', '151 / 148 mm', 'CEMADEN · rodada 15/12'),
 ('ENA dezembro · Uruguai', '196% MLT', 'ONS · até 13/12'),
]

COMP_TITLE = 'Comparação com a 10ª reunião (24/11/2026)'
COMP_HEAD = ['Indicador', '10ª · 24/11', '11ª · 15/12', 'Leitura']
PREV = [
 ('ENA · Uruguai / Iguaçu / Jacuí / Capivari', '385 / 290 / 229 / 216% MLT (nov., até 22/11) [10ª, O, p. 5]', 'ons', 5, '196 / 199 / 168 / 146% MLT (dez., até 13/12)', 'Afluências recuam, mas seguem acima da média'),
 ('G. B. Munhoz · volume útil', '89% [10ª, O, p. 10]', 'ons', 10, '92%', 'Subiu'),
 ('Salto Santiago · volume útil', '75% [10ª, O, p. 10]', 'ons', 10, '88%', 'Subiu 13 p.p.'),
 ('Barra Grande · volume útil', '92% [10ª, O, p. 13]', 'ons', 13, '89% (gráfico) / 90% (diagrama)', 'Estável'),
 ('Machadinho · volume útil', '71% [10ª, O, p. 13]', 'ons', 13, '78% / 79% / 80% (três rótulos)', 'Subiu'),
 ('Itá · volume útil', '63% [10ª, O, p. 14]', 'ons', 14, '55%', 'Caiu'),
 ('Passo Fundo · volume útil', '68% / 69% [10ª, O, pp. 6, 13]', 'ons', 14, '75%', 'Subiu'),
 ('Passo Real · volume útil', '66% [10ª, O, p. 17]', 'ons', 17, '63%', 'Estável'),
 ('Ernestina · volume útil', '114% [10ª, O, p. 17]', 'ons', 17, '107%', 'Segue acima de 100%'),
 ('GEFS 14 dias · Uruguai', '118 mm (rodada 24/11) [10ª, C, p. 12]', 'cemaden', 8, '151 mm (rodada 15/12)', 'Previsão mais úmida'),
 ('GEFS 14 dias · Jacuí', '65 mm, abaixo da climatologia [10ª, C, p. 12]', 'cemaden', 8, '148 mm, acima da climatologia', 'Mudança de sinal'),
 ('GEFS 14 dias · Iguaçu / Itaipu / Paranapanema', '157 / 157 / 149 mm [10ª, C, pp. 10–11]', 'cemaden', 7, '178 / 158 / 161 mm', 'Mais chuva prevista no Iguaçu'),
 ('Guaíba no Gasômetro', '45 cm (24/11, 8h15) [10ª, S, p. 8]', 'sgb', 8, '39 cm (15/12, 7h15)', 'Normal'),
 ('Rio Uruguai em São Borja e Uruguaiana', 'Cenários de 23/11 com inundação em 27–30/11 [10ª, S, p. 10]', 'sgb', 10, 'São Borja acima da inundação; Uruguaiana com inundação prevista a partir de 16/12', 'Novo evento de cheia; confirmar com o SGB se o de novembro se realizou'),
]
def COMP_ROWS(lk):
    return [[ind, prev, f'<strong>{cur}</strong> ' + lk(k, p), leit] for ind, prev, k, p, cur, leit in PREV if cur and k in SOURCES]
COMP_NOTE = '<p class="small">Valores da 10ª conforme a <a href="../10a-2026-11-24/index.html">NT de 24/11/2026</a>. Datas de referência distintas entre instituições foram preservadas; leituras de gráfico marcadas com ≈.</p>'

CROSS_PARAS = [
 'Convergência no rio Uruguai: a chuva de 100 a mais de 200 mm em 96 horas no médio e alto curso (SGB), os totais acima de 300 mm em 30 dias no noroeste gaúcho e oeste catarinense (INMET) e o MHD do CEMADEN apontam para o mesmo quadro — cheia em curso em São Borja e prevista em Uruguaiana entre 16 e 21/12.',
 'Atenção operacional: o Uruguai não tem restrição de defluência máxima no PAPC, e Itá, Machadinho e Barra Grande já liberam mais do que recebem. A nova chuva prevista para depois de 20/12 (GEFS 151 mm em 14 dias) pode encontrar o rio ainda alto a jusante.',
 'Mudança de sinal no Jacuí: na reunião anterior o GEFS previa 65 mm em 14 dias, abaixo da climatologia; agora prevê 148 mm, acima dela, concentrados depois de 20/12. Os cenários do SGB para Passo Montenegro e do ONS para Dona Francisca também sobem na mesma janela.',
 'Divergências documentais: a capa do INMET cita a 12ª reunião; o ONS traz três rótulos diferentes para Machadinho (78%, 79% e 80%) e dois para Barra Grande (89% e 90%). Os valores ficam registrados, com pedido de confirmação.']
CROSS = [
 ('Cheia do Uruguai', 'SGB: São Borja acima da inundação (≈ 9 m) com pico ≈ 10,5 m em 16–17/12; Uruguaiana passa da inundação a partir de 16/12 [S, p. 10].', 'CEMADEN: MHD com membros acima da inundação em São Borja perto de 16–17/12 [C, p. 10].', 'Convergência', 'Dois modelos independentes indicam o mesmo pico.'),
 ('Chuva observada no Uruguai', 'SGB: 100 a mais de 200 mm em 96 h no médio e alto Uruguai [S, p. 4].', 'INMET: Porto Xavier 429,4 mm, Santo Augusto 401,5 mm e São Luiz Gonzaga 349,2 mm em 30 dias [I, p. 5].', 'Diferença de escala', 'Janelas diferentes (96 h × 30 dias) com o mesmo sinal.'),
 ('Operação no Uruguai', 'ONS: Machadinho 774 → 950 m³/s, Itá 1.073 → 1.299 m³/s e Barra Grande 149 → 278 m³/s (afluência → defluência) [O, pp. 13–14].', 'ONS: sem restrição de defluência máxima no Uruguai no PAPC [O, p. 12].', 'Atenção operacional', 'Defluências acima das afluências durante a cheia a jusante; acompanhar a operação na nova chuva.'),
 ('Chuva prevista × cenários de vazão', 'CEMADEN: GEFS 151 mm no Uruguai, 178 mm no Iguaçu e 148 mm no Jacuí em 14 dias [C, pp. 7–8].', 'ONS: medianas sobem a partir de 16/12 em Baixo Iguaçu, Foz do Chapecó e Dona Francisca [O, pp. 11, 15, 18].', 'Convergência', 'Nova onda de vazões na segunda quinzena.'),
 ('Jacuí e Guaíba', 'CEMADEN (10ª): GEFS 65 mm no Jacuí, abaixo da climatologia [10ª, C, p. 12]; agora 148 mm [C, p. 8].', 'SGB: Passo Montenegro passa do alerta no ICON e da inundação no ETA em 24–25/12; Gasômetro normal em todos os cenários [S, p. 10].', 'Atenção operacional', 'Sinal mudou de seco para úmido; respeitar a restrição de 1.450 m³/s em Dona Francisca.'),
 ('Contraste norte × sul do RS', 'CEMADEN: sul gaúcho abaixo da média em 30 dias e no ano hidrológico [C, pp. 2–3].', 'INMET: anomalia negativa de novembro no sul do RS [I, p. 3].', 'Convergência', 'Excesso não é homogêneo na região.'),
 ('El Niño', 'CEMADEN: +2,5 °C (09/12); CPC reduz para 1 em 4 a chance de evento histórico em NDJ [C, pp. 13–14].', 'INMET: CFSv2 com Niño 3.4 perto do pico (≈ 3,5 °C) e queda em 2027 [I, p. 22].', 'Diferença de escala', 'Índices diferentes (TSM diária, RONI trimestral, CFSv2 mensal).'),
 ('Sazonal JFM', 'INMET: chuva próxima ou acima da normal no PR e SC, mista no RS [I, p. 29].', 'CEMADEN: multimodelos europeu, norte-americano e da OMM úmidos no Sul [C, p. 15].', 'Convergência', 'Sinal úmido predominante no Sul.'),
 ('Número da reunião', 'INMET: capa cita a “12ª Reunião da Sala de Crise da Região Sul” [I, p. 1].', 'SGB e ONS: 11ª Reunião em 2026 [S, p. 1; O, p. 1].', 'Divergência documental', 'Adotada a 11ª; confirmar com o INMET.'),
 ('Volume útil de Machadinho e Barra Grande', 'ONS: Machadinho 78% no gráfico de evolução e 80% no gráfico de operação [O, pp. 6, 13].', 'ONS: Machadinho 79% e Barra Grande 90% nos diagramas; Barra Grande 89% no gráfico [O, pp. 6, 13].', 'Divergência documental', 'Datas de corte próximas; confirmar o valor de referência.'),
]
FOLLOW = [
 ('SGB', 'Acompanhar as novas emissões para Passo São Borja e Uruguaiana (pico previsto entre 16 e 18/12) e informar se os cenários de inundação de 27–30/11, da reunião anterior, se realizaram.'),
 ('ONS', 'Informar a estratégia de defluência de Itá, Machadinho e Barra Grande durante a cheia a jusante e na chuva prevista para depois de 20/12.'),
 ('CEMADEN / SGB', 'Comparar na próxima reunião o pico do MHD em São Borja com o observado pelo SGB.'),
 ('ONS / SGB', 'Acompanhar Dona Francisca (restrição de 1.450 m³/s) e Passo Montenegro na chuva prevista para 23 a 29/12 no Rio Grande do Sul.'),
 ('INMET', 'Confirmar o número da reunião na capa da apresentação (12ª × 11ª).'),
 ('ONS', 'Confirmar o volume útil de referência de Machadinho (78%, 79% ou 80%) e de Barra Grande (89% ou 90%).'),
]

IND = [
 ('INMET','Porto Xavier/RS','Chuva acumulada','429,4','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação B837'),
 ('INMET','Santo Augusto/RS','Chuva acumulada','401,5','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A805'),
 ('INMET','Cidade Gaúcha/PR','Chuva acumulada','394','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A869'),
 ('INMET','Maringá/PR','Chuva acumulada','384,8','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A835'),
 ('INMET','Dionísio Cerqueira/SC','Chuva acumulada','357,4','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A848'),
 ('INMET','São Luiz Gonzaga/RS','Chuva acumulada','349,2','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A852'),
 ('INMET','Chapecó/SC','Chuva acumulada','324','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A895'),
 ('INMET','Passo Fundo/RS','Chuva acumulada','280,5','mm','2026-12-14','15/11–14/12','observado','inmet',5,'Estação A839'),
 ('INMET','Região Sul','Normal de chuva — dezembro','100 a 220','mm','1991-2020','Mensal','historico','inmet',25,''),
 ('INMET','Região Sul','Normal de chuva — janeiro','120 a 260','mm','1991-2020','Mensal','historico','inmet',25,''),
 ('INMET','Região Sul','Normal de chuva — fevereiro','140 a 220','mm','1991-2020','Mensal','historico','inmet',25,''),
 ('INMET','Região Sul','Normal de chuva — março','100 a 220','mm','1961-1990','Mensal','historico','inmet',25,''),
 ('INMET','Pacífico equatorial','Niño 3.4 (CFSv2) — valor perto do pico','3,5','°C','2026-12-15','Mensal','previsao','inmet',22,'Leitura aproximada do gráfico'),
 ('INMET','Região Sul','Prognóstico de chuva JFM/2027','próxima ou acima da normal no PR e SC; mista no RS','—','2026-12','JFM 2027','previsao','inmet',29,'Atualização de dezembro'),
 ('CEMADEN','Bacia do Paranapanema','Chuva prevista em 14 dias (GEFS)','161','mm','2026-12-15','15–29/12','previsao','cemaden',6,''),
 ('CEMADEN','Bacia de Itaipu','Chuva prevista em 14 dias (GEFS)','158','mm','2026-12-15','15–29/12','previsao','cemaden',7,''),
 ('CEMADEN','Bacia do Iguaçu','Chuva prevista em 14 dias (GEFS)','178','mm','2026-12-15','15–29/12','previsao','cemaden',7,''),
 ('CEMADEN','Bacia do Uruguai','Chuva prevista em 14 dias (GEFS)','151','mm','2026-12-15','15–29/12','previsao','cemaden',8,'Maior parte depois de 20/12'),
 ('CEMADEN','Bacia do Jacuí','Chuva prevista em 14 dias (GEFS)','148','mm','2026-12-15','15–29/12','previsao','cemaden',8,'Maior parte depois de 20/12'),
 ('CEMADEN','Pacífico equatorial','Anomalia de TSM (El Niño)','2,5','°C','2026-12-09','Diário','indice_diagnostico','cemaden',13,'NOAA Coral Reef Watch'),
 ('CEMADEN','Pacífico equatorial','Chance de evento histórico (RONI ≥ 2,5 °C) em NDJ','25','%','2026-12-10','NDJ','previsao','cemaden',14,'CPC/NOAA; faixa de 90%: 2,0 a 2,7 °C'),
 ('ONS','Bacia do Taquari-Antas','ENA','235','% MLT','2026-12-13','Dezembro parcial','observado','ons',5,''),
 ('ONS','Bacia do Iguaçu','ENA','199','% MLT','2026-12-13','Dezembro parcial','observado','ons',5,''),
 ('ONS','Bacia do Uruguai','ENA','196','% MLT','2026-12-13','Dezembro parcial','observado','ons',5,''),
 ('ONS','Bacia do Jacuí','ENA','168','% MLT','2026-12-13','Dezembro parcial','observado','ons',5,''),
 ('ONS','Bacia do Ijuí','ENA','165','% MLT','2026-12-13','Dezembro parcial','observado','ons',5,''),
 ('ONS','Bacia do Capivari','ENA','146','% MLT','2026-12-13','Dezembro parcial','observado','ons',5,''),
 ('ONS','UHE G. B. Munhoz','Volume útil','92','%VU','2026-12-13','IPDO','observado','ons',10,''),
 ('ONS','UHE Salto Santiago','Volume útil','88','%VU','2026-12-13','IPDO','observado','ons',10,''),
 ('ONS','UHE Segredo','Volume útil','85','%VU','2026-12-13','IPDO','observado','ons',10,''),
 ('ONS','UHE Santa Clara PR','Volume útil','102','%VU','2026-12-13','IPDO','observado','ons',10,'Percentual reproduzido da fonte'),
 ('ONS','UHE Barra Grande','Volume útil','90','%VU','2026-12-13','IPDO','observado','ons',13,'89% no gráfico da p. 6'),
 ('ONS','UHE Machadinho','Volume útil','79','%VU','2026-12-13','IPDO','observado','ons',13,'78% (p. 6) e 80% (gráfico p. 13)'),
 ('ONS','UHE Campos Novos','Volume útil','73','%VU','2026-12-13','IPDO','observado','ons',13,''),
 ('ONS','UHE Passo Fundo','Volume útil','75','%VU','2026-12-13','IPDO','observado','ons',14,''),
 ('ONS','UHE Itá','Volume útil','55','%VU','2026-12-13','Diário','observado','ons',14,'Rótulo do gráfico'),
 ('ONS','UHE Passo Real','Volume útil','63','%VU','2026-12-13','IPDO','observado','ons',17,''),
 ('ONS','UHE Ernestina','Volume útil','107','%VU','2026-12-13','IPDO','observado','ons',17,'Percentual reproduzido da fonte'),
 ('ONS','UHE G. B. Munhoz','Afluência','878','m³/s','2026-12-13','Diário','observado','ons',10,''),
 ('ONS','UHE G. B. Munhoz','Defluência','920','m³/s','2026-12-13','Diário','observado','ons',10,''),
 ('ONS','UHE Salto Santiago','Afluência','1.378','m³/s','2026-12-13','Diário','observado','ons',10,''),
 ('ONS','UHE Salto Santiago','Defluência','1.355','m³/s','2026-12-13','Diário','observado','ons',10,''),
 ('ONS','UHE Barra Grande','Afluência','149','m³/s','2026-12-13','Diário','observado','ons',13,''),
 ('ONS','UHE Barra Grande','Defluência','278','m³/s','2026-12-13','Diário','observado','ons',13,''),
 ('ONS','UHE Machadinho','Afluência','774','m³/s','2026-12-13','Diário','observado','ons',13,''),
 ('ONS','UHE Machadinho','Defluência','950','m³/s','2026-12-13','Diário','observado','ons',13,''),
 ('ONS','UHE Itá','Afluência','1.073','m³/s','2026-12-13','Diário','observado','ons',14,''),
 ('ONS','UHE Itá','Defluência','1.299','m³/s','2026-12-13','Diário','observado','ons',14,''),
 ('ONS','UHE Passo Fundo','Afluência','50','m³/s','2026-12-13','Diário','observado','ons',14,''),
 ('ONS','UHE Passo Fundo','Defluência','64','m³/s','2026-12-13','Diário','observado','ons',14,''),
 ('ONS','UHE Passo Real','Afluência','375','m³/s','2026-12-13','Diário','observado','ons',17,''),
 ('ONS','UHE Passo Real','Defluência','354','m³/s','2026-12-13','Diário','observado','ons',17,''),
 ('ONS','Baixo Iguaçu','Vazão natural — pico da mediana','2.600','m³/s','2026-12-20','Cenário ECMWF','simulacao','ons',11,'Leitura aproximada do gráfico'),
 ('ONS','Foz do Chapecó','Vazão natural — pico da mediana','2.900','m³/s','2026-12-19','Cenário ECMWF','simulacao','ons',15,'Leitura aproximada do gráfico'),
 ('ONS','Dona Francisca','Vazão natural — pico da mediana','870','m³/s','2026-12-19','Cenário ECMWF','simulacao','ons',18,'Leitura aproximada do gráfico'),
 ('ONS','UHE Salto Santiago','Defluência máxima (ponte BR-158)','17.000','m³/s','—','Permanente','restricao','ons',9,'PAPC'),
 ('ONS','UHE Salto Santiago','Defluência máxima (casa de força)','19.000','m³/s','—','Permanente','restricao','ons',9,'PAPC'),
 ('ONS','UHE Passo Real','Defluência máxima','2.400','m³/s','—','Permanente','restricao','ons',16,'Proteção da casa de força da UHE Jacuí'),
 ('ONS','UHE Dona Francisca','Defluência máxima sazonal','1.450','m³/s','—','Novembro a abril','restricao','ons',16,'Proteção da produção de arroz'),
 ('SGB','Região Sul','Boletins de alerta hidrológico emitidos em 2026','> 290','boletins','2026-12-15','2026','cadastro','sgb',2,'Caí, Taquari, Uruguai e Guaíba'),
 ('SGB','Usina do Gasômetro (Guaíba)','Nível','39','cm','2026-12-15','07h15','observado','sgb',8,'Situação normal'),
 ('SGB','Passo São Borja (75780000)','Nível — pico previsto','10,5','m','2026-12-16','Emissão 15/12, 9h','previsao','sgb',10,'Inundação ≈ 9 m; leitura aproximada'),
 ('SGB','Uruguaiana (77150000)','Nível — pico previsto','10','m','2026-12-18','Emissão 15/12, 9h','previsao','sgb',10,'Inundação ≈ 8,5 m; leitura aproximada'),
 ('SGB','Itapiranga (74329000)','Nível — pico observado','6,3','m','2026-12-15','Emissão 15/12, 9h','observado','sgb',10,'Acima do alerta (≈ 6 m), abaixo da inundação (≈ 7,3 m); leitura aproximada'),
 ('SGB','Bacias de São Borja e Uruguaiana','Chuva observada em 120 h','98','mm','2026-12-15','120 h','observado','sgb',10,''),
]

ANNEX = [
 ('Rio Uruguai — níveis e prognósticos do SGB (emissão de 15/12, 9h)', ['Estação','Situação','Pico previsto','Cota de inundação','Fonte'],
  lambda lk: [['Passo São Borja (75780000)','Acima da inundação','<strong>≈ 10,5 m</strong> em 16–17/12','≈ 9 m',lk('sgb',10)],
              ['Uruguaiana (77150000)','Em subida','<strong>≈ 10 m</strong> perto de 18/12','≈ 8,5 m',lk('sgb',10)],
              ['Itapiranga (74329000)','Recessão após pico de ≈ 6,3 m','Nova subida em alguns cenários em 20–21/12','≈ 7,3 m',lk('sgb',10)]],
  'Leituras aproximadas dos cotagramas. Cenários dependem da chuva de cada modelo.'),
 ('Armazenamento e vazões dos reservatórios — ONS (até 13/12)', ['Reservatório','VU','Afluência','Defluência','Fonte'],
  lambda lk: [['G. B. Munhoz','92%','878 m³/s','920 m³/s',lk('ons',10)],['Salto Santiago','88%','1.378 m³/s','1.355 m³/s',lk('ons',10)],
              ['Barra Grande','89% / 90%','149 m³/s','278 m³/s',lk('ons',13)],['Machadinho','78% / 79% / 80%','774 m³/s','950 m³/s',lk('ons',13)],
              ['Itá','55%','1.073 m³/s','1.299 m³/s',lk('ons',14)],['Passo Fundo','75%','50 m³/s','64 m³/s',lk('ons',14)],
              ['Passo Real','63%','375 m³/s','354 m³/s',lk('ons',17)],['Ernestina','107%','—','—',lk('ons',17)]],
  'Valores múltiplos indicam rótulos diferentes na mesma apresentação. O traço não significa vazão nula.'),
 ('Chuva prevista em 14 dias por bacia — GEFS (rodada de 15/12)', ['Bacia','Previsão','Rodada da 10ª (24/11)','Fonte'],
  lambda lk: [['Paranapanema','<strong>161 mm</strong>','149 mm',lk('cemaden',6)],['Itaipu','<strong>158 mm</strong>','157 mm',lk('cemaden',7)],
              ['Iguaçu','<strong>178 mm</strong>','157 mm',lk('cemaden',7)],['Uruguai','<strong>151 mm</strong>','118 mm',lk('cemaden',8)],['Jacuí','<strong>148 mm</strong>','65 mm',lk('cemaden',8)]],
  'Média do conjunto GEFS; todas as bacias acima da climatologia do período.'),
 ('Energia natural afluente — dezembro (até 13/12)', ['Bacia','ENA','Fonte'],
  lambda lk: [['Taquari-Antas','235% MLT',lk('ons',5)],['Iguaçu','199% MLT',lk('ons',5)],['Uruguai','196% MLT',lk('ons',5)],['Jacuí','168% MLT',lk('ons',5)],['Ijuí','165% MLT',lk('ons',5)],['Capivari','146% MLT',lk('ons',5)]],
  'MLT 1931–2022.'),
]


def CATALOG(n_fig, n_cross, n_ind):
    return ('INMET, CEMADEN, ONS e SGB: rio Uruguai acima da inundação em São Borja (pico ≈ 10,5 m previsto) e com cheia prevista em Uruguaiana; '
            f'GEFS com 148 a 178 mm em 14 dias nas bacias do Sul. {n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')
