"""Conteúdo editorial da 12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico do Rio Tocantins (17/12/2026).
Reunião anterior: tocantins/11a-2026-11-25/ (edição web preliminar 0.1; encerramento não registrado).
Layout e regras em build.py (padrão build.py + conteudo.py). Páginas = páginas físicas dos PDFs, contadas desde 1."""

DATE_ISO = '2026-12-17'
DATE_LONG = '17 de dezembro de 2026'
H1 = '12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico do Rio Tocantins'
LEAD = 'Nota Técnica — Tocantins'
PAGE_TITLE = 'Tocantins · 12ª Sala de Acompanhamento · Nota Técnica'
META_DESC = '12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico do Rio Tocantins, 17/12/2026: Nota Técnica web com as apresentações de INMET/INPE, CEMADEN e ONS.'
PDFNAME = 'NT_Tocantins_12a_17-12-2026.pdf'
YOUTUBE = '<a href="https://www.youtube.com/@anagovbr" target="_blank" rel="noopener">canal da ANA no YouTube</a>'

SOURCES = {
 'inmet': ('INMET/INPE', 'Bacia_do_Rio_Tocantins_INMET_17.12.2026.pdf'),
 'cemaden': ('CEMADEN', 'Apres-CEMADEN-Tocantins-161226_1.pdf'),
 'ons': ('ONS', 'Bacia_do_rio_Tocantins_-_Apresentação__ONS_17_12_2026_1.pdf'),
}
NOT_HOSTED = {}
INI = {'inmet': 'I', 'inpe': 'I', 'cemaden': 'C', 'ons': 'O', 'sgb': 'S', 'ana': 'A'}
NAVL = {'inmet': 'INMET/INPE', 'inpe': 'INPE', 'cemaden': 'CEMADEN', 'ons': 'ONS', 'sgb': 'SGB', 'ana': 'ANA'}
PENDING = 'Discussão oral, decisões e encerramento ainda não registrados.'

