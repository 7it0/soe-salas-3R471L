"""Conteúdo editorial da 12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico
do Rio Paranapanema (10/12/2026, 15h). Preenchido durante a reunião, à medida que as
apresentações chegam. Layout e regras em build.py (padrão da 117ª GAOPS).

PREPARAÇÃO (a partir da NT da 11ª, 26/11/2026 — paranapanema/11a-2026-11-26/, v1.2 "Prévia técnica")
- A 11ª ficou como prévia (v1.2): não registrou encerramento, decisões nem data da próxima reunião.
- Ordem habitual das fontes na 11ª: INPE, CEMADEN, ONS, SP Águas.
- Previsto × observado a conferir hoje:
  * CEMADEN GEFS (rodada 26/11): ≈125 mm em 14 dias (até ~10/12) [11ª, C, p. 14].
  * INPE BAM (rodada 25/11): 1ª semana acima da média em grande parte da bacia [11ª, I, pp. 8–9].
  * CEMADEN GloFAS: trajetórias de cota de 24/11 a 24/12 [11ª, C, p. 16].
  * ONS simulação 25/11–31/12 (ECMWF + SMAP; defluências médias Jurumirim 430, Chavantes 670,
    Capivara 2.500, Mauá 515 m³/s) [11ª, O, pp. 18–19]. Leitura aproximada do gráfico, %VU:
      em 10/12: Jurumirim ≈87 · Chavantes ≈84 · Capivara ≈86,5 · Mauá ≈92
      picos:    Jurumirim ≈88,7 (15–17/12) · Chavantes ≈85,5 (07/12) · Capivara ≈89 (14/12)
      31/12:    Jurumirim ≈86 · Chavantes ≈75,5 · Capivara ≈81 · Mauá ≈96
      volume de espera: Jurumirim ≈95,3 → ≈93 (~20/12) → ≈90,2 (~27/12);
        Chavantes ≈95,3 → ≈93 (~19/12) → ≈86 (~26/12); Capivara 100 → 95 (~19/12) → ≈83,4 (~27/12).
- Pendências da 11ª (SP Águas / Itapetininga): sincronizar horários e zeros de réguas entre
  Porto Velho e Várzea de Cima; vazões horárias da PCH Jorda-Flor; curvas-chave e seções
  transversais; monitorar Foz Turvo; série de só 49 dias; causalidade dos alagamentos
  não atribuível exclusivamente a Jorda-Flor [11ª, SP, pp. 19–22].
- Pontos de acompanhamento da 11ª: resposta das áreas de Jurumirim, Capivara e Rosana à chuva;
  propagação pela cascata com atenção ao hidrograma a jusante de Capivara.
"""

DATE_ISO = '2026-12-10'
DATE_LONG = '10 de dezembro de 2026'
H1 = '12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico do Rio Paranapanema'
LEAD = 'Nota Técnica — Paranapanema'
PAGE_TITLE = 'Paranapanema · 12ª Reunião · Nota Técnica'
META_DESC = '12ª Reunião da Sala de Acompanhamento do Sistema Hídrico do Rio Paranapanema, 10/12/2026: Nota Técnica web com as apresentações das instituições.'
PDFNAME = 'NT_Paranapanema_12a_10-12-2026_FINAL.pdf'
YOUTUBE = '<a href="https://www.youtube.com/@anagovbr" target="_blank" rel="noopener">canal da ANA no YouTube</a>'

# chave -> (instituição, nome do arquivo recebido). Só entram as apresentações efetivamente recebidas.
SOURCES = {
 'inpe': ('INPE/INMET', 'REUNIAO_ANA_paranapanema_10122026_1.pdf'),
 'cemaden': ('CEMADEN', 'Apres._CEMADEN_Paranapanema-101226_1.pdf'),
 'ons': ('ONS', 'Apresentação_ONS_Bacia_do_rio_Paranapanema-20261210.pdf'),
}
NOT_HOSTED = {}
INI = {'inpe': 'I', 'inmet': 'I', 'cemaden': 'C', 'ons': 'O', 'sp-aguas': 'SP', 'ana': 'A', 'sgb': 'S'}
NAVL = {'inpe': 'INPE/INMET', 'inmet': 'INPE/INMET', 'cemaden': 'CEMADEN', 'ons': 'ONS', 'sp-aguas': 'SP Águas', 'ana': 'ANA', 'sgb': 'SGB'}
PENDING = 'Reunião encerrada. Decisão informada no encerramento: próxima reunião da Sala marcada para 15/01/2027. Apresentações recebidas: INPE/INMET, CEMADEN e ONS.'