SECTIONS = [
 ('inmet', 'INMET/INPE — condições observadas, previsão e prognóstico climático JFM/2027', [
  'Os mapas de chuva acumulada até 16/12 em 90, 30 e 15 dias destacam o eixo Tocantins–Araguaia. Na janela de 15 dias, os maiores totais do recorte se concentram no centro-sul da bacia, e a porção norte recebe menos chuva [I, p. 3]. A imagem do GOES-19 de 17/12, às 11h UTC, mostra nebulosidade organizada sobre o Sudeste e o litoral, com pouca convecção sobre a bacia naquele horário [I, p. 4].',
  'O COSMO (7 dias, até 24/12) e o GFS (15 dias, até 02/01/2027) indicam chuva irregular no recorte destacado, com núcleos mais altos no centro-sul da bacia no GFS (leitura aproximada dos mapas) [I, p. 6]. A previsão subsazonal do INPE (BAM 1.2, emitida em 16/12) mostra anomalia negativa sobre a bacia na 1ª semana (16 a 22/12) e na 2ª semana (23 a 29/12). Na 3ª semana (30/12 a 05/01), o sinal passa a positivo em boa parte do recorte, e na 4ª semana (06 a 12/01) fica próximo da normal [I, p. 7].',
  'As anomalias semanais de TSM no Pacífico, na atualização de dezembro, são de 0,0 °C no Niño 4, 2,5 °C no Niño 3.4, 3,9 °C no Niño 3 e 5,8 °C no Niño 1+2. O quadro de novembro da mesma lâmina traz 0,0 °C, 2,4 °C, 4,0 °C e 5,8 °C [I, p. 9]. Entre 15/11 e 12/12, a média no Niño 3.4 é de cerca de 2,5 °C [I, p. 10]. Pelo CPC/NOAA, a chance de El Niño forte ou muito forte em JFM/2027 é de 81%, a de o evento continuar entre fraco e moderado até o outono de 2027 é de 80%, e a de neutralidade em AMJ é de 50% [I, p. 11].',
  'O prognóstico do INMET para JFM/2027, atualizado em dezembro, tem anomalia negativa e tercil abaixo da normal na porção norte do país e no norte da bacia. No centro-sul, a categoria mais provável passa a ser a acima da normal, sobretudo em janeiro (leitura aproximada) [I, p. 13]. A temperatura deve ficar acima da média em quase todo o país [I, pp. 14, 16]. O multimodelo CPTEC/INMET/FUNCEME para JFM dá igual probabilidade às três categorias na maior parte do recorte destacado, mas a média das anomalias é negativa no norte e no centro da bacia e próxima de zero ou positiva no sul [I, p. 15].'],
  [(3,'Chuva acumulada em 90, 30 e 15 dias — até 16/12/2026','Recorte Tocantins–Araguaia destacado; centro-sul mais chuvoso na janela de 15 dias.'),
   (6,'Previsão de chuva — COSMO 7 dias e GFS 15 dias (rodada de 17/12)','Chuva irregular na bacia; GFS com núcleos mais altos no centro-sul (leitura aproximada).'),
   (7,'Previsão subsazonal INPE — quatro semanas (16/12 a 12/01)','Anomalia negativa nas semanas 1 e 2; sinal positivo na semana 3; próxima da normal na semana 4.'),
   (9,'Anomalias semanais de TSM nas regiões do Niño — novembro e dezembro','Niño 3.4 em 2,5 °C e Niño 1+2 em 5,8 °C na atualização de dezembro.'),
   (10,'Anomalia média de TSM — 15/11 a 12/12/2026','Cerca de 2,5 °C no Niño 3.4.'),
   (11,'Probabilidades oficiais do ENSO — CPC/NOAA, dezembro de 2026','81% de El Niño forte ou muito forte em JFM; neutralidade mais provável a partir de AMJ.'),
   (13,'Prognóstico INMET de chuva — JFM/2027 e meses de janeiro a março','Norte da bacia com sinal abaixo da normal; centro-sul com sinal acima em janeiro.'),
   (15,'Multimodelo CPTEC/INMET/FUNCEME — chuva em JFM/2027','Igual probabilidade na maior parte da bacia; anomalia média negativa no norte e no centro.')]),
 ('cemaden', 'CEMADEN — chuva, seca e previsões hidrológicas', [
  'Na bacia do Tocantins choveu 57,9 mm de 01 a 16/12, para uma climatologia de 195,1 mm no mês inteiro. Desde 01/10, o total é de 317,9 mm, que o CEMADEN apresenta como 73% da climatologia. No Araguaia, os valores são 75,6 mm em dezembro (climatologia do mês: 205,5 mm) e 361,6 mm desde outubro, ou 79% [C, pp. 4–5]. Os dois percentuais coincidem com a razão entre o acumulado até 16/12 e a climatologia de outubro a dezembro completos (437,8 mm e 457,1 mm). Por isso, não se comparam diretamente com os 101% e 105% da reunião anterior. Ver os Cruzamentos.',
  'Nos mapas MERGE, a anomalia dos últimos 30 dias (16/11 a 16/12) é mista no recorte, com déficit na porção norte. No ano hidrológico, predomina anomalia negativa sobre a bacia (leitura aproximada) [C, pp. 2–3]. As vazões de 2026 nos postos monitorados seguem perto ou abaixo do percentil 25 da MLT em novembro [C, p. 7].',
  'O TSI consolidado de novembro classifica Tucuruí (−1,33) e Conceição do Araguaia (−1,40) em seca hidrológica severa. Descarreto (−1,05), Araguatins (−1,28) e Serra da Mesa (TSI-6, −0,91) aparecem em seca moderada. Os valores de outubro na lâmina são −1,35, −1,42, −1,19, −1,31 e −1,12 [C, p. 6]. Em todos os pontos o índice ficou menos negativo que o de novembro parcial apresentado em 25/11 [11ª, C, pp. 7–8].',
  'O GEFS da rodada de 17/12, às 00 UTC, prevê 10 a 25 mm por semana na maior parte da bacia nas duas próximas semanas (17 a 31/12), com anomalia de −15 a −75 mm [C, pp. 9–10]. Em 14 dias, a média do conjunto chega a 35 mm no Tocantins, 38 mm no Araguaia, 39 mm no Baixo Tocantins e 49 mm em Serra da Mesa. Os valores ficam bem abaixo das curvas climatológicas do período, de ≈ 100 a 135 mm (leitura aproximada) [C, pp. 11–14]. Para a 3ª e a 4ª semanas (28/12 a 13/01), CFS e ECMWF indicam anomalia negativa no Brasil central [C, p. 15].',
  'O MHD com ECMWF-S2S (14/12/2026 a 13/01/2027) prevê subida das medianas de vazão natural em Tucuruí, Estreito, Araguatins e Serra da Mesa a partir do fim de dezembro, sempre abaixo da média climatológica do período (MLT 1993–2024) [C, p. 16]. O GloFAS (rodada de 10/12, até 25/01) projeta a cota de Conceição do Araguaia de ≈ 275 para ≈ 350 cm, contra a média climatológica de ≈ 500 cm, e a de Descarreto de ≈ 150 para ≈ 205 cm, contra ≈ 235 cm (leitura aproximada) [C, p. 17].',
  'O El Niño está em +2,5 °C em 09/12. O CPC/NOAA estima em 1 em 4 a chance de evento histórico (RONI ≥ 2,5 °C) em NDJ, com faixa de 90% entre ≈ 2,0 e 2,7 °C [C, pp. 18–20]. Os multimodelos europeu (C3S), norte-americano (NMME) e da OMM indicam chuva abaixo da normal no norte do país em JFM [C, p. 21]. O GloFAS sazonal prevê vazões muito abaixo da média (percentil 1–10) em quase toda a bacia em dezembro e abaixo da média (10–25) em janeiro e fevereiro. Em janeiro, a sub-bacia de Conceição do Araguaia aparece com vazões muito abaixo da média [C, p. 22].'],
  [(2,'Chuva acumulada e anomalia — 16/11 a 16/12/2026','Anomalia mista no recorte, com déficit no norte.'),
   (3,'Chuva acumulada e anomalia — ano hidrológico (01/10 a 16/12)','Anomalia negativa predominante na bacia.'),
   (4,'Chuva mensal na bacia do Tocantins desde dez/2024','57,9 mm em 01–16/12; 317,9 mm desde 01/10, indicado como 73%.'),
   (5,'Chuva mensal na bacia do Araguaia desde dez/2024','75,6 mm em 01–16/12; 361,6 mm desde 01/10, indicado como 79%.'),
   (6,'Índice bivariado de seca (TSI) — novembro de 2026','Seca severa em Tucuruí e Conceição do Araguaia; moderada em Descarreto, Araguatins e Serra da Mesa.'),
   (7,'Monitoramento hidrológico — vazões de 2025 e 2026 contra a MLT','Vazões de 2026 perto ou abaixo do percentil 25 em novembro.'),
   (9,'GEFS — chuva e anomalia na 1ª semana (17 a 24/12)','10 a 25 mm na maior parte da bacia; anomalia negativa.'),
   (10,'GEFS — chuva e anomalia na 2ª semana (25 a 31/12)','Sinal seco mantido.'),
   (11,'GEFS — chuva prevista em 14 dias na bacia do Tocantins','35 mm, contra ≈ 108 mm da climatologia (leitura aproximada).'),
   (12,'GEFS — chuva prevista em 14 dias na bacia do Araguaia','38 mm, contra ≈ 112 mm da climatologia (leitura aproximada).'),
   (13,'GEFS — chuva prevista em 14 dias no Baixo Tocantins','39 mm, contra ≈ 100 mm da climatologia (leitura aproximada).'),
   (14,'GEFS — chuva prevista em 14 dias na bacia de Serra da Mesa','49 mm, contra ≈ 135 mm da climatologia (leitura aproximada).'),
   (15,'Tendência para a 3ª e 4ª semanas — CFS e ECMWF','Anomalia negativa no Brasil central até meados de janeiro.'),
   (16,'MHD — previsão de vazão natural (14/12/2026 a 13/01/2027)','Medianas sobem no fim de dezembro, abaixo da média climatológica.'),
   (17,'GloFAS — previsão subsazonal de cotas em Conceição do Araguaia e Descarreto','Subida gradual até 25/01, abaixo da média climatológica.'),
   (20,'CPC/NOAA — perspectiva oficial do ENSO (10/12)','Chance de 1 em 4 de evento histórico em NDJ.'),
   (21,'Previsão sazonal multimodelo de chuva — JFM 2027','C3S, NMME e OMM com sinal seco no norte do país.'),
   (22,'GloFAS — previsão sazonal de vazões naturais (dezembro a fevereiro)','Muito abaixo da média em dezembro; abaixo em janeiro e fevereiro.')]),
 ('ons', 'ONS — condições hidroenergéticas, operação e simulação de Serra da Mesa', [
  'No SIN, a energia armazenada em 15/12 era de 45% no Norte, 60% no Nordeste, 61% no Sudeste/Centro-Oeste e 85% no Sul [O, p. 5]. A ENA de novembro ficou em 60% da MLT no Norte e em 66% no Nordeste, contra 148% no Sudeste [O, p. 4]. No balanço do Norte, a geração local fica abaixo da carga desde meados do ano (leitura do gráfico) [O, p. 6].',
  'Na bacia, a vazão natural afluente a Serra da Mesa fechou novembro em 77% da MLT e está em 34% em dezembro, com dados até 15/12. Em Estreito, os valores são 74% e 36% [O, pp. 8–9]. Em Tucuruí, a vazão natural teve pico perto de 4.800 m³/s no fim de novembro e recuou para baixo do 1º quartil histórico em dezembro (leitura aproximada) [O, p. 10].',
  'Com dados consolidados até 15/12, Serra da Mesa está com 40,51% do volume útil, afluência de 322 m³/s e defluência de 439 m³/s [O, p. 13]. Estreito opera com nível de montante de 153,89 m, afluência de 1.549 m³/s e defluência de 1.251 m³/s [O, p. 14]. Tucuruí está com 34,58% do volume útil, afluência de 4.687 m³/s e defluência de 7.473 m³/s, ainda acima da curva de referência de 2026, que termina dezembro perto de 30% (leitura aproximada) [O, p. 15]. O diagrama da cascata, com percentuais do IPDO de 15/12, traz 40% para Serra da Mesa e 35% para Tucuruí [O, p. 12].',
  'O diagrama registra as restrições de defluência mínima. Para Serra da Mesa, a Resolução ANA nº 70/2021 fixa média diária de 100 m³/s de dezembro a maio e de 300 m³/s de junho a novembro. O FSARH 11544-2026, declarado pelo agente, fixa vazão mínima instantânea de 300 m³/s em dezembro (até 31/12). O diagrama traz ainda 744 m³/s como vazão mínima estabelecida pelo IBAMA, no trecho Estreito–Tucuruí, e mínimas de 90, 360 e 255 m³/s em trechos intermediários da cascata, por proteção da ictiofauna e questões ambientais [O, p. 12].',
  'A nova simulação de Serra da Mesa cobre 15 a 31/12 (SMAP/ONS com previsão estendida do ECMWF). Ela assume defluência média de 615 m³/s de segunda a sábado e de 325 m³/s em domingos e feriados [O, p. 17], e prevê afluência natural média de 337 m³/s, ou 36% da MLT [O, p. 18]. O volume útil projetado é de 40% em 31/12, contra 41% observados no gráfico [O, p. 19]. A premissa de segunda a sábado é maior que a da simulação anterior (490 m³/s), com afluência prevista menor (337 contra 451 m³/s). As vazões são premissas de simulação, não decisão desta Sala.'],
  [(4,'Evolução das afluências (ENA) nos subsistemas do SIN — dez/2025 a nov/2026','Norte com 60% da MLT em novembro.'),
   (5,'Evolução dos armazenamentos nos subsistemas do SIN — até 15/12/2026','Norte em 45%, abaixo de 2024 e 2025 no mesmo período.'),
   (6,'Balanço energético dos subsistemas — até 15/12/2026','Geração local do Norte abaixo da carga no segundo semestre.'),
   (8,'Vazões naturais afluentes à UHE Serra da Mesa — dez/2024 a 15/12/2026','77% da MLT em novembro; 34% em dezembro parcial.'),
   (9,'Vazões naturais afluentes à UHE Estreito — dez/2024 a 15/12/2026','74% da MLT em novembro; 36% em dezembro parcial.'),
   (10,'Vazões naturais afluentes à UHE Tucuruí — comparação com quartis históricos','Vazão de dezembro abaixo do 1º quartil (leitura aproximada).'),
   (12,'Sistema de reservatórios da bacia do rio Tocantins — restrições e IPDO de 15/12','Serra da Mesa 40% e Tucuruí 35%; FSARH 11544-2026 com 300 m³/s em dezembro.'),
   (13,'Operação da UHE Serra da Mesa — até 15/12/2026','40,51% do volume útil; afluência 322 m³/s e defluência 439 m³/s.'),
   (14,'Operação da UHE Estreito — até 15/12/2026','Nível 153,89 m; afluência 1.549 m³/s e defluência 1.251 m³/s.'),
   (15,'Operação da UHE Tucuruí — até 15/12/2026','34,58% do volume útil; defluência 7.473 m³/s acima da afluência de 4.687 m³/s.'),
   (17,'Premissas de defluência para a UHE Serra da Mesa — 15 a 31/12','615 m³/s de segunda a sábado; 325 m³/s em domingos e feriados.'),
   (18,'Previsão de vazão natural para a UHE Serra da Mesa','Média prevista de 337 m³/s (36% da MLT).'),
   (19,'Evolução do volume do reservatório de Serra da Mesa — observado e previsto','41% observado; 40% previsto para 31/12.')]),
]