# (chave, título, [parágrafos], [(página, título da figura, legenda)])
SECTIONS = [
 ('inpe', 'INPE/INMET — diagnóstico meteorológico e previsões', [
  'O trimestre setembro–novembro de 2026 fechou com chuva acima da média em toda a bacia do Paranapanema. Na série de anomalias MERGE da bacia, setembro (≈ +112 mm) e outubro (≈ +110 mm) foram os meses mais úmidos em relação à normal, e novembro manteve anomalia positiva menor, ≈ +63 mm (leitura aproximada do gráfico) [I, pp. 3, 5]. É o terceiro mês seguido acima da média, depois de um primeiro quadrimestre de 2026 com déficits (janeiro ≈ −95 mm).',
  'O parcial de dezembro, até 10/12, mostra anomalia positiva sobre a maior parte da bacia [I, p. 4]. Os rótulos do mapa (média 91,5 mm; anomalia +45,7 mm) referem-se a todo o domínio do mapa, não à bacia, e não devem ser lidos como valores da bacia. A imagem de satélite de 10/12 (14h20 UTC) mostra um sistema convectivo intenso sobre o oeste do Paraná, a sudoeste da bacia [I, p. 6].',
  'Para 11 a 13/12, o modelo MONAN prevê faixa de chuva forte, com núcleos acima de 45 mm em 24 horas, sobre o baixo Paranapanema na sexta-feira (11/12), deslocando-se para oeste e noroeste no fim de semana (leitura aproximada dos mapas) [I, p. 8]. A lâmina tem título “Modelo BAM-INPE”, mas os mapas são do MONAN. A previsão subsazonal do BAM (referência 09/12) indica anomalia positiva na semana 1 (09–15/12), sinal levemente negativo na semana 2 (16–22/12), quadro misto na semana 3 (23–29/12) e anomalia negativa na semana 4 (30/12–05/01) [I, p. 9].',
  'No sazonal, o BAM (referência novembro) indica chuva acima da média em dezembro e abaixo da média em janeiro e fevereiro de 2027 sobre a bacia, com volta a sinal positivo em março, e temperatura levemente acima da média [I, pp. 14–15]. O multimodelo CPTEC/INMET/FUNCEME para DJF 2026/27 não aponta categoria dominante de chuva na bacia e indica temperatura no tercil superior [I, p. 16]. A normal de chuva do trimestre na bacia fica entre ≈ 500 e 700 mm [I, p. 11].',
  'O El Niño segue muito forte: anomalia de +2,4 °C no Niño 3.4 em novembro, +4,0 °C no Niño 3 e +5,8 °C no Niño 1+2 [I, p. 12]. A média multimodelo prevê pico perto de +3,7 °C em janeiro de 2027 e enfraquecimento ao longo do primeiro semestre, chegando perto de +1 °C em junho (leitura aproximada do gráfico) [I, p. 13]. Próxima reunião climática do INPE: 17/12, às 9h [I, p. 16].'],
  [(3,'Precipitação e anomalias — setembro a novembro de 2026','Acumulados e anomalias mensais e do trimestre SON. Anomalia positiva sobre a bacia (contorno em vermelho) nos três meses. Os rótulos “Med.” e “Anom.” são do domínio do mapa.'),
   (4,'Precipitação acumulada e anomalia — parcial de dezembro (até 10/12)','Anomalia positiva sobre a maior parte da bacia. Os rótulos (91,5 mm; +45,7 mm) são do domínio inteiro, não da bacia.'),
   (5,'Evolução da anomalia de chuva na bacia — outubro/2025 a novembro/2026','Série MERGE. Setembro a novembro com anomalia positiva; valores lidos do gráfico são aproximados.'),
   (6,'Imagem de satélite — 10/12/2026, 14h20 UTC','Sistema convectivo intenso sobre o oeste do Paraná, a sudoeste da bacia. Contexto do dia; não é acumulado de chuva.'),
   (8,'Previsão de chuva diária para 11 a 13/12 — MONAN','Faixa de chuva forte sobre o baixo curso em 11/12, migrando para oeste e noroeste no fim de semana. Título da lâmina cita o BAM; os mapas são do MONAN.'),
   (9,'Previsão subsazonal de anomalia de chuva — quatro semanas (BAM, ref. 09/12)','Semana 1 positiva; semana 2 levemente negativa; semana 3 mista; semana 4 negativa sobre a bacia.'),
   (11,'Normal climatológica de precipitação e temperatura — DJF (1981–2010)','Na bacia, a chuva normal do trimestre fica entre ≈ 500 e 700 mm.'),
   (12,'Diagnóstico do El Niño — anomalia de TSM, novembro de 2026','Niño 3.4 em +2,4 °C; aquecimento máximo junto à costa da América do Sul (Niño 1+2 em +5,8 °C).'),
   (13,'Previsão do Niño 3.4 — janeiro a junho de 2027','Média multimodelo com pico perto de +3,7 °C em janeiro e enfraquecimento gradual (leitura aproximada).'),
   (14,'Previsão sazonal de anomalia de chuva — dezembro/2026 a março/2027 (BAM)','Dezembro positivo; janeiro e fevereiro negativos sobre a bacia; março positivo.'),
   (15,'Previsão sazonal de anomalia de temperatura — dezembro/2026 a março/2027 (BAM)','Temperatura levemente acima da média na bacia.'),
   (16,'Prognóstico multimodelo para DJF 2026/27 — temperatura e chuva','Tercil mais provável. Temperatura no tercil superior; chuva sem categoria dominante na bacia.')]),
 ('cemaden', 'CEMADEN — chuva, índices de umidade, vazões e previsões hidrológicas', [
  'Dezembro soma 91,8 mm na bacia de 01 a 09/12, para uma climatologia de 144,1 mm no mês inteiro, com 11,9 mm só em 09/12. No ano hidrológico (01/10 a 09/12), o acumulado chega a 472,3 mm, acima da climatologia de outubro a dezembro (392,1 mm) [C, p. 4]. A lâmina traz o rótulo “122% da MLT”; a razão entre os dois valores mostrados dá ≈ 120%, e a base do percentual não está explícita. Na série mensal, setembro (≈ 262 mm), outubro (≈ 205 mm) e novembro (≈ 177 mm) ficaram acima da climatologia (leitura aproximada do gráfico). Nos últimos 30 dias (09/11 a 09/12), a bacia recebeu de 150 a 300 mm, com anomalia positiva na maior parte da área [C, pp. 2–3].',
  'Os índices de seca confirmam o quadro úmido: SPI-3 e SPI-6 de novembro predominantemente entre +2,0 e +2,5; o Índice Integrado de Seca classifica os 285 municípios da região em condição normal (nenhum em seca) nas escalas de 3 e 6 meses; e o IARA de dezembro (parcial) coloca 45 municípios (15,8%) como muito úmidos, 214 (75,1%) como semissaturados e 26 (9,1%) como saturados [C, pp. 5–7].',
  'O índice bivariado chuva–vazão (TSI) de novembro, agora com o mês fechado, reforça o excesso. No TSI-3, as três sub-bacias estão em excesso excepcional: Rosana 2,49, Capivara 2,55 e Jurumirim 2,37 (em outubro: 2,04, 2,10 e 1,26). No TSI-6, Rosana (1,85) e Capivara (1,92) estão em excesso extremo, e Jurumirim (1,35) em excesso severo, depois de 0,57 em outubro [C, pp. 9–10]. As vazões médias mensais de setembro a novembro ficaram na faixa entre o percentil 90 e o máximo histórico em Rosana, Capivara e Jurumirim; em novembro, ≈ 3.850 m³/s em Rosana, ≈ 3.550 m³/s em Capivara e ≈ 600 m³/s em Jurumirim (leitura aproximada) [C, p. 11].',
  'O GEFS (rodada de 10/12, 00 UTC) prevê ≈ 158 mm na bacia em 14 dias (até ≈ 24/12), acima da climatologia do período (≈ 105 mm), com ≈ 45 mm até 13/12 e ≈ 93 mm até 17/12 (leitura aproximada do gráfico) [C, p. 15]. A primeira semana (10 a 17/12) concentra a chuva, com 60 a 150 mm na bacia e volumes maiores no baixo curso; a segunda semana fica perto da normal [C, pp. 12–14]. Para a 3ª e a 4ª semanas, CFS e ECMWF divergem: o ECMWF indica chuva abaixo da média no Sudeste entre 28/12 e 04/01, e o CFS sinal úmido no Sul [C, p. 16].',
  'O GloFAS (rodada de 08/12) prevê, para o Paranapanema em Capivara/Jataizinho, subida da cota média do conjunto para ≈ 420 cm por volta de 14/12, acima do limiar de cheia do próprio modelo (314 cm), mantendo-se perto de 340–350 cm até o início de janeiro; em Salto Grande, a cota fica estável até o fim de dezembro, com espalhamento maior na virada do ano [C, p. 17]. No sazonal, o GloFAS indica vazões muito acima da média em dezembro e na faixa média em janeiro e fevereiro, e os multimodelos europeu e norte-americano indicam chuva acima da normal no Sul do Brasil em JFM [C, pp. 21–22]. O El Niño segue em +2,4 °C (06/12), com ≈ 60% de chance, segundo o CPC/NOAA, de superar os eventos históricos (RONI ≥ 2,5 °C) em OND e NDJ [C, pp. 18–20].'],
  [(2,'Precipitação acumulada e anomalia — 09/11 a 09/12/2026','150 a 300 mm na bacia; anomalia positiva na maior parte da área.'),
   (3,'Precipitação acumulada e anomalia — ano hidrológico (01/10 a 09/12)','Anomalia positiva em quase toda a bacia.'),
   (4,'Evolução mensal da precipitação na bacia — desde dezembro de 2024','472,3 mm de 01/10 a 09/12 (climatologia OND 392,1 mm); 91,8 mm em dezembro até 09/12. Rótulo de 122% da MLT com base não explícita.'),
   (5,'SPI-3 e SPI-6 — novembro de 2026','Anomalia padronizada de chuva fortemente positiva (+2,0 a +2,5) em quase toda a região.'),
   (6,'Índice Integrado de Seca (IIS-3 e IIS-6) — novembro de 2026','Os 285 municípios em condição normal; nenhum em seca.'),
   (7,'IARA — dezembro de 2026 (parcial)','15,8% dos municípios muito úmidos, 75,1% semissaturados e 9,1% saturados.'),
   (9,'TSI-6 — novembro de 2026','Rosana e Capivara em excesso extremo; Jurumirim em excesso severo.'),
   (10,'TSI-3 — novembro de 2026','Excesso excepcional em Rosana (2,49), Capivara (2,55) e Jurumirim (2,37).'),
   (11,'Vazões médias mensais de 2026 — Rosana, Capivara e Jurumirim','Setembro a novembro entre o percentil 90 e o máximo histórico (MLT 1991–2020).'),
   (12,'GEFS — chuva acumulada e anomalia na 1ª semana (10 a 17/12)','60 a 150 mm na bacia; anomalia positiva, maior no baixo curso.'),
   (14,'GEFS — chuva acumulada e anomalia em 14 dias (10 a 24/12)','Acumulados de 125 a 250 mm na região; anomalia positiva sobre a bacia.'),
   (15,'GEFS — previsão de chuva na bacia em 14 dias (10/12)','Média do conjunto em ≈ 158 mm até 24/12, acima da climatologia (≈ 105 mm).'),
   (16,'Tendência para a 3ª e 4ª semanas — CFS e ECMWF','Sinais divergentes: ECMWF seco no Sudeste em 28/12–04/01; CFS úmido no Sul.'),
   (17,'GloFAS — previsão de cotas até 06/01/2027','Capivara/Jataizinho acima do limiar de cheia do modelo (314 cm), com pico ≈ 420 cm perto de 14/12.'),
   (19,'Probabilidades de intensidade do El Niño — CPC/NOAA','El Niño muito forte até DJF; neutralidade mais provável a partir do outono de 2027.'),
   (21,'Previsão sazonal multimodelo de chuva — JFM 2027','Modelos europeus e norte-americanos com chuva acima da normal no Sul do Brasil.'),
   (22,'GloFAS — previsão hidrológica sazonal (dezembro a fevereiro)','Vazões muito acima da média em dezembro; faixa média em janeiro e fevereiro.')]),
 ('ons', 'ONS — condições hidrológicas, armazenamento e perspectivas', [
  'No Sistema Interligado, o Sul segue com afluências muito acima da média (316% da MLT em novembro) e o Sudeste fechou novembro em 148% da MLT [O, p. 4]. Os armazenamentos em 08/12 eram de 60% no Sudeste/Centro-Oeste, 85% no Sul, 59% no Nordeste e 48% no Norte [O, p. 5].',
  'No Sudeste, o Paranapanema continua sendo a bacia com maior afluência relativa: a energia natural afluente de dezembro (até 08/12) está em 235% da MLT, acima de Paraná (158%), Grande (145%) e Paranaíba (81%), mas abaixo do pico de setembro e dos patamares de outubro e novembro [O, p. 9]. A energia armazenada na bacia segue em 81% (08/12), contra 68% em 2025 e 64% em 2024 na mesma data [O, p. 10].',
  'No IPDO de 09/12, o volume útil era de 80,8% em Jurumirim, 79,2% em Chavantes, 82,6% em Capivara e 93,3% em Mauá [O, p. 8]. No início da semana operativa (05/12), Jurumirim, Chavantes e Capivara estavam na faixa normal da Resolução ANA nº 132/2022, sem restrição de defluência [O, p. 13]. Em 08/12, Jurumirim recebia 486 m³/s e liberava 333 m³/s; Chavantes recebia 571 m³/s e liberava 881 m³/s; Capivara recebia 4.094 m³/s e liberava 3.929 m³/s, com novo pulso de afluência no fim do período [O, pp. 14–16].',
  'A simulação de 09 a 31/12 (SMAP/ONS com chuva do ECMWF) usa defluências médias de 405 m³/s em Jurumirim, 715 m³/s em Chavantes, 490 m³/s em Mauá e 3.070 m³/s em Capivara [O, p. 18]. Nas curvas (leitura aproximada do gráfico), Jurumirim sobe devagar até ≈ 83% e termina o mês perto de ≈ 82,5%; Chavantes cai de forma contínua até ≈ 73,6%; Capivara oscila entre ≈ 80,7% e ≈ 83,5% e fecha perto de ≈ 80,8%; Mauá vai a ≈ 97% já em 10/12 e se mantém [O, p. 19].',
  'O ponto de atenção é o volume de espera, que cai em degraus na segunda quinzena: em Jurumirim, de ≈ 95% para ≈ 93% (19/12) e ≈ 85% (26/12); em Chavantes, de ≈ 95% para ≈ 93% (19/12) e ≈ 75% (26/12); em Capivara, de 100% para 95% (19/12) e ≈ 83,4% (26/12) [O, p. 19]. No fim do mês, os três reservatórios ficam a poucos pontos percentuais do limite de espera (Chavantes praticamente encostado nele), o que torna a operação sensível a eventos de chuva acima do previsto.'],
  [(4,'Afluências nos subsistemas do SIN — 2025–2026','ENA mensal em % da MLT. Sul em 316% e Sudeste em 148% em novembro.'),
   (5,'Armazenamento nos subsistemas do SIN — até 08/12','Sudeste/Centro-Oeste em 60%, Sul em 85%, Nordeste em 59% e Norte em 48%.'),
   (8,'Bacia do Paranapanema — usinas e armazenamento (IPDO 09/12)','Jurumirim 80,8%, Chavantes 79,2%, Capivara 82,6% e Mauá 93,3% do volume útil.'),
   (9,'Energias naturais afluentes das bacias do Sudeste/Centro-Oeste','Paranapanema em 235% da MLT em dezembro (até 08/12), a maior entre as bacias mostradas.'),
   (10,'Energia armazenada na bacia do Paranapanema — 2024 a 2026','81% em 08/12, acima de 2025 (68%) e 2024 (64%).'),
   (11,'Armazenamento em Jurumirim, Chavantes e Capivara — 2024 a 2026','Os três reservatórios em patamar acima dos dois anos anteriores desde setembro.'),
   (13,'Resolução ANA nº 132/2022 — faixas operativas','Níveis de 05/12 na faixa normal (40–100%), sem restrição de defluência.'),
   (14,'UHE Jurumirim — afluência, defluência e volume útil','Em 08/12: afluência 486 m³/s, defluência 333 m³/s, VU 81%, volume de espera 95%.'),
   (15,'UHE Chavantes — afluência, defluência e volume útil','Em 08/12: afluência 571 m³/s, defluência 881 m³/s, VU 79%, volume de espera 95%.'),
   (16,'UHE Capivara — afluência, defluência e volume útil','Em 08/12: afluência 4.094 m³/s, defluência 3.929 m³/s, VU 83%, volume de espera 100%.'),
   (18,'Premissas da simulação — 09 a 31/12/2026','SMAP/ONS com chuva do ECMWF; defluências médias e restrições hidráulicas de cada usina.'),
   (19,'Evolução simulada dos armazenamentos e do volume de espera — até 31/12','Volume de espera cai em degraus em 19/12 e 26/12; Chavantes termina o mês encostado no limite.')]),
]