EXEC_TITLE = 'Chuva perde força em dezembro e Tucuruí cai para 34,58% do volume útil; Serra da Mesa segue perto de 40%, com projeção de 40% em 31/12'
EXEC_PARAS = [
 'A recuperação de chuva registrada em novembro não se manteve em dezembro. De 01 a 16/12, a bacia do Tocantins recebeu 57,9 mm e a do Araguaia 75,6 mm, para climatologias mensais de 195,1 e 205,5 mm [C, pp. 4–5]. As vazões naturais acompanham a queda: Serra da Mesa passou de 77% da MLT em novembro para 34% em dezembro parcial, e Estreito de 74% para 36% [O, pp. 8–9].',
 'O ponto de maior atenção é Tucuruí. O reservatório caiu de 44,66% do volume útil em 23/11 para 34,58% em 15/12, com defluência de 7.473 m³/s contra afluência de 4.687 m³/s. Ainda está acima da curva de referência de 2026, que fecha dezembro perto de 30% [O, p. 15; 11ª, O, p. 15]. A energia armazenada do Norte caiu de 52% para 45% [O, p. 5]. O TSI de novembro mantém Tucuruí em seca hidrológica severa [C, p. 6].',
 'Serra da Mesa ficou praticamente estável, com 40,51% do volume útil em 15/12, contra 40,77% em 23/11 [O, p. 13]. A simulação anterior previa cerca de 41% em 31/12. A nova projeção é de 40%, com afluência prevista de 337 m³/s (36% da MLT) e defluência assumida de 615/325 m³/s [O, pp. 17–19]. Essas vazões são premissas de simulação, não decisão da Sala.',
 'As previsões não indicam alívio no curto prazo. O GEFS prevê de 35 a 49 mm em 14 dias nas sub-bacias, bem abaixo da climatologia [C, pp. 11–14], e CFS e ECMWF mantêm o sinal seco até meados de janeiro [C, p. 15]. A previsão subsazonal do INPE diverge na semana de 30/12 a 05/01, com sinal positivo [I, p. 7]. No sazonal, o El Niño forte (+2,5 °C no Niño 3.4) e os multimodelos indicam chuva abaixo da normal no norte da bacia em JFM, e o GloFAS prevê vazões abaixo da média até fevereiro [I, pp. 9, 15; C, pp. 21–22].']
METRICS = [
 ('Tucuruí · volume útil', '34,58%', 'ONS · 15/12 · era 44,66% em 23/11'),
 ('Serra da Mesa · volume útil', '40,51%', 'ONS · 15/12 · simulação: 40% em 31/12'),
 ('Chuva 01–16/12 · Tocantins', '57,9 mm', 'CEMADEN · climatologia de dezembro 195,1 mm'),
 ('Vazão natural dez. · Serra da Mesa / Estreito', '34% / 36% MLT', 'ONS · dezembro até 15/12'),
]