EXEC_TITLE = 'Bacia mantém 81% de energia armazenada e afluência em 235% da MLT; chuva forte volta entre 11 e 15/12, e o volume de espera aperta no fim do mês'
EXEC_PARAS = [
 'O Paranapanema segue como a bacia mais úmida do Sudeste. A energia natural afluente de dezembro (até 08/12) está em 235% da MLT, abaixo dos patamares de outubro e novembro, mas ainda bem acima da média, e a energia armazenada na bacia se mantém em 81%, o mesmo patamar da reunião anterior [O, pp. 9–10]. O INPE/INMET confirma três meses seguidos de chuva acima da média (setembro a novembro) e anomalia positiva também no parcial de dezembro [I, pp. 3–5]. O CEMADEN registra 472,3 mm no ano hidrológico (climatologia OND: 392,1 mm) e, com novembro fechado, o TSI-3 em excesso excepcional em Rosana (2,49), Capivara (2,55) e Jurumirim (2,37) [C, pp. 4, 10].',
 'Os reservatórios estão estáveis perto de 80% do volume útil (IPDO 09/12: Jurumirim 80,8%, Chavantes 79,2%, Capivara 82,6%) e Mauá está em 93,3% [O, p. 8]. Esses valores ficaram de 4 a 6 pontos percentuais abaixo do que a simulação apresentada na reunião anterior projetava para esta data; em Mauá, ficaram acima. Capivara recebeu novo pulso de afluência no fim do período, com 4.094 m³/s em 08/12 [O, p. 16].',
 'A chuva volta com força: o GEFS prevê ≈ 158 mm na bacia em 14 dias, acima da climatologia (≈ 105 mm), concentrados na primeira semana [C, pp. 12, 15]; o MONAN prevê núcleos acima de 45 mm em 24 horas sobre o baixo curso em 11/12, e o BAM mantém anomalia positiva na semana de 09 a 15/12 [I, pp. 8–9]. O GloFAS leva o Paranapanema em Capivara/Jataizinho a ≈ 420 cm perto de 14/12, acima do limiar de cheia do modelo [C, p. 17]. Na simulação do ONS até 31/12, o volume de espera de Jurumirim, Chavantes e Capivara cai em degraus em 19/12 e 26/12, e os três reservatórios terminam o mês a poucos pontos percentuais desse limite — Chavantes praticamente encostado nele [O, p. 19].',
 'No horizonte sazonal, o El Niño muito forte (Niño 3.4 em +2,4 °C) deve atingir o pico em janeiro de 2027. O BAM indica janeiro e fevereiro com chuva abaixo da média na bacia, e o multimodelo nacional não aponta categoria dominante de chuva no trimestre DJF [I, pp. 12–16].']