COMP_TITLE = 'Comparação com a 11ª reunião (25/11/2026) — previsto × observado'
COMP_HEAD = ['Indicador', '11ª · 25/11', '12ª · 17/12', 'Leitura']
PREV = [
 ('Serra da Mesa · volume útil', '40,77% em 23/11 [11ª, O, p. 13]', 'ons', 13, '40,51% em 15/12', 'Praticamente estável'),
 ('Serra da Mesa · VU previsto para 31/12', '≈ 41% (simulação 24/11–31/12) [11ª, O, p. 19]', 'ons', 19, '40% (simulação 15–31/12); 40,51% observado em 15/12', 'Trajetória próxima da prevista; projeção revista em −1 p.p.'),
 ('Serra da Mesa · afluência natural prevista', '451 m³/s · 48% MLT (24/11–31/12) [11ª, O, p. 18]', 'ons', 8, '77% MLT em nov. consolidado; 34% MLT em dez. até 15/12; nova previsão 337 m³/s · 36% MLT', 'Dezembro abaixo do previsto; janelas não são idênticas'),
 ('Serra da Mesa · defluência média (premissa seg.–sáb. / dom.)', '490 / 325 m³/s [11ª, O, p. 17]', 'ons', 17, '615 / 325 m³/s', 'Premissa de dias úteis maior com afluência menor'),
 ('Tucuruí · volume útil', '44,66% em 23/11 (painel); 42% no diagrama [11ª, O, pp. 12, 15]', 'ons', 15, '34,58% em 15/12 (painel); 35% no diagrama', 'Queda de ≈ 10 p.p. em 22 dias; painel e diagrama agora coerentes'),
 ('Tucuruí · afluência / defluência', '4.182 / 6.863 m³/s [11ª, O, p. 15]', 'ons', 15, '4.687 / 7.473 m³/s', 'Defluência segue acima da afluência'),
 ('Estreito · nível de montante', '155,56 m [11ª, O, p. 14]', 'ons', 14, '153,89 m', 'Queda de 1,67 m'),
 ('Energia armazenada · Norte / Nordeste', '52% / 59% em 23/11 [11ª, O, p. 5]', 'ons', 5, '45% / 60% em 15/12', 'Norte em queda'),
 ('Vazão natural de novembro · Serra da Mesa / Estreito', '78% / 68% MLT (parcial até 23/11) [11ª, O, pp. 8–9]', 'ons', 8, '77% / 74% MLT (consolidado)', 'Consolidação de novembro'),
 ('Chuva desde 01/10 · Tocantins / Araguaia', '101% / 105% (até 24/11) [11ª, C, pp. 5–6]', 'cemaden', 4, '73% / 79% (até 16/12, sobre a climatologia de out–dez completo)', 'Bases diferentes; ver Cruzamentos'),
 ('GEFS 14 dias · Tocantins / Araguaia / Baixo / Serra da Mesa', '≈ 58 / 69 / 50 / 104 mm (rodada 25/11) [11ª, C, pp. 11–14]', 'cemaden', 11, '35 / 38 / 39 / 49 mm (rodada 17/12)', 'Previsão mais seca'),
 ('TSI novembro · Tucuruí / Conceição do Araguaia', '−1,46 / −1,49 (parcial) [11ª, C, pp. 7–8]', 'cemaden', 6, '−1,33 / −1,40 (consolidado)', 'Menos negativo; seca severa mantida'),
 ('Niño 3.4 · anomalia semanal', '+2,4 °C [11ª, I, p. 10]', 'inmet', 9, '+2,5 °C (dez.)', 'El Niño forte mantido'),
]
def COMP_ROWS(lk):
    return [[ind, prev, f'<strong>{cur}</strong> ' + lk(k, p), leit] for ind, prev, k, p, cur, leit in PREV if cur and k in SOURCES]
COMP_NOTE = '<p class="small">Valores da 11ª conforme a <a href="../11a-2026-11-25/index.html">NT de 25/11/2026</a> (edição preliminar 0.1). Datas de referência distintas entre instituições foram preservadas; leituras de gráfico marcadas com ≈. As janelas de previsão da 11ª e os dados observados agora apresentados não coincidem exatamente.</p>'

CROSS_PARAS = [
 'Convergência no diagnóstico de dezembro seco. A chuva de 01 a 16/12 ficou em cerca de 30% da climatologia do mês, segundo o CEMADEN, e as vazões naturais de dezembro ficaram em torno de um terço da MLT em Serra da Mesa e Estreito, segundo o ONS. O GloFAS sazonal classifica dezembro como muito abaixo da média em quase toda a bacia.',
 'Atenção operacional em Tucuruí. O reservatório perdeu ≈ 10 p.p. de volume útil em pouco mais de três semanas, com defluência ≈ 2.800 m³/s acima da afluência. A curva de referência de 2026 termina dezembro perto de 30%, e as previsões de chuva para as próximas duas a quatro semanas são secas. Convém esclarecer a estratégia de deplecionamento e a margem até a curva.',
 'Ressalva metodológica no percentual de chuva desde outubro. Os 73% e 79% do CEMADEN equivalem ao acumulado até 16/12 dividido pela climatologia de outubro a dezembro completos. Um rateio linear da climatologia de dezembro até o dia 16, feito apenas como indicação nesta NT, daria ≈ 93% no Tocantins e ≈ 101% no Araguaia. A queda real de dezembro é clara pelo total do mês, mas a comparação direta entre 101% e 73% exagera a mudança. Pede-se confirmação ao CEMADEN.',
 'Divergências documentais: as anomalias de novembro nas regiões do Niño agora apresentadas pelo INMET diferem das registradas na 11ª reunião, e a classe de seca de outubro em Descarreto (−1,19) mudou de moderada para severa entre as duas apresentações do CEMADEN. Os valores ficam preservados, com pedido de confirmação.']