METRICS = [
 ('Energia armazenada · bacia', '81%', 'ONS · 08/12 · 68% em 2025'),
 ('ENA Paranapanema · dezembro', '235% MLT', 'ONS · parcial até 08/12'),
 ('Capivara · afluência', '4.094 m³/s', 'ONS · 08/12 · defluência 3.929 m³/s'),
 ('GEFS · 14 dias na bacia', '≈ 158 mm', 'CEMADEN · rodada 10/12 · climatologia ≈ 105 mm'),
]

# Valores da 11ª (26/11/2026) para o quadro de comparação; linhas sem valor atual não são exibidas.
COMP_TITLE = 'Comparação com a 11ª reunião (26/11/2026)'
COMP_HEAD = ['Indicador', '11ª · 26/11', '12ª · 10/12', 'Leitura']
PREV = [
 # (indicador, valor na 11ª com fonte, chave atual, página atual, valor atual, leitura)
 ('ENA · Paranapanema', '338% MLT (nov. até 24/11) [11ª, O, p. 9]', 'ons', 9, '235% MLT (dez. até 08/12)', 'Afluência recua, mas segue mais que o dobro da média'),
 ('Energia armazenada · bacia', '81% (24/11) [11ª, O, p. 10]', 'ons', 10, '81% (08/12)', 'Estável'),
 ('Jurumirim · volume útil', '83,7% (IPDO 26/11); simulado p/ 10/12 ≈ 87% [11ª, O, pp. 8, 19]', 'ons', 8, '80,8% (IPDO 09/12)', '≈ 6 p.p. abaixo do simulado na 11ª'),
 ('Chavantes · volume útil', '81,4% (IPDO 26/11); simulado p/ 10/12 ≈ 84% [11ª, O, pp. 8, 19]', 'ons', 8, '79,2% (IPDO 09/12)', '≈ 5 p.p. abaixo do simulado; deplecionando'),
 ('Capivara · volume útil', '79,3% (IPDO 26/11); simulado p/ 10/12 ≈ 86,5% [11ª, O, pp. 8, 19]', 'ons', 8, '82,6% (IPDO 09/12)', 'Subiu, mas ≈ 4 p.p. abaixo do simulado'),
 ('Mauá · volume útil', '95,1% (IPDO 26/11); simulado p/ 10/12 ≈ 92% [11ª, O, pp. 8, 19]', 'ons', 8, '93,3% (IPDO 09/12)', 'Acima do simulado'),
 ('Capivara · afluência / defluência', '2.286 / 2.286 m³/s (24/11) [11ª, O, p. 16]', 'ons', 16, '4.094 / 3.929 m³/s (08/12)', 'Novo pulso de afluência'),
 ('Volume de espera no fim de dezembro', 'Jurumirim ≈ 90,2% · Chavantes ≈ 86% · Capivara ≈ 83,4% [11ª, O, p. 19]', 'ons', 19, 'Jurumirim ≈ 85% · Chavantes ≈ 75% · Capivara ≈ 83,4%', 'Trajetória mais baixa em Jurumirim e Chavantes; confirmar com o ONS'),
 ('Anomalia de chuva na bacia · novembro', 'Mês em curso na 11ª', 'inpe', 5, '≈ +63 mm (MERGE)', 'Terceiro mês seguido acima da média'),
 ('Precipitação acumulada na bacia · mês', '164,5 mm (01–25/11) [11ª, C, p. 4]', 'cemaden', 4, '91,8 mm (01–09/12; clim. dez. 144,1 mm)', '64% da climatologia do mês em 9 dias'),
 ('Precipitação desde 1º/10', '368,7 mm (até 25/11) [11ª, C, p. 4]', 'cemaden', 4, '472,3 mm (até 09/12)', '+103,6 mm entre 26/11 e 09/12 (diferença dos acumulados)'),
 ('GEFS previsto × observado', '≈ 125 mm previstos em 14 dias (rodada 26/11) [11ª, C, p. 14]', 'cemaden', 4, '≈ 104 mm observados (26/11–09/12)', '≈ 83% do previsto; diferença dos acumulados do CEMADEN'),
 ('GEFS · 14 dias na bacia', '≈ 125 mm (rodada 26/11) [11ª, C, p. 14]', 'cemaden', 15, '≈ 158 mm (rodada 10/12)', 'Previsão mais úmida que a da 11ª'),
 ('TSI-3 · Rosana / Capivara / Jurumirim', '2,21 / 2,30 / 2,11 (nov. parcial) [11ª, C, p. 10]', 'cemaden', 10, '2,49 / 2,55 / 2,37 (nov. fechado)', 'Excesso excepcional reforçado'),
 ('TSI-6 · Rosana / Capivara / Jurumirim', '1,80 / 1,86 / 1,12 (nov. parcial) [11ª, C, p. 9]', 'cemaden', 9, '1,85 / 1,92 / 1,35 (nov. fechado)', 'Jurumirim sobe para excesso severo'),
]
def COMP_ROWS(lk):
    return [[ind, prev, f'<strong>{cur}</strong> ' + lk(k, p), leit] for ind, prev, k, p, cur, leit in PREV if cur and k in SOURCES]