CROSS = [
 ('Dezembro seco', 'CEMADEN: 57,9 mm no Tocantins e 75,6 mm no Araguaia em 01–16/12, contra climatologias mensais de 195,1 e 205,5 mm [C, pp. 4–5].', 'ONS: vazão natural de dezembro, até 15/12, em 34% da MLT em Serra da Mesa e 36% em Estreito [O, pp. 8–9].', 'Convergência', 'Chuva e vazão apontam para o mesmo déficit.'),
 ('Tucuruí', 'ONS: 34,58% do volume útil; afluência 4.687 m³/s e defluência 7.473 m³/s; curva de referência ≈ 30% no fim de dezembro (leitura aproximada) [O, p. 15].', 'CEMADEN: TSI-12 −1,33, seca severa [C, p. 6]; GloFAS sazonal muito abaixo da média em dezembro [C, p. 22].', 'Atenção operacional', 'Deplecionamento rápido sem sinal de recuperação no curto prazo.'),
 ('Subsistema Norte', 'ONS: energia armazenada em 45% em 15/12 (52% em 23/11) [O, p. 5].', 'ONS: ENA do Norte em 60% da MLT em novembro [O, p. 4].', 'Complementar', 'Queda de armazenamento coerente com afluências abaixo da média.'),
 ('Previsão de curto prazo', 'CEMADEN: GEFS com 35 a 49 mm em 14 dias nas sub-bacias, contra ≈ 100 a 135 mm da climatologia [C, pp. 11–14].', 'INMET/INPE: subsazonal com anomalia negativa nas semanas de 16 a 29/12 [I, p. 7].', 'Convergência', 'Duas semanas secas previstas.'),
 ('Semana de 30/12 a 05/01', 'INMET/INPE: subsazonal BAM 1.2 com anomalia positiva em boa parte da bacia [I, p. 7].', 'CEMADEN: CFS e ECMWF com anomalia negativa no Brasil central em 28/12–06/01 [C, p. 15].', 'Atenção operacional', 'Modelos divergem; reavaliar na próxima reunião.'),
 ('Serra da Mesa — simulação e MHD', 'ONS: afluência natural prevista de 337 m³/s (36% da MLT) em 15–31/12; VU de 40% em 31/12 [O, pp. 18–19].', 'CEMADEN: medianas do MHD sobem a partir do fim de dezembro, abaixo da média climatológica [C, p. 16].', 'Diferença de escala', 'Horizontes diferentes (até 31/12 × até 13/01); ambos abaixo da média.'),
 ('Restrição de Serra da Mesa em dezembro', 'ONS: Res. ANA nº 70/2021 fixa média diária mínima de 100 m³/s de dezembro a maio [O, p. 12].', 'ONS: FSARH 11544-2026, declarado pelo agente, fixa mínima instantânea de 300 m³/s em dezembro; premissa de domingos e feriados de 325 m³/s [O, pp. 12, 17].', 'Referência', 'Dois instrumentos com valores diferentes no mesmo mês; a premissa respeita os dois.'),
 ('Percentual de chuva desde outubro', 'CEMADEN: 73% no Tocantins e 79% no Araguaia até 16/12, iguais a 317,9/437,8 e 361,6/457,1 mm (climatologia out–dez completa) [C, pp. 4–5].', 'CEMADEN (11ª): 101% e 105% até 24/11 [11ª, C, pp. 5–6].', 'Divergência documental', 'Bases não equivalentes; rateio indicativo desta NT dá ≈ 93% e ≈ 101%. Confirmar com o CEMADEN.'),
 ('Anomalias de TSM de novembro', 'INMET (12ª): Niño 4 0,0 °C, Niño 3 4,0 °C, Niño 1+2 5,8 °C (quadro NOV/26) [I, p. 9].', 'INMET (11ª): Niño 4 +0,2 °C, Niño 3 +3,9 °C, Niño 1+2 +4,9 °C [11ª, I, p. 10].', 'Divergência documental', 'Podem ser semanas diferentes de novembro; confirmar com o INMET.'),
 ('Classe de seca em Descarreto', 'CEMADEN (12ª): outubro −1,19 rotulado como severa [C, p. 6].', 'CEMADEN (11ª): outubro −1,19 em classe moderada [11ª, C, p. 7]; Araguatins −1,28 é moderada na lâmina atual [C, p. 6].', 'Divergência documental', 'Rótulo incoerente com os demais limiares; confirmar.'),
 ('Intensidade do El Niño', 'INMET: 81% de El Niño forte ou muito forte em JFM/2027 [I, p. 11].', 'CEMADEN: CPC com 1 em 4 de chance de evento histórico em NDJ; faixa de 90% entre ≈ 2,0 e 2,7 °C [C, p. 20].', 'Convergência', 'Evento forte, com enfraquecimento ao longo de 2027.'),
 ('Sazonal JFM', 'INMET/INPE: anomalia média negativa no norte e no centro da bacia no multimodelo [I, p. 15]; norte abaixo da normal no prognóstico INMET [I, p. 13].', 'CEMADEN: C3S, NMME e OMM secos no norte do país [C, p. 21]; GloFAS abaixo da média em janeiro e fevereiro [C, p. 22].', 'Convergência', 'Sinal seco no norte da bacia; centro-sul mais incerto.'),
 ('Volume útil de Tucuruí — painel × diagrama', 'ONS: 34,58% no painel de operação [O, p. 15].', 'ONS: 35% no diagrama (IPDO de 15/12) [O, p. 12].', 'Convergência', 'Diferença da 11ª (44,66% × 42%) não se repete; arredondamento.'),
]
FOLLOW = [
 ('ONS · Tucuruí', 'Apresentar a estratégia de deplecionamento até o início da cheia: margem até a curva de referência (≈ 30% no fim de dezembro), defluência prevista e papel da vazão mínima de 744 m³/s do IBAMA.'),
 ('ONS · Serra da Mesa', 'Esclarecer se a premissa de 615 m³/s de segunda a sábado reflete a programação de dezembro e como se articula com a Res. ANA nº 70/2021 (100 m³/s) e o FSARH 11544-2026 (300 m³/s instantâneos até 31/12).'),
 ('ONS', 'Na próxima reunião, comparar o volume útil observado de Serra da Mesa em 31/12 com a projeção de 40% e informar a restrição vigente a partir de janeiro.'),
 ('CEMADEN', 'Confirmar a base climatológica do percentual de chuva desde outubro (73% e 79%) e, se possível, apresentar o percentual sobre a climatologia até a data.'),
 ('CEMADEN', 'Confirmar a classe de seca de outubro em Descarreto (−1,19: severa ou moderada).'),
 ('INMET', 'Confirmar as anomalias de TSM de novembro (Niño 4, Niño 3 e Niño 1+2) em relação às apresentadas em 25/11.'),
 ('INMET/INPE · CEMADEN', 'Reavaliar o sinal da semana de 30/12 a 05/01, positivo no BAM 1.2 e negativo no CFS e no ECMWF.'),
]