COMP_NOTE = '<p class="small">Valores da 11ª conforme a <a href="../11a-2026-11-26/index.html">NT de 26/11/2026</a> (prévia técnica, v1.2). Projeções e volumes de espera da simulação do ONS lidos do gráfico (≈, leitura aproximada). Datas de referência distintas entre instituições foram preservadas. O observado entre 26/11 e 09/12 foi calculado pela diferença entre os acumulados do CEMADEN nas duas reuniões.</p>'

CROSS_PARAS = [
 'Convergência: o INPE/INMET registra anomalia positiva de chuva na bacia em setembro, outubro, novembro e no parcial de dezembro, e o ONS mostra a ENA do Paranapanema muito acima da MLT em todo o período e a energia armazenada estável em 81%.',
 'Previsto × observado: a simulação apresentada na reunião anterior projetava para esta data Jurumirim ≈ 87%, Chavantes ≈ 84% e Capivara ≈ 86,5%. O IPDO de 09/12 registra 80,8%, 79,2% e 82,6%. A diferença, de 4 a 6 pontos percentuais, sugere afluências abaixo das previstas ou defluências maiores que as premissas; vale pedir a explicação ao ONS.',
 'Atenção operacional: o MONAN prevê chuva forte sobre o baixo curso em 11/12, exatamente na área de Capivara, que já recebeu novo pulso de 4.094 m³/s em 08/12. Na segunda quinzena, o BAM indica chuva abaixo da média, o que favorece a redução programada do volume de espera — mas, se a chuva superar o previsto, Chavantes e Jurumirim chegam ao fim do mês com pouca folga.',
 'Previsto × observado (chuva): o GEFS da reunião anterior previa ≈ 125 mm na bacia em 14 dias; a diferença entre os acumulados do CEMADEN (368,7 mm até 25/11 e 472,3 mm até 09/12) indica ≈ 104 mm no período, cerca de 83% do previsto — coerente com reservatórios um pouco abaixo do simulado pelo ONS.',
 'Atenção operacional (Capivara): três fontes apontam para o mesmo trecho e a mesma semana — MONAN com chuva forte no baixo curso em 11/12, GEFS com a maior parte dos ≈ 158 mm na primeira semana e GloFAS com Capivara/Jataizinho acima do limiar de cheia do modelo perto de 14/12 —, enquanto o ONS já registra 4.094 m³/s de afluência em Capivara.',
 'Divergência documental: as trajetórias do volume de espera no fim de dezembro mudaram em relação à reunião anterior (Jurumirim de ≈ 90,2% para ≈ 85%; Chavantes de ≈ 86% para ≈ 75%). Os dois valores ficam registrados, com pedido de confirmação.']
CROSS = [
 ('Chuva observada × afluência', 'INPE/INMET: anomalia positiva em set, out e nov (≈ +112, +110 e +63 mm) e no parcial de dezembro [I, pp. 4–5].', 'ONS: ENA do Paranapanema em 235% da MLT em dezembro (até 08/12) [O, p. 9].', 'Convergência', 'Bacia segue em regime úmido; afluência recua desde o pico de setembro.'),
 ('Simulação da 11ª × IPDO de hoje', 'ONS (11ª): Jurumirim ≈ 87%, Chavantes ≈ 84%, Capivara ≈ 86,5% simulados para 10/12 [11ª, O, p. 19].', 'ONS: 80,8%, 79,2% e 82,6% no IPDO de 09/12 [O, p. 8].', 'Divergência documental', 'Reservatórios 4–6 p.p. abaixo do simulado; pedir ao ONS a explicação (afluência × defluência).'),
 ('Chuva prevista × Capivara', 'INPE: MONAN com núcleos > 45 mm/24 h no baixo curso em 11/12; BAM positivo em 09–15/12 [I, pp. 8–9].', 'ONS: Capivara com afluência de 4.094 m³/s e defluência de 3.929 m³/s em 08/12 [O, p. 16].', 'Atenção operacional', 'Acompanhar defluências de Capivara e o hidrograma a jusante durante o evento de 11 a 13/12.'),
 ('Volume de espera × armazenamento simulado', 'ONS: volume de espera cai em 19/12 e 26/12 (Jurumirim ≈ 85%, Chavantes ≈ 75%, Capivara ≈ 83,4%) [O, p. 19].', 'ONS: armazenamento simulado em 31/12 de ≈ 82,5%, ≈ 73,6% e ≈ 80,8% [O, p. 19].', 'Atenção operacional', 'Pouca folga no fim do mês, sobretudo em Chavantes.'),
 ('Trajetória do volume de espera', 'ONS (11ª): Jurumirim ≈ 90,2% e Chavantes ≈ 86% no fim de dezembro [11ª, O, p. 19].', 'ONS: Jurumirim ≈ 85% e Chavantes ≈ 75% no fim de dezembro [O, p. 19].', 'Divergência documental', 'Confirmar com o ONS qual trajetória está vigente.'),
 ('GEFS da 11ª × chuva observada', 'CEMADEN (11ª): GEFS com ≈ 125 mm em 14 dias a partir de 26/11 [11ª, C, p. 14].', 'CEMADEN: 368,7 mm até 25/11 e 472,3 mm até 09/12, ou seja, ≈ 104 mm no período [C, p. 4].', 'Convergência', 'Chuva realizada perto de 83% do previsto; ordem de grandeza confirmada.'),
 ('Chuva prevista — curto prazo', 'CEMADEN: GEFS com ≈ 158 mm em 14 dias, ≈ 93 mm até 17/12 [C, p. 15].', 'INPE: MONAN com núcleos > 45 mm/24 h em 11/12; BAM positivo em 09–15/12 [I, pp. 8–9].', 'Convergência', 'Semana de 10 a 17/12 concentra a chuva, com volumes maiores no baixo curso.'),
 ('GloFAS × operação de Capivara', 'CEMADEN: Capivara/Jataizinho com cota média ≈ 420 cm perto de 14/12, acima do limiar de cheia do modelo (314 cm) [C, p. 17].', 'ONS: Capivara com afluência de 4.094 m³/s e defluência de 3.929 m³/s em 08/12; simulação com defluência média de 3.070 m³/s [O, pp. 16, 18].', 'Atenção operacional', 'Limiar do GloFAS é do modelo, não oficial; confrontar com a defluência praticada e a régua de Jataizinho.'),
 ('TSI × ENA', 'CEMADEN: TSI-3 em excesso excepcional (2,37 a 2,55) e vazões entre P90 e o máximo histórico em set–nov [C, pp. 10–11].', 'ONS: ENA do Paranapanema em 235% da MLT em dezembro e energia armazenada em 81% [O, pp. 9–10].', 'Convergência', 'Excesso hídrico confirmado por índices de chuva–vazão e pela operação.'),
 ('Acumulado do ano hidrológico', 'CEMADEN: rótulo “122% da MLT” [C, p. 4].', 'CEMADEN: 472,3 mm observados × 392,1 mm de climatologia OND (≈ 120%) [C, p. 4].', 'Divergência documental', 'Pequena diferença; confirmar a base do percentual.'),
 ('Sinal sazonal', 'INPE: BAM com janeiro e fevereiro abaixo da média na bacia [I, p. 14].', 'CEMADEN: multimodelos europeu e norte-americano com chuva acima da normal no Sul em JFM; GloFAS na faixa média em jan–fev [C, pp. 21–22].', 'Diferença de escala', 'Sinais sazonais divergentes; acompanhar a reunião climática de 17/12.'),
 ('Itapetininga · Rio Turvo', 'Telemetria ANA/SNIRH (PCH Jorda-Flor Jusante, 64007000): ≈ 105 mm de 1º a 10/12; nível entre 2,2 e 2,3 m na semana e 1,78 m às 10h de 10/12 (consulta da equipe).', 'Imprensa (10/12): alagamentos pontuais por chuva em 9/12 em Itapetininga, sem menção a subida do rio.', 'Complementar', 'Sem sinal de pulso de cheia no Turvo até a manhã de 10/12; posto de Porto Velho (5E-006) sem telemetria recente.'),
]
FOLLOW = [
 ('Decisão da reunião', 'Próxima reunião da Sala de Acompanhamento do Sistema Hídrico do Rio Paranapanema marcada para 15/01/2027.'),
 ('ONS', 'Explicar a diferença entre o armazenamento simulado na 11ª para 10/12 e o verificado no IPDO de 09/12 (4–6 p.p. abaixo).'),
 ('ONS', 'Confirmar a trajetória vigente do volume de espera de Jurumirim e Chavantes no fim de dezembro (≈ 85% e ≈ 75% hoje; ≈ 90,2% e ≈ 86% na 11ª).'),
 ('ONS', 'Acompanhar as defluências de Capivara e o hidrograma a jusante durante a chuva prevista para 11 a 13/12.'),
 ('INPE/INMET', 'Verificar na próxima reunião a realização da anomalia positiva da semana 09–15/12 e do sinal negativo previsto a partir da segunda quinzena.'),
 ('INPE/INMET', 'Confirmar o modelo da lâmina de previsão de curto prazo (título cita o BAM; mapas do MONAN).'),
 ('CEMADEN', 'Confirmar a base do rótulo “122% da MLT” do ano hidrológico (razão dos acumulados mostrados ≈ 120%).'),
 ('CEMADEN / ONS', 'Comparar na próxima reunião a cota prevista pelo GloFAS em Capivara/Jataizinho (pico ≈ 420 cm perto de 14/12) com a régua observada e a defluência de Capivara.'),
 ('SP Águas', 'Informar a leitura atual em Porto Velho e Várzea de Cima, a cota de referência (“nível normal”) e o andamento das pendências da 11ª (sincronização dos postos, vazões horárias da PCH Jorda-Flor, curvas-chave).'),
]

# (instituição, local, indicador, valor, unidade, data, período, tipo, chave_fonte, página, observação)
IND = [
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de precipitação (MERGE)','112','mm','2026-09','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de precipitação (MERGE)','110','mm','2026-10','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de precipitação (MERGE)','63','mm','2026-11','Mensal','observado','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de precipitação (MERGE)','-95','mm','2026-01','Mensal','historico','inpe',5,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de precipitação — parcial','positiva','—','2026-12-10','01–10/12','observado','inpe',4,'Rótulos do mapa (91,5 mm; +45,7 mm) são do domínio inteiro'),
 ('INPE/INMET','Baixo Paranapanema','Chuva prevista (MONAN) — núcleos','> 45','mm/24 h','2026-12-11','Dia 11/12','previsao','inpe',8,'Leitura aproximada do mapa'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de chuva prevista (BAM) — semana 1','positiva','—','2026-12-09','09–15/12','previsao','inpe',9,'Referência 09/12'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de chuva prevista (BAM) — semana 2','levemente negativa','—','2026-12-09','16–22/12','previsao','inpe',9,'Referência 09/12'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de chuva prevista (BAM) — semana 3','mista','—','2026-12-09','23–29/12','previsao','inpe',9,'Referência 09/12'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de chuva prevista (BAM) — semana 4','negativa','—','2026-12-09','30/12–05/01','previsao','inpe',9,'Referência 09/12'),
 ('INPE/INMET','Bacia do Paranapanema','Chuva normal DJF (1981–2010)','500 a 700','mm','1981-2010','DJF','historico','inpe',11,'Leitura aproximada do mapa'),
 ('INPE/INMET','Pacífico equatorial','Anomalia de TSM — Niño 3.4','2,4','°C','2026-11','Mensal','indice_diagnostico','inpe',12,''),
 ('INPE/INMET','Pacífico equatorial','Anomalia de TSM — Niño 3','4,0','°C','2026-11','Mensal','indice_diagnostico','inpe',12,''),
 ('INPE/INMET','Pacífico equatorial','Anomalia de TSM — Niño 1+2','5,8','°C','2026-11','Mensal','indice_diagnostico','inpe',12,''),
 ('INPE/INMET','Pacífico equatorial','Anomalia de TSM — Niño 4','0,0','°C','2026-11','Mensal','indice_diagnostico','inpe',12,''),
 ('INPE/INMET','Pacífico equatorial','Niño 3.4 previsto — pico (média multimodelo)','3,7','°C','2027-01','Mensal','previsao','inpe',13,'Leitura aproximada do gráfico'),
 ('INPE/INMET','Bacia do Paranapanema','Anomalia de chuva prevista (BAM sazonal)','positiva em dez; negativa em jan e fev; positiva em mar','—','2026-11','Dez/26–Mar/27','previsao','inpe',14,'Mês de referência 11/2026'),
 ('INPE/INMET','Bacia do Paranapanema','Prognóstico multimodelo DJF — chuva','sem categoria dominante','—','2026-11','DJF 2026/27','previsao','inpe',16,''),
 ('INPE/INMET','Bacia do Paranapanema','Prognóstico multimodelo DJF — temperatura','tercil superior','—','2026-11','DJF 2026/27','previsao','inpe',16,''),
 ('CEMADEN','Bacia do Paranapanema','Precipitação acumulada','91,8','mm','2026-12-09','01–09/12','observado','cemaden',4,'Climatologia de dezembro: 144,1 mm'),
 ('CEMADEN','Bacia do Paranapanema','Precipitação acumulada — ano hidrológico','472,3','mm','2026-12-09','01/10–09/12','observado','cemaden',4,'Climatologia OND: 392,1 mm; rótulo 122% da MLT'),
 ('CEMADEN','Bacia do Paranapanema','Precipitação diária','11,9','mm','2026-12-09','Dia 09/12','observado','cemaden',4,''),
 ('CEMADEN','Bacia do Paranapanema','Precipitação mensal','177','mm','2026-11','Mensal','observado','cemaden',4,'Leitura aproximada do gráfico'),
 ('CEMADEN','Região do Paranapanema','IIS-3 e IIS-6 — municípios em seca','0','municípios (de 285)','2026-11','Mensal','indice_diagnostico','cemaden',6,'Todos em condição normal'),
 ('CEMADEN','Região do Paranapanema','IARA — municípios semissaturados','214','municípios (75,1% de 285)','2026-12','Dezembro parcial','indice_diagnostico','cemaden',7,'Muito úmido 45 (15,8%); saturado 26 (9,1%)'),
 ('CEMADEN','UHE Rosana','TSI-3','2,49','—','2026-11','3 meses','indice_diagnostico','cemaden',10,'Excesso excepcional; outubro 2,04'),
 ('CEMADEN','UHE Capivara','TSI-3','2,55','—','2026-11','3 meses','indice_diagnostico','cemaden',10,'Excesso excepcional; outubro 2,10'),
 ('CEMADEN','UHE Jurumirim','TSI-3','2,37','—','2026-11','3 meses','indice_diagnostico','cemaden',10,'Excesso excepcional; outubro 1,26'),
 ('CEMADEN','UHE Rosana','TSI-6','1,85','—','2026-11','6 meses','indice_diagnostico','cemaden',9,'Excesso extremo; outubro 1,44'),
 ('CEMADEN','UHE Capivara','TSI-6','1,92','—','2026-11','6 meses','indice_diagnostico','cemaden',9,'Excesso extremo; outubro 1,48'),
 ('CEMADEN','UHE Jurumirim','TSI-6','1,35','—','2026-11','6 meses','indice_diagnostico','cemaden',9,'Excesso severo; outubro 0,57'),
 ('CEMADEN','UHE Rosana','Vazão média mensal','3.850','m³/s','2026-11','Mensal','observado','cemaden',11,'Leitura aproximada do gráfico'),
 ('CEMADEN','UHE Capivara','Vazão média mensal','3.550','m³/s','2026-11','Mensal','observado','cemaden',11,'Leitura aproximada do gráfico'),
 ('CEMADEN','UHE Jurumirim','Vazão média mensal','600','m³/s','2026-11','Mensal','observado','cemaden',11,'Leitura aproximada do gráfico'),
 ('CEMADEN','Bacia do Paranapanema','Chuva prevista em 14 dias (GEFS, média do conjunto)','158','mm','2026-12-10','10–24/12','previsao','cemaden',15,'Climatologia ≈ 105 mm; leitura aproximada'),
 ('CEMADEN','Bacia do Paranapanema','Chuva prevista até 17/12 (GEFS)','93','mm','2026-12-10','10–17/12','previsao','cemaden',15,'Leitura aproximada do gráfico'),
 ('CEMADEN','Rio Paranapanema · Capivara/Jataizinho','Cota prevista — pico (GloFAS, média do conjunto)','420','cm','2026-12-14','08/12–06/01','previsao','cemaden',17,'Limiar de cheia do modelo 314 cm; alerta 276 cm; leitura aproximada'),
 ('CEMADEN','Pacífico equatorial','Anomalia de TSM (Niño 3.4)','2,4','°C','2026-12-06','Diário','indice_diagnostico','cemaden',18,'NOAA Coral Reef Watch'),
 ('CEMADEN','Pacífico equatorial','Chance de evento histórico (RONI ≥ 2,5 °C)','60','%','2026-11-12','OND e NDJ','previsao','cemaden',20,'CPC/NOAA'),
 ('ONS','Subsistema Sudeste/Centro-Oeste','ENA','148','% MLT','2026-11','Mensal','observado','ons',4,''),
 ('ONS','Subsistema Sul','ENA','316','% MLT','2026-11','Mensal','observado','ons',4,''),
 ('ONS','Subsistema Sudeste/Centro-Oeste','Energia armazenada','60','%','2026-12-08','Diário','observado','ons',5,''),
 ('ONS','Subsistema Sul','Energia armazenada','85','%','2026-12-08','Diário','observado','ons',5,''),
 ('ONS','Subsistema Nordeste','Energia armazenada','59','%','2026-12-08','Diário','observado','ons',5,''),
 ('ONS','Subsistema Norte','Energia armazenada','48','%','2026-12-08','Diário','observado','ons',5,''),
 ('ONS','Bacia do Paranapanema','ENA','235','% MLT','2026-12-08','Dezembro parcial','observado','ons',9,''),
 ('ONS','Bacia do Paraná','ENA','158','% MLT','2026-12-08','Dezembro parcial','observado','ons',9,''),
 ('ONS','Bacia do Grande','ENA','145','% MLT','2026-12-08','Dezembro parcial','observado','ons',9,''),
 ('ONS','Bacia do Paranaíba','ENA','81','% MLT','2026-12-08','Dezembro parcial','observado','ons',9,''),
 ('ONS','Bacia do Paranapanema','Energia armazenada','81','%','2026-12-08','Diário','observado','ons',10,'68% em 2025; 64% em 2024'),
 ('ONS','UHE Jurumirim','Volume útil','80,8','%VU','2026-12-09','IPDO','observado','ons',8,'VU 3.220 hm³'),
 ('ONS','UHE Chavantes','Volume útil','79,2','%VU','2026-12-09','IPDO','observado','ons',8,'VU 3.059 hm³'),
 ('ONS','UHE Capivara','Volume útil','82,6','%VU','2026-12-09','IPDO','observado','ons',8,'VU 6.285 hm³'),
 ('ONS','UHE Mauá','Volume útil','93,3','%VU','2026-12-09','IPDO','observado','ons',8,'VU 667 hm³'),
 ('ONS','UHE Jurumirim','Volume útil — início da semana operativa','79,6','%VU','2026-12-05','Semanal','observado','ons',13,'Faixa normal (Res. ANA 132/2022)'),
 ('ONS','UHE Chavantes','Volume útil — início da semana operativa','79,1','%VU','2026-12-05','Semanal','observado','ons',13,'Faixa normal (Res. ANA 132/2022)'),
 ('ONS','UHE Capivara','Volume útil — início da semana operativa','81,9','%VU','2026-12-05','Semanal','observado','ons',13,'Faixa normal (Res. ANA 132/2022)'),
 ('ONS','UHE Jurumirim','Afluência','486','m³/s','2026-12-08','Diário','observado','ons',14,''),
 ('ONS','UHE Jurumirim','Defluência','333','m³/s','2026-12-08','Diário','observado','ons',14,''),
 ('ONS','UHE Chavantes','Afluência','571','m³/s','2026-12-08','Diário','observado','ons',15,''),
 ('ONS','UHE Chavantes','Defluência','881','m³/s','2026-12-08','Diário','observado','ons',15,''),
 ('ONS','UHE Capivara','Afluência','4.094','m³/s','2026-12-08','Diário','observado','ons',16,''),
 ('ONS','UHE Capivara','Defluência','3.929','m³/s','2026-12-08','Diário','observado','ons',16,''),
 ('ONS','UHE Jurumirim','Defluência média — premissa da simulação','405','m³/s','2026-12-09','09–31/12','simulacao','ons',18,''),
 ('ONS','UHE Chavantes','Defluência média — premissa da simulação','715','m³/s','2026-12-09','09–31/12','simulacao','ons',18,''),
 ('ONS','UHE Mauá','Defluência média — premissa da simulação','490','m³/s','2026-12-09','09–31/12','simulacao','ons',18,''),
 ('ONS','UHE Capivara','Defluência média — premissa da simulação','3.070','m³/s','2026-12-09','09–31/12','simulacao','ons',18,''),
 ('ONS','UHE Jurumirim','Defluência mínima','147','m³/s','—','Permanente','restricao','ons',18,'FSAR-H 405; 90 m³/s pela FSAR-H 11142 até 30/09/2027'),
 ('ONS','UHE Chavantes','Defluência mínima','85','m³/s','—','Permanente','restricao','ons',18,'FSAR-H 241'),
 ('ONS','UHE Capivara','Defluência mínima','276','m³/s','—','Permanente','restricao','ons',18,'FSAR-H 253'),
 ('ONS','UHE Mauá','Defluência mínima','78,8','m³/s','—','Permanente','restricao','ons',18,'FSAR-H 400; vazão remanescente de 18,8 m³/s (FSAR-H 401)'),
 ('ONS','UHE Jurumirim','Volume útil simulado','82,5','%VU','2026-12-31','Simulação 09–31/12','simulacao','ons',19,'Leitura aproximada do gráfico'),
 ('ONS','UHE Chavantes','Volume útil simulado','73,6','%VU','2026-12-31','Simulação 09–31/12','simulacao','ons',19,'Leitura aproximada do gráfico'),
 ('ONS','UHE Capivara','Volume útil simulado','80,8','%VU','2026-12-31','Simulação 09–31/12','simulacao','ons',19,'Leitura aproximada do gráfico'),
 ('ONS','UHE Mauá','Volume útil simulado','97','%VU','2026-12-31','Simulação 09–31/12','simulacao','ons',19,'Leitura aproximada do gráfico'),
 ('ONS','UHE Jurumirim','Volume de espera a partir de 26/12','85','%VU','2026-12-26','Simulação','restricao','ons',19,'Leitura aproximada do gráfico'),
 ('ONS','UHE Chavantes','Volume de espera a partir de 26/12','75','%VU','2026-12-26','Simulação','restricao','ons',19,'Leitura aproximada do gráfico'),
 ('ONS','UHE Capivara','Volume de espera a partir de 26/12','83,4','%VU','2026-12-26','Simulação','restricao','ons',19,'Leitura aproximada do gráfico'),
]