IND = [
 ('INMET/INPE','Pacífico — Niño 4','Anomalia semanal de TSM','0,0','°C','2026-12','Dezembro','indice_diagnostico','inmet',9,'Quadro “Dez.26”'),
 ('INMET/INPE','Pacífico — Niño 3.4','Anomalia semanal de TSM','2,5','°C','2026-12','Dezembro','indice_diagnostico','inmet',9,'Quadro “Dez.26”'),
 ('INMET/INPE','Pacífico — Niño 3','Anomalia semanal de TSM','3,9','°C','2026-12','Dezembro','indice_diagnostico','inmet',9,'Quadro “Dez.26”'),
 ('INMET/INPE','Pacífico — Niño 1+2','Anomalia semanal de TSM','5,8','°C','2026-12','Dezembro','indice_diagnostico','inmet',9,'Quadro “Dez.26”'),
 ('INMET/INPE','Pacífico — Niño 4','Anomalia semanal de TSM','0,0','°C','2026-11','Novembro','indice_diagnostico','inmet',9,'Quadro “NOV/26”; a 11ª registrou +0,2 °C'),
 ('INMET/INPE','Pacífico — Niño 3.4','Anomalia semanal de TSM','2,4','°C','2026-11','Novembro','indice_diagnostico','inmet',9,'Quadro “NOV/26”'),
 ('INMET/INPE','Pacífico — Niño 3','Anomalia semanal de TSM','4,0','°C','2026-11','Novembro','indice_diagnostico','inmet',9,'Quadro “NOV/26”; a 11ª registrou +3,9 °C'),
 ('INMET/INPE','Pacífico — Niño 1+2','Anomalia semanal de TSM','5,8','°C','2026-11','Novembro','indice_diagnostico','inmet',9,'Quadro “NOV/26”; a 11ª registrou +4,9 °C'),
 ('INMET/INPE','Pacífico — Niño 3.4','Anomalia média de TSM','2,5','°C','2026-12-12','15/11–12/12','indice_diagnostico','inmet',10,'NOAA'),
 ('INMET/INPE','Pacífico equatorial','Probabilidade de El Niño forte ou muito forte','81','%','2026-12','JFM/2027','previsao','inmet',11,'CPC/NOAA, conforme texto da lâmina'),
 ('INMET/INPE','Pacífico equatorial','Probabilidade de El Niño fraco a moderado até o outono','80','%','2026-12','Até outono/2027','previsao','inmet',11,'Conforme texto da lâmina'),
 ('INMET/INPE','Pacífico equatorial','Probabilidade de neutralidade','50','%','2026-12','AMJ/2027','previsao','inmet',11,'Texto da lâmina indica “+50%”'),
 ('INMET/INPE','Bacia do Tocantins','Previsão subsazonal de chuva — semanas 1 e 2','anomalia negativa','—','2026-12-16','16–29/12','previsao','inmet',7,'BAM 1.2/CPTEC'),
 ('INMET/INPE','Bacia do Tocantins','Previsão subsazonal de chuva — semana 3','anomalia positiva','—','2026-12-16','30/12–05/01','previsao','inmet',7,'BAM 1.2/CPTEC; diverge de CFS e ECMWF'),
 ('INMET/INPE','Norte da bacia','Prognóstico de chuva JFM/2027','abaixo da normal','—','2026-12','JFM/2027','previsao','inmet',13,'Atualização de dezembro'),
 ('CEMADEN','Bacia do Tocantins','Chuva acumulada','57,9','mm','2026-12-16','01–16/12','observado','cemaden',4,'MERGE/INPE'),
 ('CEMADEN','Bacia do Tocantins','Chuva acumulada','317,9','mm','2026-12-16','01/10–16/12','observado','cemaden',4,'MERGE/INPE'),
 ('CEMADEN','Bacia do Tocantins','Chuva em 16/12','3,0','mm','2026-12-16','Diário','observado','cemaden',4,''),
 ('CEMADEN','Bacia do Tocantins','Climatologia de chuva — dezembro','195,1','mm','2001-2024','Mensal','historico','cemaden',4,''),
 ('CEMADEN','Bacia do Tocantins','Climatologia de chuva — outubro a dezembro','437,8','mm','2001-2024','Out–Dez','historico','cemaden',4,''),
 ('CEMADEN','Bacia do Tocantins','Chuva relativa à climatologia desde outubro','73','%','2026-12-16','01/10–16/12','observado','cemaden',4,'Igual a 317,9/437,8 (climatologia out–dez completa); não comparável aos 101% da 11ª'),
 ('CEMADEN','Bacia do Araguaia','Chuva acumulada','75,6','mm','2026-12-16','01–16/12','observado','cemaden',5,'MERGE/INPE'),
 ('CEMADEN','Bacia do Araguaia','Chuva acumulada','361,6','mm','2026-12-16','01/10–16/12','observado','cemaden',5,'MERGE/INPE'),
 ('CEMADEN','Bacia do Araguaia','Chuva em 16/12','2,9','mm','2026-12-16','Diário','observado','cemaden',5,''),
 ('CEMADEN','Bacia do Araguaia','Climatologia de chuva — dezembro','205,5','mm','2001-2024','Mensal','historico','cemaden',5,''),
 ('CEMADEN','Bacia do Araguaia','Climatologia de chuva — outubro a dezembro','457,1','mm','2001-2024','Out–Dez','historico','cemaden',5,''),
 ('CEMADEN','Bacia do Araguaia','Chuva relativa à climatologia desde outubro','79','%','2026-12-16','01/10–16/12','observado','cemaden',5,'Igual a 361,6/457,1 (climatologia out–dez completa); não comparável aos 105% da 11ª'),
 ('CEMADEN','UHE Tucuruí','TSI-12','-1,33','adimensional','2026-11','Novembro/2026','indice_diagnostico','cemaden',6,'Seca hidrológica severa'),
 ('CEMADEN','UHE Tucuruí','TSI-12','-1,35','adimensional','2026-10','Outubro/2026','indice_diagnostico','cemaden',6,'Severa'),
 ('CEMADEN','Rio Tocantins (Descarreto)','TSI-12','-1,05','adimensional','2026-11','Novembro/2026','indice_diagnostico','cemaden',6,'Seca hidrológica moderada'),
 ('CEMADEN','Rio Tocantins (Descarreto)','TSI-12','-1,19','adimensional','2026-10','Outubro/2026','indice_diagnostico','cemaden',6,'Rotulado severa; na 11ª, moderada'),
 ('CEMADEN','UHE Serra da Mesa','TSI-6','-0,91','adimensional','2026-11','Novembro/2026','indice_diagnostico','cemaden',6,'Seca hidrológica moderada'),
 ('CEMADEN','UHE Serra da Mesa','TSI-6','-1,12','adimensional','2026-10','Outubro/2026','indice_diagnostico','cemaden',6,'Moderada'),
 ('CEMADEN','Rio Araguaia (Araguatins)','TSI-12','-1,28','adimensional','2026-11','Novembro/2026','indice_diagnostico','cemaden',6,'Seca hidrológica moderada'),
 ('CEMADEN','Rio Araguaia (Araguatins)','TSI-12','-1,31','adimensional','2026-10','Outubro/2026','indice_diagnostico','cemaden',6,'Severa'),
 ('CEMADEN','Rio Araguaia (Conceição do Araguaia)','TSI-12','-1,40','adimensional','2026-11','Novembro/2026','indice_diagnostico','cemaden',6,'Seca hidrológica severa'),
 ('CEMADEN','Rio Araguaia (Conceição do Araguaia)','TSI-12','-1,42','adimensional','2026-10','Outubro/2026','indice_diagnostico','cemaden',6,'Severa'),
 ('CEMADEN','Bacia do Tocantins','Chuva prevista em 14 dias (GEFS)','35','mm','2026-12-17','17–31/12','previsao','cemaden',11,'Média do conjunto; climatologia ≈ 108 mm (leitura aproximada)'),
 ('CEMADEN','Bacia do Araguaia','Chuva prevista em 14 dias (GEFS)','38','mm','2026-12-17','17–31/12','previsao','cemaden',12,'Média do conjunto; climatologia ≈ 112 mm (leitura aproximada)'),
 ('CEMADEN','Baixo Tocantins','Chuva prevista em 14 dias (GEFS)','39','mm','2026-12-17','17–31/12','previsao','cemaden',13,'Média do conjunto; climatologia ≈ 100 mm (leitura aproximada)'),
 ('CEMADEN','Bacia de Serra da Mesa','Chuva prevista em 14 dias (GEFS)','49','mm','2026-12-17','17–31/12','previsao','cemaden',14,'Média do conjunto; climatologia ≈ 135 mm (leitura aproximada)'),
 ('CEMADEN','Conceição do Araguaia','Cota prevista ao fim do horizonte (média ENS)','≈ 350','cm','2026-12-10','Até 25/01/2027','previsao','cemaden',17,'GloFAS; média climatológica ≈ 500 cm; leitura aproximada do gráfico'),
 ('CEMADEN','Descarreto','Cota prevista ao fim do horizonte (média ENS)','≈ 205','cm','2026-12-10','Até 25/01/2027','previsao','cemaden',17,'GloFAS; média climatológica ≈ 235 cm; leitura aproximada do gráfico'),
 ('CEMADEN','Pacífico equatorial','Anomalia de TSM (El Niño)','2,5','°C','2026-12-09','Diário','indice_diagnostico','cemaden',18,'NOAA Coral Reef Watch'),
 ('CEMADEN','Pacífico equatorial','Chance de evento histórico (RONI ≥ 2,5 °C)','25','%','2026-12-10','NDJ','previsao','cemaden',20,'CPC/NOAA; faixa de 90%: 2,0 a 2,7 °C'),
 ('CEMADEN','Bacia do Tocantins','Vazão natural sazonal (GloFAS)','muito abaixo (percentil 1–10)','—','2026-12','Dezembro','previsao','cemaden',22,'Quase toda a bacia'),
 ('CEMADEN','Bacia do Tocantins','Vazão natural sazonal (GloFAS)','abaixo (percentil 10–25)','—','2026-12','Janeiro e fevereiro/2027','previsao','cemaden',22,'Conceição do Araguaia muito abaixo em janeiro'),
 ('ONS','Subsistema Norte','Energia armazenada','45','% EARmáx','2026-12-15','Diário','observado','ons',5,'Não é volume útil individual'),
 ('ONS','Subsistema Nordeste','Energia armazenada','60','% EARmáx','2026-12-15','Diário','observado','ons',5,''),
 ('ONS','Subsistema Sudeste/Centro-Oeste','Energia armazenada','61','% EARmáx','2026-12-15','Diário','observado','ons',5,''),
 ('ONS','Subsistema Sul','Energia armazenada','85','% EARmáx','2026-12-15','Diário','observado','ons',5,''),
 ('ONS','Subsistema Norte','ENA','60','% MLT','2026-11','Novembro/2026','observado','ons',4,'Histórico de 94 anos'),
 ('ONS','Subsistema Nordeste','ENA','66','% MLT','2026-11','Novembro/2026','observado','ons',4,''),
 ('ONS','Subsistema Sudeste','ENA','148','% MLT','2026-11','Novembro/2026','observado','ons',4,''),
 ('ONS','UHE Serra da Mesa','Vazão natural relativa','77','% MLT','2026-11','Novembro/2026','observado','ons',8,'MLT 1931–2024; consolidado'),
 ('ONS','UHE Serra da Mesa','Vazão natural relativa','34','% MLT','2026-12-15','Dezembro parcial','observado','ons',8,'MLT 1931–2024'),
 ('ONS','UHE Estreito','Vazão natural relativa','74','% MLT','2026-11','Novembro/2026','observado','ons',9,'MLT 1931–2024; consolidado'),
 ('ONS','UHE Estreito','Vazão natural relativa','36','% MLT','2026-12-15','Dezembro parcial','observado','ons',9,'MLT 1931–2024'),
 ('ONS','UHE Tucuruí','Vazão natural — pico do fim de novembro','≈ 4.800','m³/s','2026-11','Fim de novembro','observado','ons',10,'Leitura aproximada do gráfico'),
 ('ONS','UHE Serra da Mesa','Volume útil','40,51','% VU','2026-12-15','Diário','observado','ons',13,'Painel de operação'),
 ('ONS','UHE Serra da Mesa','Afluência','322','m³/s','2026-12-15','Diário','observado','ons',13,''),
 ('ONS','UHE Serra da Mesa','Defluência','439','m³/s','2026-12-15','Diário','observado','ons',13,''),
 ('ONS','UHE Serra da Mesa','Volume útil — diagrama','40','% VU','2026-12-15','IPDO','observado','ons',12,'Diagrama da cascata'),
 ('ONS','UHE Estreito','Nível de montante','153,89','m','2026-12-15','Diário','observado','ons',14,''),
 ('ONS','UHE Estreito','Afluência','1.549','m³/s','2026-12-15','Diário','observado','ons',14,''),
 ('ONS','UHE Estreito','Defluência','1.251','m³/s','2026-12-15','Diário','observado','ons',14,''),
 ('ONS','UHE Tucuruí','Volume útil','34,58','% VU','2026-12-15','Diário','observado','ons',15,'Painel de operação'),
 ('ONS','UHE Tucuruí','Afluência','4.687','m³/s','2026-12-15','Diário','observado','ons',15,''),
 ('ONS','UHE Tucuruí','Defluência','7.473','m³/s','2026-12-15','Diário','observado','ons',15,''),
 ('ONS','UHE Tucuruí','Volume útil — diagrama','35','% VU','2026-12-15','IPDO','observado','ons',12,'Diagrama da cascata'),
 ('ONS','UHE Tucuruí','Curva de referência 2026 — fim de dezembro','≈ 30','% VU','2026-12-31','Curva de referência','restricao','ons',15,'Leitura aproximada do gráfico'),
 ('ONS','UHE Serra da Mesa','Defluência mínima média diária','100','m³/s','—','Dezembro–maio','restricao','ons',12,'Resolução ANA nº 70/2021'),
 ('ONS','UHE Serra da Mesa','Defluência mínima média diária','300','m³/s','—','Junho–novembro','restricao','ons',12,'Resolução ANA nº 70/2021'),
 ('ONS','UHE Serra da Mesa','Vazão defluente mínima instantânea','300','m³/s','2026-12-31','Dezembro/2026','restricao','ons',12,'FSARH 11544-2026, declarado pelo agente'),
 ('ONS','Trecho Estreito–Tucuruí (diagrama)','Vazão mínima','744','m³/s','—','Permanente','restricao','ons',12,'Estabelecida pelo IBAMA, conforme diagrama'),
 ('ONS','Cascata intermediária (diagrama)','Defluência mínima — proteção da ictiofauna','90','m³/s','—','Permanente','restricao','ons',12,'Trecho conforme diagrama'),
 ('ONS','Cascata intermediária (diagrama)','Defluência mínima — proteção da ictiofauna','360','m³/s','—','Permanente','restricao','ons',12,'Trecho conforme diagrama'),
 ('ONS','Cascata intermediária (diagrama)','Defluência mínima — questões ambientais','255','m³/s','—','Permanente','restricao','ons',12,'Trecho conforme diagrama'),
 ('ONS','UHE Serra da Mesa','Defluência média segunda–sábado','615','m³/s','2026-12-31','15–31/12/2026','simulacao','ons',17,'Premissa de simulação; não constitui deliberação'),
 ('ONS','UHE Serra da Mesa','Defluência média domingos/feriados','325','m³/s','2026-12-31','15–31/12/2026','simulacao','ons',17,'Premissa de simulação; não constitui deliberação'),
 ('ONS','UHE Serra da Mesa','Afluência natural média prevista','337','m³/s','2026-12-31','15–31/12/2026','previsao','ons',18,'SMAP/ONS com ECMWF estendido'),
 ('ONS','UHE Serra da Mesa','Afluência natural relativa prevista','36','% MLT','2026-12-31','15–31/12/2026','previsao','ons',18,'SMAP/ONS com ECMWF estendido'),
 ('ONS','UHE Serra da Mesa','Volume útil final projetado','40','% VU','2026-12-31','15–31/12/2026','simulacao','ons',19,'Sob as premissas de defluência; 41% observado no gráfico'),
]

ANNEX = [
 ('Reservatórios da bacia — ONS (dados até 15/12)', ['Reservatório','Estoque','Afluência','Defluência','11ª (23/11)','Fonte'],
  lambda lk: [['Serra da Mesa','<strong>40,51% VU</strong> (diagrama 40%)','322 m³/s','439 m³/s','40,77% · 784 / 667 m³/s',lk('ons',13)],
              ['Estreito','<strong>153,89 m</strong>','1.549 m³/s','1.251 m³/s','155,56 m · 2.630 / 3.474 m³/s',lk('ons',14)],
              ['Tucuruí','<strong>34,58% VU</strong> (diagrama 35%)','4.687 m³/s','7.473 m³/s','44,66% · 4.182 / 6.863 m³/s',lk('ons',15)]],
  'Valores diários do último registro dos painéis; não são médias do período.'),
 ('Chuva observada — CEMADEN (MERGE/INPE, até 16/12)', ['Bacia','01–16/12','Climatologia de dezembro','01/10–16/12','Climatologia out–dez','% informado','Fonte'],
  lambda lk: [['Tocantins','<strong>57,9 mm</strong>','195,1 mm','317,9 mm','437,8 mm','73%',lk('cemaden',4)],
              ['Araguaia','<strong>75,6 mm</strong>','205,5 mm','361,6 mm','457,1 mm','79%',lk('cemaden',5)]],
  'O percentual informado equivale ao acumulado até 16/12 dividido pela climatologia de outubro a dezembro completos.'),
 ('Chuva prevista em 14 dias — GEFS', ['Sub-bacia','Rodada 17/12','Climatologia do período (≈)','Rodada 25/11 (11ª)','Fonte'],
  lambda lk: [['Tocantins','<strong>35 mm</strong>','≈ 108 mm','≈ 58 mm',lk('cemaden',11)],['Araguaia','<strong>38 mm</strong>','≈ 112 mm','≈ 69 mm',lk('cemaden',12)],
              ['Baixo Tocantins','<strong>39 mm</strong>','≈ 100 mm','≈ 50 mm',lk('cemaden',13)],['Serra da Mesa','<strong>49 mm</strong>','≈ 135 mm','≈ 104 mm',lk('cemaden',14)]],
  'Média do conjunto. Climatologia lida da curva azul ao fim do horizonte (leitura aproximada do gráfico).'),
 ('Índice bivariado de seca (TSI) — novembro de 2026', ['Local','Escala','Outubro','Novembro','Classe','Fonte'],
  lambda lk: [['Tucuruí','TSI-12','−1,35','<strong>−1,33</strong>','Severa',lk('cemaden',6)],['Descarreto','TSI-12','−1,19','<strong>−1,05</strong>','Moderada',lk('cemaden',6)],
              ['Serra da Mesa','TSI-6','−1,12','<strong>−0,91</strong>','Moderada',lk('cemaden',6)],['Araguatins','TSI-12','−1,31','<strong>−1,28</strong>','Moderada',lk('cemaden',6)],
              ['Conceição do Araguaia','TSI-12','−1,42','<strong>−1,40</strong>','Severa',lk('cemaden',6)]],
  'Novembro consolidado. Na 11ª, os valores de novembro eram parciais (até 24/11).'),
 ('Simulação de Serra da Mesa — comparação entre reuniões', ['Variável','11ª (24/11–31/12)','12ª (15–31/12)','Fonte'],
  lambda lk: [['Defluência média seg.–sáb.','490 m³/s','<strong>615 m³/s</strong>',lk('ons',17)],['Defluência média dom./feriados','325 m³/s','<strong>325 m³/s</strong>',lk('ons',17)],
              ['Afluência natural média prevista','451 m³/s (48% MLT)','<strong>337 m³/s (36% MLT)</strong>',lk('ons',18)],['Volume útil projetado em 31/12','≈ 41%','<strong>40%</strong>',lk('ons',19)]],
  'Premissas de simulação SMAP/ONS com previsão estendida do ECMWF; não constituem decisão da Sala.'),
 ('Energia armazenada e ENA nos subsistemas — ONS', ['Subsistema','EAR 23/11 (11ª)','EAR 15/12','ENA novembro','Fonte'],
  lambda lk: [['Norte','52%','<strong>45%</strong>','60% MLT',lk('ons',5)],['Nordeste','59%','<strong>60%</strong>','66% MLT',lk('ons',5)],
              ['Sudeste/Centro-Oeste','55%','<strong>61%</strong>','148% MLT',lk('ons',5)],['Sul','82%','<strong>85%</strong>','—',lk('ons',5)]],
  'EAR é energia armazenada do subsistema, não volume útil de uma usina. ENA do Sul não transcrita por rótulo ambíguo na lâmina.'),
]


def CATALOG(n_fig, n_cross, n_ind):
    return ('INMET/INPE, CEMADEN e ONS: dezembro seco (57,9 mm no Tocantins até 16/12), Tucuruí em 34,58% e Serra da Mesa em 40,51% do volume útil, '
            f'com projeção de 40% em 31/12. {n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')