# (título, cabeçalho, função(lk) -> linhas, nota)
ANNEX = [
 ('Armazenamento nos reservatórios de regularização', ['Reservatório','05/12 (semana operativa)','09/12 (IPDO)','31/12 (simulado)','Volume de espera em 26/12','Fonte'],
  lambda lk: [['Jurumirim','79,6%','<strong>80,8%</strong>','≈ 82,5%','≈ 85%',lk('ons',8)+' · '+lk('ons',19)],
              ['Chavantes','79,1%','<strong>79,2%</strong>','≈ 73,6%','≈ 75%',lk('ons',8)+' · '+lk('ons',19)],
              ['Capivara','81,9%','<strong>82,6%</strong>','≈ 80,8%','≈ 83,4%',lk('ons',8)+' · '+lk('ons',19)],
              ['Mauá','—','<strong>93,3%</strong>','≈ 97%','—',lk('ons',8)+' · '+lk('ons',19)]],
  'Valores simulados e de volume de espera lidos do gráfico (leitura aproximada). Simulação SMAP/ONS com chuva do ECMWF.'),
 ('Vazões em 08/12/2026 e premissas da simulação', ['Usina','Afluência','Defluência','Defluência média simulada (09–31/12)','Fonte'],
  lambda lk: [['Jurumirim','486 m³/s','333 m³/s','405 m³/s',lk('ons',14)],['Chavantes','571 m³/s','881 m³/s','715 m³/s',lk('ons',15)],['Capivara','4.094 m³/s','3.929 m³/s','3.070 m³/s',lk('ons',16)],['Mauá','—','—','490 m³/s',lk('ons',18)]], ''),
 ('Energia natural afluente e armazenada', ['Indicador','Valor','Referência','Fonte'],
  lambda lk: [['ENA Paranapanema','<strong>235% MLT</strong>','Dezembro até 08/12',lk('ons',9)],['Energia armazenada na bacia','<strong>81%</strong>','08/12 (2025: 68%; 2024: 64%)',lk('ons',10)],['Energia armazenada SE/CO','60%','08/12',lk('ons',5)],['ENA Sudeste','148% MLT','Novembro',lk('ons',4)]], ''),
 ('Índices chuva–vazão (TSI) — novembro de 2026', ['Sub-bacia','TSI-3','Classe TSI-3','TSI-6','Classe TSI-6','Fonte'],
  lambda lk: [['Rosana','<strong>2,49</strong>','Excesso excepcional','1,85','Excesso extremo',lk('cemaden',9)+' · '+lk('cemaden',10)],['Capivara','<strong>2,55</strong>','Excesso excepcional','1,92','Excesso extremo',lk('cemaden',9)+' · '+lk('cemaden',10)],['Jurumirim','<strong>2,37</strong>','Excesso excepcional','1,35','Excesso severo',lk('cemaden',9)+' · '+lk('cemaden',10)]], 'Novembro fechado. Fonte dos dados: precipitação MERGE/CHIRPS e vazão ONS/ANA, 1981–2026.'),
 ('Chuva e clima', ['Indicador','Valor','Natureza','Fonte'],
  lambda lk: [['Anomalia de chuva set / out / nov','≈ +112 / +110 / +63 mm','Observado (MERGE)',lk('inpe',5)],['Parcial de dezembro (até 10/12)','Anomalia positiva na maior parte da bacia','Observado',lk('inpe',4)],['Precipitação 01–09/12 · ano hidrológico','91,8 mm · 472,3 mm','Observado (CEMADEN)',lk('cemaden',4)],['GEFS 14 dias (10/12)','≈ 158 mm (clim. ≈ 105 mm)','Previsão',lk('cemaden',15)],['Chuva 11/12 (MONAN)','Núcleos > 45 mm/24 h no baixo curso','Previsão',lk('inpe',8)],['BAM semanas 1 a 4','+ / − leve / misto / −','Previsão',lk('inpe',9)],['Niño 3.4','+2,4 °C (nov.); pico ≈ +3,7 °C em jan/27','Índice / previsão',lk('inpe',12)+' · '+lk('inpe',13)]], 'Valores com ≈ foram lidos de gráficos ou mapas.'),
]


def CATALOG(n_fig, n_cross, n_ind):
    return ('INPE/INMET, CEMADEN e ONS: energia armazenada na bacia em 81%, ENA em 235% da MLT, TSI-3 em excesso excepcional (2,37 a 2,55), '
            f'≈ 158 mm previstos em 14 dias e volume de espera mais baixo no fim de dezembro. {n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')
