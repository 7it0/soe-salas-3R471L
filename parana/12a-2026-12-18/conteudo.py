"""Conteúdo editorial da 12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico da Região Hidrográfica do Paraná (18/12/2026, 10h).
Reunião anterior: parana/11a-2026-11-26/ (padrão antigo, NT final 2.0 com PDF; sem deliberações formais registradas; sem simulação do ONS).
Layout e regras em build.py (padrão build.py + conteudo.py). Páginas = páginas físicas dos PDFs, contadas desde 1.
Versão 0.1 com INMET/INPE, CEMADEN e ONS; 0.2 com notas "Como ler"; 1.0 final com PDF."""

DATE_ISO = '2026-12-18'
DATE_LONG = '18 de dezembro de 2026'
H1 = '12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico da Região Hidrográfica do Paraná'
LEAD = 'Nota Técnica — Região Hidrográfica do Paraná'
PAGE_TITLE = 'Paraná · 12ª Sala de Acompanhamento · Nota Técnica'
META_DESC = '12ª Reunião em 2026 da Sala de Acompanhamento do Sistema Hídrico da Região Hidrográfica do Paraná, 18/12/2026: Nota Técnica web com as apresentações das instituições.'
PDFNAME = 'NT_Parana_12a_18-12-2026_FINAL.pdf'
YOUTUBE = '<a href="https://www.youtube.com/@anagovbr" target="_blank" rel="noopener">canal da ANA no YouTube</a>'

SOURCES = {
 'inmet': ('INMET/INPE', 'REUNIAO_ANA_Parana_18122026.pptx 1.pdf'),
 'cemaden': ('CEMADEN', 'Apres. CEMADEN Paraná-1812226 1.pdf'),
 'ons': ('ONS', 'Apresentação ONS_Bacia do rio Paraná-20261218 1.pdf'),
}
NOT_HOSTED = {}
INI = {'inmet': 'I', 'inpe': 'I', 'cemaden': 'C', 'ons': 'O', 'sgb': 'S', 'ana': 'A'}
NAVL = {'inmet': 'INMET/INPE', 'inpe': 'INPE', 'cemaden': 'CEMADEN', 'ons': 'ONS', 'sgb': 'SGB', 'ana': 'ANA'}
PENDING = 'Reunião encerrada. Segundo a supervisão, não houve falas que modificassem o conteúdo apresentado nem deliberações formais. As observações da reunião sobre a clareza das legendas foram incorporadas como notas "Como ler" junto às figuras. Apresentações recebidas: INMET/INPE, CEMADEN e ONS.'

SECTIONS = [
 ('inmet', 'INMET/INPE — chuva observada, previsão de curto prazo e prognóstico JFM/2027', [
  'A primavera foi chuvosa na RH Paraná. O trimestre de setembro a novembro acumulou 534,7 mm, com anomalia de +200,3 mm; setembro (+70,5 mm), outubro (+89,5 mm) e novembro (+40,3 mm) ficaram todos acima da média, com os maiores excessos no centro-sul da região [I, p. 3]. Em dezembro, até 17/12, o acumulado médio chega a 174,7 mm, com anomalia de +75,0 mm. O excesso se concentra no oeste e no sudoeste (Mato Grosso do Sul e oeste do Paraná), enquanto o nordeste da região, nas cabeceiras do Paranaíba e do Grande, mostra áreas com desvio negativo [I, p. 4].',
  'Na série mensal MERGE da bacia, outubro teve o maior excedente desde outubro de 2025 (≈ +125 mm) e novembro ficou em ≈ +61 mm (leitura aproximada do gráfico) [I, p. 5]. Esses valores diferem das anomalias indicadas nos mapas da lâmina 3 (+89,5 e +40,3 mm); o recorte ou a base de cálculo pode não ser o mesmo, o que fica registrado nos Cruzamentos.',
  'O BAM indica chuva espalhada e moderada para 17 e 18/12 e um núcleo mais intenso no sudoeste da região e no litoral de São Paulo e do Rio de Janeiro em 19/12 [I, p. 8]. A previsão subsazonal (referência 16/12) mostra anomalia negativa em quase toda a bacia na semana de 16 a 22/12; na semana de 23 a 29/12, o sinal positivo fica no sul e o negativo no nordeste (Paranaíba e Grande); na de 30/12 a 05/01, anomalia positiva em toda a bacia; e na de 06 a 12/01, positiva no sul e negativa no norte [I, p. 9].',
  'Para JFM/2027, o multimodelo CPTEC/INMET/FUNCEME favorece chuva acima da normal no sul da RH e no leste de Minas Gerais, com igual probabilidade no centro; a temperatura deve ficar acima da média em toda a bacia [I, p. 12]. A previsão mensal do INPE indica anomalia negativa no centro da bacia (oeste de São Paulo e norte do Paraná) em janeiro, sinal negativo mais restrito em fevereiro e anomalias positivas em março e abril (leitura aproximada) [I, p. 13].'],
  [(3,'Precipitação e anomalia — setembro a novembro de 2026','Primavera acima da média: +200,3 mm no trimestre, com maior excesso no centro-sul.'),
   (4,'Precipitação e anomalia parcial de dezembro — até 17/12/2026','174,7 mm e +75,0 mm; excesso no oeste e sudoeste, desvios negativos no nordeste da RH.'),
   (5,'Anomalia mensal de chuva na bacia do Paraná — out/2025 a nov/2026','Outubro ≈ +125 mm e novembro ≈ +61 mm (leitura aproximada).'),
   (8,'Previsão diária BAM — 17 a 19/12','Núcleo mais intenso no sudoeste e no litoral do Sudeste no terceiro dia.'),
   (9,'Previsão subsazonal BAM — quatro semanas (16/12 a 12/01)','Semana 1 seca; sinal positivo na semana 3 em toda a bacia. Como ler: anomalia semanal prevista em milímetros; azul indica chuva acima da média da semana e amarelo/laranja abaixo. Previsões além de duas semanas indicam tendência, não volume.'),
   (12,'Previsão por conjunto para JFM/2027 — chuva e temperatura','Acima da normal no sul da RH; temperatura acima da média. Como ler: cada ponto mostra a categoria mais provável para o trimestre (abaixo, perto ou acima da normal, os três "tercis" da série histórica) e a probabilidade dessa categoria. Azul indica chuva acima da normal, vermelho/amarelo abaixo; branco significa igual probabilidade (sem sinal). Em temperatura, "2m" é a temperatura do ar a 2 metros do solo, e as cores se invertem: vermelho indica acima da normal.'),
   (13,'Previsão mensal de anomalia de chuva — janeiro a abril de 2027','Janeiro com déficit no centro da bacia; março e abril positivos. Como ler: anomalia em milímetros em relação à média do mês; azul indica mais chuva que a média e laranja/vermelho menos. Não é probabilidade, e cada mês tem sua própria média.')]),
 ('cemaden', 'CEMADEN — chuva, índice de seca, previsões de chuva e de vazão', [
  'Na bacia do rio Paraná, choveu 173,3 mm de 01 a 17/12, praticamente a climatologia do mês inteiro (174,6 mm). Desde 01/10, o acumulado é de 560,2 mm, para climatologia de 431,8 mm de outubro a dezembro completos; o CEMADEN indica 134% da MLT [C, p. 4]. A razão entre os dois valores da própria lâmina é de 130%, e o percentual não é reproduzível com os números mostrados (ver Cruzamentos). Nos mapas de 30 dias (17/11 a 17/12) e do ano hidrológico, a anomalia é positiva em quase toda a bacia, com núcleos de déficit no alto Paranaíba e no leste de Minas Gerais [C, pp. 2–3].',
  'O índice bivariado chuva–vazão voltou a ser apresentado, com dezembro parcial. Na cabeceira, o sinal piorou no Paranaíba: Itumbiara passou de 0,10 (normal) em novembro para −1,32 (seca hidrológica severa), Emborcação de 0,04 para −1,19 (moderada) e Nova Ponte de 0,82 (excesso moderado) para −0,55 (seca fraca). No Grande, Furnas (0,50) e Marimbondo (0,66) seguem em condição normal [C, p. 5]. No Paranapanema, o excesso se intensificou: Rosana 2,17 e Capivara 2,25 (excesso excepcional) e Jurumirim 1,81 (extremo). No Iguaçu, Salto Caxias 1,62 (extremo), Salto Santiago 1,54 e Segredo 1,51 (severo) [C, p. 6]. No médio e baixo Paraná (TSI-12), Porto Primavera (−0,31) e Itaipu (0,38) estão em condição normal, e a vazão natural de Itaipu em dezembro está em 184% da MLT [C, p. 7].',
  'O GEFS da rodada de 18/12, 00 UTC, prevê para a primeira semana anomalia negativa no norte da RH e positiva no sul; o padrão se repete na segunda semana (26/12 a 01/01) [C, pp. 10–11]. Em 14 dias, a média do conjunto chega a 80 mm na bacia do Paraná (climatologia ≈ 107 mm), 42 mm no Paranaíba (≈ 120 mm), 100 mm no Grande (≈ 137 mm), 100 mm no Tietê (≈ 122 mm), 120 mm no Paranapanema (≈ 108 mm), 95 mm em Itaipu (≈ 90 mm) e 149 mm no Iguaçu (≈ 102 mm) [C, pp. 12–15]. Para a 3ª e a 4ª semanas, o CFS indica anomalia negativa no Brasil central em 02–07/01 e o ECMWF sinal positivo no sul do Brasil em 04–11/01 [C, p. 16].',
  'O MHD com ECMWF-S2S (15/12/2026 a 14/01/2027) prevê para Furnas e Marimbondo pequena elevação das medianas até ≈ 20/12, seguida de recessão, com medianas abaixo da média climatológica em janeiro (leitura aproximada) [C, p. 17]. O GloFAS (rodada de 16/12) projeta recessão no Iguaçu e no Paranapanema até o fim de dezembro, ainda acima da média climatológica: cota em Porto Capanema de ≈ 460 para ≈ 290 cm (média ≈ 250–270 cm) e vazão em Capivara/Jataizinho de ≈ 2.000 para ≈ 900 m³/s (média ≈ 450–550 m³/s) [C, p. 18].',
  'O El Niño está em +2,5 °C (NOAA, 17/12) [C, p. 19]. O CPC estima em 1 em 4 a chance de evento histórico em NDJ, com faixa de 90% entre ≈ 2,0 e 2,7 °C [C, p. 21]. Os multimodelos C3S, NMME e OMM favorecem chuva acima da normal no sul do Brasil em JFM [C, p. 22]. O GloFAS sazonal indica, para dezembro, vazões muito abaixo da média no alto Paranaíba, médias no Grande e no Tietê e acima da média no Paranapanema e no Iguaçu; em janeiro e fevereiro predomina a categoria média, com incerteza maior [C, p. 23].'],
  [(2,'Precipitação acumulada e anomalia — 17/11 a 17/12/2026','Anomalia positiva na maior parte da bacia; déficit no alto Paranaíba.'),
   (3,'Precipitação acumulada e anomalia — ano hidrológico (01/10 a 17/12)','Excesso generalizado no centro-sul.'),
   (4,'Precipitação mensal na bacia do Paraná desde dez/2024','173,3 mm em 01–17/12; 560,2 mm desde 01/10; indicado como 134% da MLT.'),
   (5,'TSI-6 — cabeceira do Paraná (dezembro parcial)','Itumbiara em seca severa (−1,32); Emborcação moderada; Nova Ponte fraca. Como ler: o TSI combina chuva e vazão dos últimos 6 meses (TSI-6) ou 12 meses (TSI-12). Valores negativos (vermelho) indicam seca e positivos (azul) excesso; quanto mais longe de zero, mais intenso. O valor à direita de cada gráfico é o de dezembro parcial; o de novembro aparece no rodapé.'),
   (6,'TSI-6 — Paranapanema e Iguaçu (dezembro parcial)','Excesso excepcional em Rosana e Capivara.'),
   (7,'TSI-12 — médio e baixo Paraná e vazão natural de Itaipu','Condição normal; Itaipu em 184% da MLT em dezembro.'),
   (8,'Monitoramento hidrológico — vazões mensais de 2025 e 2026','Furnas, Porto Primavera e Capivara acima da MLT em dezembro.'),
   (10,'GEFS — 1ª semana (18 a 25/12)','Anomalia negativa no norte da RH; positiva no sul.'),
   (11,'GEFS — 2ª semana (26/12 a 01/01)','Padrão norte seco e sul úmido mantido.'),
   (12,'GEFS 14 dias — Paranaíba e Grande','42 mm e 100 mm, abaixo da climatologia.'),
   (13,'GEFS 14 dias — Tietê e Paranapanema','100 mm e 120 mm; Paranapanema acima da climatologia.'),
   (14,'GEFS 14 dias — Itaipu e Iguaçu','95 mm e 149 mm, acima da climatologia.'),
   (15,'GEFS 14 dias — bacia do Paraná','80 mm, contra ≈ 107 mm da climatologia (leitura aproximada).'),
   (16,'Tendência para a 3ª e a 4ª semanas — CFS e ECMWF','CFS seco no Brasil central; ECMWF úmido no sul. Como ler: os dois modelos usam escalas de cor e janelas diferentes; marrom/laranja indica chuva abaixo da média e verde acima. Compare a tendência, não os valores.'),
   (17,'MHD — vazão natural em Furnas e Marimbondo (15/12 a 14/01)','Recessão após ≈ 20/12; medianas abaixo da média em janeiro.'),
   (18,'GloFAS subsazonal — Iguaçu e Paranapanema','Recessão até o fim de dezembro, acima da média climatológica.'),
   (22,'Previsão sazonal multimodelo de chuva — JFM 2027','Sinal úmido no sul do Brasil.'),
   (23,'GloFAS sazonal — dezembro a fevereiro','Dezembro muito abaixo no alto Paranaíba e acima no Paranapanema e no Iguaçu. Como ler: cada cor é a categoria de vazão em percentis (vermelho muito abaixo, amarelo abaixo, cinza na média, azul acima); tons mais claros indicam maior incerteza da previsão.')]),
 ('ons', 'ONS — afluências, armazenamento, operação e pass-through em Três Irmãos', [
  'No SIN, a energia armazenada em 16/12 era de 61% no Sudeste/Centro-Oeste, 86% no Sul, 59% no Nordeste e 44% no Norte [O, p. 5]. A ENA de novembro ficou em 148% da MLT no Sudeste e 316% no Sul [O, p. 4]. Nas bacias do Sudeste/Centro-Oeste, a ENA de dezembro (até 16/12) está em 292% da MLT no Paranapanema, 271% no Tietê, 184% no Paraná, 146% no Grande e 79% no Paranaíba [O, p. 8]. Na calha principal do Paraná e no Grande, a ENA diária está acima do 3º quartil histórico; no Paranaíba, oscila perto da mediana (leitura aproximada) [O, p. 9].',
  'No Grande, todos os reservatórios ganharam volume desde a 11ª reunião. Em 16/12: Furnas 83%, Mascarenhas de Moraes 82%, Marimbondo 77% e Água Vermelha 62% do volume útil [O, p. 11]. Água Vermelha teve a maior recuperação (de 37% para 62%), com afluência de 4.048 m³/s e defluência de 1.607 m³/s [O, p. 16]. Marimbondo opera com defluência de 3.280 m³/s, acima da afluência de 2.470 m³/s [O, p. 15]. Pelos painéis, o volume útil de Marimbondo (77%) e de Mascarenhas de Moraes (82%) está acima do volume de espera indicado (73% e 80%), e Furnas (83%) está próxima do seu (85%) [O, pp. 13–15]. Pela Resolução ANA nº 193/2024, Furnas (72,1%) e Mascarenhas de Moraes (80,5%) estavam na faixa de operação normal no início de dezembro [O, p. 12].',
  'No Paranaíba, a recuperação é menor: Emborcação 56%, Itumbiara 66%, Nova Ponte 49% e São Simão 56% em 16/12 [O, p. 18]. No painel de operação, Nova Ponte aparece com 50% [O, p. 20]. Pela Resolução ANA nº 194/2024, Emborcação (54,1%) e Itumbiara (64,1%) estavam na faixa normal no início de dezembro [O, p. 19]. Emborcação tem afluência de 335 m³/s e defluência de 139 m³/s [O, p. 21]; São Simão, 1.830 e 1.437 m³/s [O, p. 23].',
  'No Tietê, Barra Bonita está em 87%, Promissão em 94% e Três Irmãos em 89% do volume útil [O, p. 25], bem acima dos níveis mínimos de navegação (47,8% e 28,7% do VU em Barra Bonita e Promissão) [O, pp. 26–27]. Ilha Solteira está em 83%, com afluência de 5.616 m³/s [O, p. 29]. Desde 15/12, o ONS realiza a operação de pass-through em Três Irmãos: aumento controlado de defluências para deslocar plantas aquáticas para jusante de Jupiá, aproveitando armazenamentos elevados e a menor demanda de fim de ano, com duração estimada de 10 a 20 dias. O vertimento pode exigir a paralisação total da geração em Jupiá [O, p. 38]. A defluência de Três Irmãos subiu para 2.680 m³/s [O, p. 28].',
  'Em 16/12, Jupiá defluía 10.212 m³/s e Porto Primavera 10.640 m³/s, bem acima das mínimas vigentes de 3.300 m³/s (FSARH 5777-2024, permanente) e 3.900 m³/s (FSARH 11423-2026, válida até 28/10/2027) [O, p. 31]. Os cenários de vazão natural indicam recessão a partir do fim de dezembro em Furnas, Água Vermelha, Emborcação e São Simão, com medianas abaixo da MLT de janeiro nos quatro aproveitamentos (leitura aproximada) [O, p. 33].'],
  [(4,'Evolução das afluências (ENA) nos subsistemas do SIN — dez/2025 a nov/2026','Sudeste em 148% e Sul em 316% da MLT em novembro.'),
   (5,'Evolução dos armazenamentos nos subsistemas do SIN — até 16/12/2026','Sudeste/Centro-Oeste em 61%; Norte em 44%.'),
   (8,'ENA das bacias do subsistema Sudeste/Centro-Oeste — até 16/12/2026','Paranapanema 292% e Tietê 271%; Paranaíba 79% da MLT.'),
   (9,'ENA diária no Grande, no Paranaíba e na calha do Paraná','Grande e calha do Paraná acima do 3º quartil.'),
   (11,'Armazenamento dos reservatórios do Grande — até 16/12/2026','Furnas 83%, Mascarenhas 82%, Marimbondo 77%, Água Vermelha 62%.'),
   (12,'Resolução ANA nº 193/2024 — faixas de operação de Furnas e Mascarenhas de Moraes','Faixa normal no início de dezembro.'),
   (13,'Operação da UHE Furnas','83% do VU, perto do volume de espera de 85%. Como ler: linha preta é o volume útil (eixo da direita, %), azul a afluência e vermelho a defluência (eixo da esquerda, m³/s); a linha cinza tracejada é o volume de espera, o limite reservado para amortecer cheias. Os números à direita são os valores do último dia.'),
   (15,'Operação da UHE Marimbondo','77% do VU, acima do volume de espera de 73%; defluência 3.280 m³/s.'),
   (16,'Operação da UHE Água Vermelha','De 37% para 62% do VU; afluência de 4.048 m³/s.'),
   (18,'Armazenamento dos reservatórios do Paranaíba — até 16/12/2026','Emborcação 56%, Itumbiara 66%, Nova Ponte 49%, São Simão 56%.'),
   (19,'Resolução ANA nº 194/2024 — faixas de operação de Emborcação e Itumbiara','Faixa normal no início de dezembro.'),
   (21,'Operação da UHE Emborcação','Afluência 335 m³/s; defluência 139 m³/s.'),
   (23,'Operação da UHE São Simão','56% do VU; afluência 1.830 m³/s.'),
   (25,'Armazenamento dos reservatórios do Tietê — até 16/12/2026','Barra Bonita 87%, Promissão 94%, Três Irmãos 89%.'),
   (27,'Operação da UHE Promissão','94% do VU; defluência 3.032 m³/s.'),
   (28,'Operação da UHE Três Irmãos','Defluência sobe para 2.680 m³/s no pass-through.'),
   (29,'Operação da UHE Ilha Solteira','83% do VU; afluência 5.616 m³/s.'),
   (31,'Defluências de Jupiá e Porto Primavera — até 16/12/2026','10.212 e 10.640 m³/s, acima das mínimas de 3.300 e 3.900 m³/s.'),
   (33,'Cenários de vazão natural — Furnas, Água Vermelha, Emborcação e São Simão','Recessão no fim de dezembro; medianas abaixo da MLT de janeiro.'),
   (36,'Pass-through em Três Irmãos — região de acúmulo de plantas aquáticas','Trecho entre Três Irmãos e Jupiá.'),
   (38,'Pass-through em Três Irmãos — impacto e condições da operação','Início em 15/12; duração estimada de 10 a 20 dias.')]),
]

EXEC_TITLE = 'Chuva de dezembro recompõe o Grande — Água Vermelha sobe de 37% para 62% — enquanto o Paranaíba volta a mostrar sinal de seca nas cabeceiras'
EXEC_PARAS = [
 'Dezembro manteve a sequência de meses chuvosos na RH Paraná. Até 17/12 choveu 173,3 mm na bacia, praticamente a climatologia do mês inteiro (174,6 mm) [C, p. 4], e o INPE indica anomalia de +75,0 mm no parcial [I, p. 4]. A resposta mais forte está no Grande e na calha do Paraná: a ENA do Grande subiu para 146% da MLT, e Água Vermelha, ponto de atenção da 11ª reunião, passou de 37% para 62% do volume útil [O, pp. 8, 11]. Jupiá e Porto Primavera defluem mais de 10.000 m³/s [O, p. 31].',
 'O contraste agora é o Paranaíba. A ENA caiu de 100% para 79% da MLT [O, p. 8], o índice chuva–vazão de Itumbiara passou de normal para seca hidrológica severa (−1,32) no parcial de dezembro [C, p. 5], e o GEFS prevê 42 mm em 14 dias, contra ≈ 120 mm da climatologia [C, p. 12]. Os reservatórios do Paranaíba subiram pouco (Emborcação 56%, Itumbiara 66%) e seguem na faixa normal da Resolução ANA nº 194/2024 [O, pp. 18–19].',
 'No Grande e no Tietê, a atenção passa a ser o controle de cheias. Pelos painéis do ONS, Marimbondo (77%) e Mascarenhas de Moraes (82%) estão acima do volume de espera indicado, Furnas (83%) está a 2 p.p. do seu, e Promissão chegou a 94% [O, pp. 13–15, 27]. O ONS iniciou em 15/12 a operação de pass-through em Três Irmãos para deslocar plantas aquáticas, com duração estimada de 10 a 20 dias e possível paralisação da geração em Jupiá [O, p. 38].',
 'As previsões indicam norte seco e sul úmido nas próximas duas semanas: Paranapanema (120 mm) e Iguaçu (149 mm) acima da climatologia, Grande e Tietê (100 mm) abaixo [C, pp. 12–14]. Os cenários do ONS e o MHD apontam recessão das vazões no fim de dezembro, com medianas abaixo da média de janeiro [O, p. 33; C, p. 17]. Para a semana de 30/12 a 05/01, o BAM indica chuva acima da média em toda a bacia, enquanto o CFS mantém sinal seco no Brasil central [I, p. 9; C, p. 16].']
METRICS = [
 ('Água Vermelha · volume útil', '62%', 'ONS · 16/12 · era 37% em 24/11'),
 ('Chuva 01–17/12 · bacia do Paraná', '173,3 mm', 'CEMADEN · climatologia de dezembro 174,6 mm'),
 ('ENA dezembro · Paranaíba / Grande', '79% / 146% MLT', 'ONS · até 16/12'),
 ('TSI-6 · Itumbiara', '−1,32', 'CEMADEN · dez. parcial · seca severa (nov.: 0,10)'),
]

COMP_TITLE = 'Comparação com a 11ª reunião (26/11/2026) — previsto × observado'
COMP_HEAD = ['Indicador', '11ª · 26/11', '12ª · 18/12', 'Leitura']
PREV = [
 ('GEFS 14 dias (26/11–10/12) · Grande', '197 mm previstos, o maior entre os recortes (rodada 26/11) [11ª, C, p. 8]', 'ons', 11, 'Água Vermelha de 37% para 62% e Marimbondo de 59% para 77% do VU; ENA do Grande em 146% MLT em dezembro', 'Previsão confirmada na resposta hidrológica; sem acumulado observado por sub-bacia para a mesma janela'),
 ('GEFS 14 dias · Paranapanema', '125 mm, o menor entre os recortes [11ª, C, p. 9]', 'cemaden', 6, 'TSI-6 de Rosana e Capivara em excesso excepcional (2,17 e 2,25); ENA 292% MLT', 'Excesso persistiu mesmo com a menor previsão'),
 ('BAM · anomalia semanal (25/11–22/12)', 'Positiva em grande parte da RH em 25/11–01/12; sinal retraído para o sudoeste em 02–08/12 [11ª, I, p. 9]', 'inmet', 4, 'Dezembro até 17/12 com +75,0 mm; maior excesso no oeste e sudoeste', 'Convergente com o padrão previsto'),
 ('MHD · Furnas / Marimbondo (23/11–23/12)', 'Elevação das vazões naturais no início do horizonte [11ª, C, p. 12]', 'ons', 13, 'Afluência a Furnas chegou a ≈ 1.900 m³/s em dezembro (leitura aproximada); VU de 70% para 83%', 'Elevação confirmada'),
 ('Chuva na RH · mês corrente / desde 01/10', '112% (nov. parcial) / 140% da referência [11ª, C, p. 4]', 'cemaden', 4, '173,3 mm em 01–17/12 (99% da climatologia do mês inteiro) / 134% da MLT', 'Percentual desde outubro não reproduzível; ver Cruzamentos'),
 ('ENA · Paranapanema', '335% MLT (até 24/11) [11ª, O, p. 8]', 'ons', 8, '292% (dez. até 16/12)', 'Ainda muito acima da média'),
 ('ENA · Tietê', '220% MLT (até 24/11) [11ª, O, p. 8]', 'ons', 8, '271%', 'Alta'),
 ('ENA · Paraná', '186% MLT (até 24/11) [11ª, O, p. 8]', 'ons', 8, '184%', 'Estável'),
 ('ENA · Grande', '122% MLT (até 24/11) [11ª, O, p. 8]', 'ons', 8, '146%', 'Alta'),
 ('ENA · Paranaíba', '100% MLT (até 24/11) [11ª, O, p. 8]', 'ons', 8, '79%', 'Queda; único recorte abaixo da MLT'),
 ('Furnas · volume útil', '70% em 24/11 [11ª, O, p. 11]', 'ons', 11, '83% em 16/12', '+13 p.p.; perto do volume de espera (85%)'),
 ('Mascarenhas de Moraes · volume útil', '81% em 24/11 [11ª, O, p. 11]', 'ons', 11, '82%', 'Estável; acima do volume de espera (80%)'),
 ('Marimbondo · volume útil', '59% em 24/11 [11ª, O, p. 11]', 'ons', 11, '77%', '+18 p.p.; acima do volume de espera (73%)'),
 ('Água Vermelha · volume útil', '37% em 24/11 [11ª, O, p. 11]', 'ons', 11, '62%', '+25 p.p.; pergunta da 11ª respondida'),
 ('Emborcação / Itumbiara / Nova Ponte · volume útil', '53% / 62% / 46% em 24/11 [11ª, O, p. 18]', 'ons', 18, '56% / 66% / 49% (Nova Ponte 50% no painel individual)', 'Recuperação de 3 a 4 p.p.'),
 ('São Simão · volume útil', '41% (quadro) / 42% (lâmina individual) em 24/11 [11ª, O, pp. 18, 23]', 'ons', 23, '56% no quadro e no painel', '+15 p.p.; diferença da 11ª não se repete'),
 ('Barra Bonita / Promissão / Três Irmãos · volume útil', '82% / 73% / 77% em 24/11 [11ª, O, p. 25]', 'ons', 25, '87% / 94% / 89%', 'Alta forte em Promissão'),
 ('Defluência mínima · Jupiá / Porto Primavera', '3.300 / 3.900 m³/s [11ª, O, p. 30]', 'ons', 31, '3.300 / 3.900 m³/s; praticadas 10.212 / 10.640 m³/s', 'Mínimas mantidas; defluências ≈ 3 vezes acima'),
 ('Índice de seca chuva–vazão (TSI)', 'Não atualizado na apresentação de novembro', 'cemaden', 5, 'Atualizado (dez. parcial): Itumbiara −1,32 severa; Emborcação −1,19 moderada', 'Pendência da 11ª atendida; piora no Paranaíba'),
]
def COMP_ROWS(lk):
    return [[ind, prev, f'<strong>{cur}</strong> ' + lk(k, p), leit] for ind, prev, k, p, cur, leit in PREV if cur and k in SOURCES]
COMP_NOTE = '<p class="small">Valores da 11ª conforme a <a href="../11a-2026-11-26/index.html">NT de 26/11/2026</a> (NT final, padrão anterior; páginas citadas como lâminas daquela edição). Datas de referência distintas entre instituições foram preservadas; leituras de gráfico marcadas com ≈. As janelas de previsão da 11ª e os dados observados agora apresentados não coincidem exatamente.</p>'

CROSS_PARAS = [
 'Convergência no diagnóstico de dezembro chuvoso. O CEMADEN registra 173,3 mm até 17/12 e o INPE 174,7 mm no mesmo corte, com anomalia de +75,0 mm. O ONS mostra a resposta nas afluências: ENA acima da MLT em quatro dos cinco recortes, defluências acima de 10.000 m³/s em Jupiá e Porto Primavera e recuperação forte de Água Vermelha e Marimbondo.',
 'Atenção operacional no Paranaíba. Três fontes apontam na mesma direção: ENA de dezembro em 79% da MLT (ONS), Itumbiara em seca hidrológica severa e Emborcação em seca moderada no TSI parcial (CEMADEN) e o menor acumulado previsto da RH em 14 dias, 42 mm contra ≈ 120 mm da climatologia (GEFS). O GloFAS sazonal classifica dezembro como muito abaixo da média no alto Paranaíba. O estoque ainda está na faixa normal da Resolução ANA nº 194/2024.',
 'Atenção operacional no Grande e no Tietê, agora pelo lado das cheias. Os painéis do ONS mostram Marimbondo e Mascarenhas de Moraes acima do volume de espera indicado, Furnas a 2 p.p. dele e Promissão em 94%. Os cenários do ONS e o MHD do CEMADEN convergem para recessão das vazões a partir do fim de dezembro, mas o GEFS ainda prevê 100 mm em 14 dias no Grande e no Tietê, e o BAM indica semana úmida de 30/12 a 05/01.',
 'Ressalvas documentais: o percentual de 134% da MLT desde outubro não se reproduz com os números da própria lâmina do CEMADEN (560,2 ÷ 431,8 mm = 130%); as anomalias de outubro e novembro diferem entre os mapas e o gráfico de barras do INPE; Nova Ponte aparece com 49% e 50% em duas lâminas do ONS; e os rótulos dos dias da previsão diária do BAM não coincidem com as datas de validade. Os valores ficam preservados, com pedido de confirmação.']
CROSS = [
 ('Chuva de dezembro', 'CEMADEN: 173,3 mm em 01–17/12, climatologia de dezembro 174,6 mm [C, p. 4].', 'INMET/INPE: média de 174,7 mm e anomalia de +75,0 mm até 17/12 [I, p. 4].', 'Convergência', 'Mesmo acumulado nas duas fontes; dezembro já igualou a média do mês.'),
 ('Resposta no Grande', 'ONS: ENA do Grande em 146% da MLT; Água Vermelha de 37% para 62% e Marimbondo de 59% para 77% do VU [O, pp. 8, 11].', 'CEMADEN (11ª): GEFS previa 197 mm em 14 dias no Grande a partir de 26/11, o maior da RH [11ª, C, p. 8].', 'Convergência', 'Previsão da 11ª confirmada pela resposta hidrológica.'),
 ('Paranaíba', 'ONS: ENA de dezembro em 79% da MLT, único recorte abaixo da média [O, p. 8].', 'CEMADEN: Itumbiara −1,32 (seca severa), Emborcação −1,19 (moderada) no TSI-6 parcial; GEFS 42 mm em 14 dias contra ≈ 120 mm da climatologia [C, pp. 5, 12].', 'Atenção operacional', 'Piora rápida nas cabeceiras; estoques ainda na faixa normal da Res. ANA nº 194/2024 [O, p. 19].'),
 ('Volume de espera no Grande', 'ONS: Marimbondo 77% do VU com volume de espera de 73%; Mascarenhas de Moraes 82% com 80%; Furnas 83% com 85% [O, pp. 13–15].', 'ONS: Marimbondo deflui 3.280 m³/s contra afluência de 2.470 m³/s [O, p. 15].', 'Atenção operacional', 'Leitura dos rótulos dos painéis; confirmar com o ONS a interpretação e a estratégia de deplecionamento.'),
 ('Tietê e pass-through', 'ONS: Promissão 94% e Três Irmãos 89% do VU; defluência de Três Irmãos em 2.680 m³/s [O, pp. 25, 28].', 'ONS: pass-through iniciado em 15/12, 10 a 20 dias, com possível paralisação da geração em Jupiá [O, p. 38].', 'Complementar', 'Operação aproveita armazenamentos altos e explica as defluências elevadas a jusante.'),
 ('Paranapanema e Iguaçu', 'CEMADEN: TSI-6 em excesso excepcional em Rosana (2,17) e Capivara (2,25); GEFS 120 mm no Paranapanema e 149 mm no Iguaçu, acima da climatologia [C, pp. 6, 13–14].', 'ONS: ENA do Paranapanema em 292% da MLT [O, p. 8].', 'Convergência', 'Excesso persistente; GloFAS indica recessão até o fim de dezembro, ainda acima da média [C, p. 18].'),
 ('Recessão prevista no Grande e no Paranaíba', 'ONS: cenários de vazão natural com medianas abaixo da MLT de janeiro em Furnas, Água Vermelha, Emborcação e São Simão (leitura aproximada) [O, p. 33].', 'CEMADEN: MHD com recessão após ≈ 20/12 e medianas abaixo da média em janeiro em Furnas e Marimbondo (leitura aproximada) [C, p. 17].', 'Convergência', 'Dois modelos indicam fim do pulso de cheia no início de janeiro.'),
 ('Semana de 30/12 a 05/01', 'INMET/INPE: BAM com anomalia positiva em toda a bacia [I, p. 9].', 'CEMADEN: CFS com anomalia negativa no Brasil central em 02–07/01; ECMWF positivo no sul em 04–11/01 [C, p. 16].', 'Atenção operacional', 'Modelos divergem; janelas também diferem. Reavaliar na próxima reunião.'),
 ('Sazonal JFM', 'INMET/INPE: multimodelo acima da normal no sul da RH; mensal com déficit no centro da bacia em janeiro [I, pp. 12–13].', 'CEMADEN: C3S, NMME e OMM úmidos no sul do Brasil; GloFAS com categoria média em janeiro e fevereiro [C, pp. 22–23].', 'Convergência', 'Sinal úmido no sul; centro e norte da bacia mais incertos.'),
 ('Percentual de chuva desde outubro', 'CEMADEN: 560,2 mm desde 01/10 e climatologia out–dez de 431,8 mm; indicado como 134% da MLT [C, p. 4].', 'Cálculo desta NT, indicativo: 560,2 ÷ 431,8 = 130%; com a climatologia de dezembro rateada até 17/12, ≈ 159%.', 'Divergência documental', 'Percentual não reproduzível com os números da lâmina; confirmar a base com o CEMADEN.'),
 ('Anomalias de outubro e novembro', 'INMET/INPE: mapas com +89,5 mm (outubro) e +40,3 mm (novembro) [I, p. 3].', 'INMET/INPE: gráfico MERGE da bacia com ≈ +125 mm e ≈ +61 mm (leitura aproximada) [I, p. 5].', 'Divergência documental', 'Recortes ou bases diferentes; confirmar com o INPE.'),
 ('Nova Ponte — quadro × painel', 'ONS: 49% no quadro da bacia [O, p. 18].', 'ONS: 50% no painel de operação [O, p. 20].', 'Divergência documental', 'Diferença de 1 p.p., como a de São Simão na 11ª; provável arredondamento.'),
 ('Rótulos da previsão diária BAM', 'INMET/INPE: painéis rotulados sexta, sábado e domingo [I, p. 8].', 'INMET/INPE: validades de 00 UTC 17/12 a 00 UTC 20/12, ou seja, quinta a sábado [I, p. 8].', 'Divergência documental', 'Rótulos deslocados em um dia; confirmar.'),
 ('Rótulo do índice em Capivara', 'CEMADEN: eixo do gráfico de Capivara rotulado SPI-6 [C, p. 6].', 'CEMADEN: demais gráficos da lâmina rotulados TSI-6 [C, p. 6].', 'Divergência documental', 'Provável erro de rótulo; confirmar o índice.'),
 ('El Niño', 'CEMADEN: +2,5 °C (NOAA, 17/12); CPC com 1 em 4 de chance de evento histórico em NDJ [C, pp. 19, 21].', 'INMET/INPE: sinal úmido no sul da RH em JFM [I, p. 12].', 'Referência', 'Padrão compatível com El Niño forte: sul úmido.'),
]
FOLLOW = [
 ('ONS · Grande', 'Esclarecer a leitura do volume de espera em Marimbondo, Mascarenhas de Moraes e Furnas e a estratégia de defluência até o fim do período chuvoso.'),
 ('ONS · Tietê / Jupiá', 'Informar o andamento e o fim do pass-through em Três Irmãos e os efeitos sobre a geração de Jupiá e as defluências a jusante.'),
 ('ONS · Paranaíba', 'Acompanhar Emborcação e Itumbiara frente às faixas da Res. ANA nº 194/2024, dada a ENA de 79% da MLT e a previsão seca.'),
 ('CEMADEN', 'Confirmar a base do percentual de 134% da MLT desde outubro e o índice do gráfico de Capivara (SPI-6 ou TSI-6).'),
 ('CEMADEN · Paranaíba', 'Na próxima reunião, apresentar o TSI de dezembro consolidado de Itumbiara, Emborcação e Nova Ponte.'),
 ('INMET/INPE', 'Confirmar as anomalias de outubro e novembro (mapas × gráfico da bacia) e os rótulos dos dias da previsão diária.'),
 ('INMET/INPE · CEMADEN', 'Reavaliar o sinal da semana de 30/12 a 05/01, positivo no BAM e negativo no CFS.'),
]

_O = lambda loc, ind, v, u, d, per, t, p, obs='': ('ONS', loc, ind, v, u, d, per, t, 'ons', p, obs)
_C = lambda loc, ind, v, u, d, per, t, p, obs='': ('CEMADEN', loc, ind, v, u, d, per, t, 'cemaden', p, obs)
_I = lambda loc, ind, v, u, d, per, t, p, obs='': ('INMET/INPE', loc, ind, v, u, d, per, t, 'inmet', p, obs)
IND = [
 _I('RH Paraná','Precipitação acumulada','534,7','mm','2026-11-30','Set–Nov/2026','observado',3,'Média do mapa'),
 _I('RH Paraná','Anomalia de precipitação','200,3','mm','2026-11-30','Set–Nov/2026','observado',3,'Mapa; +70,5 set, +89,5 out, +40,3 nov'),
 _I('RH Paraná','Anomalia de precipitação — novembro','40,3','mm','2026-11-30','Novembro/2026','observado',3,'Mapa; gráfico da lâmina 5 indica ≈ +61 mm'),
 _I('RH Paraná','Precipitação acumulada — dezembro parcial','174,7','mm','2026-12-17','01–17/12','observado',4,'Média do mapa'),
 _I('RH Paraná','Anomalia de precipitação — dezembro parcial','75,0','mm','2026-12-17','01–17/12','observado',4,''),
 _I('Bacia do Paraná','Anomalia mensal de chuva (MERGE) — outubro','≈ 125','mm','2026-10','Outubro/2026','observado',5,'Leitura aproximada do gráfico'),
 _I('Bacia do Paraná','Anomalia mensal de chuva (MERGE) — novembro','≈ 61','mm','2026-11','Novembro/2026','observado',5,'Leitura aproximada do gráfico'),
 _I('Bacia do Paraná','Previsão subsazonal — semana 1','anomalia negativa','—','2026-12-16','16–22/12','previsao',9,'BAM/CPTEC'),
 _I('Bacia do Paraná','Previsão subsazonal — semana 3','anomalia positiva','—','2026-12-16','30/12–05/01','previsao',9,'BAM/CPTEC; diverge do CFS'),
 _I('Sul da RH Paraná','Prognóstico de chuva JFM/2027','acima da normal','—','2026-12','JFM/2027','previsao',12,'Multimodelo CPTEC/INMET/FUNCEME'),
 _C('Bacia do Paraná','Chuva acumulada','173,3','mm','2026-12-17','01–17/12','observado',4,'MERGE/INPE'),
 _C('Bacia do Paraná','Chuva acumulada','560,2','mm','2026-12-17','01/10–17/12','observado',4,'MERGE/INPE'),
 _C('Bacia do Paraná','Chuva em 17/12','4,4','mm','2026-12-17','Diário','observado',4,''),
 _C('Bacia do Paraná','Climatologia de chuva — dezembro','174,6','mm','2001-2024','Mensal','historico',4,''),
 _C('Bacia do Paraná','Climatologia de chuva — outubro a dezembro','431,8','mm','2001-2024','Out–Dez','historico',4,''),
 _C('Bacia do Paraná','Chuva relativa à MLT desde outubro','134','%','2026-12-17','01/10–17/12','observado',4,'Indicado na lâmina; 560,2/431,8 = 130%; confirmar base'),
 _C('UHE Itumbiara','TSI-6','-1,32','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',5,'Seca hidrológica severa; nov 0,10 (normal)'),
 _C('UHE Emborcação','TSI-6','-1,19','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',5,'Seca hidrológica moderada; nov 0,04 (normal)'),
 _C('UHE Nova Ponte','TSI-6','-0,55','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',5,'Seca hidrológica fraca; nov 0,82 (excesso moderado)'),
 _C('UHE Furnas','TSI-6','0,50','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',5,'Condição normal; nov 0,57'),
 _C('UHE Marimbondo','TSI-6','0,66','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',5,'Condição normal; nov 0,56'),
 _C('UHE Rosana','TSI-6','2,17','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',6,'Excesso excepcional; nov 1,85'),
 _C('UHE Capivara','TSI-6','2,25','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',6,'Excesso excepcional; nov 1,92; eixo rotulado SPI-6'),
 _C('UHE Jurumirim','TSI-6','1,81','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',6,'Excesso extremo; nov 1,35'),
 _C('UHE Salto Caxias','TSI-6','1,62','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',6,'Excesso extremo; nov 1,62'),
 _C('UHE Salto Santiago','TSI-6','1,54','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',6,'Excesso severo; nov 1,53'),
 _C('UHE Segredo','TSI-6','1,51','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',6,'Excesso severo; nov 1,59'),
 _C('UHE Porto Primavera','TSI-12','-0,31','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',7,'Condição normal; nov −0,66 (seca fraca)'),
 _C('UHE Itaipu','TSI-12','0,38','adimensional','2026-12','Dezembro/2026 parcial','indice_diagnostico',7,'Condição normal; nov −0,04'),
 _C('UHE Itaipu','Vazão natural relativa à MLT','184','%','2026-12','Dezembro/2026 parcial','observado',7,''),
 _C('Bacia do Paraná','GEFS — chuva prevista em 14 dias','80','mm','2026-12-18','18/12–01/01','previsao',15,'Média do conjunto; climatologia ≈ 107 mm (leitura aproximada)'),
 _C('Bacia do Paranaíba','GEFS — chuva prevista em 14 dias','42','mm','2026-12-18','18/12–01/01','previsao',12,'Climatologia ≈ 120 mm (leitura aproximada)'),
 _C('Bacia do Grande','GEFS — chuva prevista em 14 dias','100','mm','2026-12-18','18/12–01/01','previsao',12,'Climatologia ≈ 137 mm (leitura aproximada)'),
 _C('Bacia do Tietê','GEFS — chuva prevista em 14 dias','100','mm','2026-12-18','18/12–01/01','previsao',13,'Climatologia ≈ 122 mm (leitura aproximada)'),
 _C('Bacia do Paranapanema','GEFS — chuva prevista em 14 dias','120','mm','2026-12-18','18/12–01/01','previsao',13,'Climatologia ≈ 108 mm (leitura aproximada)'),
 _C('Bacia de Itaipu','GEFS — chuva prevista em 14 dias','95','mm','2026-12-18','18/12–01/01','previsao',14,'Climatologia ≈ 90 mm (leitura aproximada)'),
 _C('Bacia do Iguaçu','GEFS — chuva prevista em 14 dias','149','mm','2026-12-18','18/12–01/01','previsao',14,'Climatologia ≈ 102 mm (leitura aproximada)'),
 _C('Rio Iguaçu — Porto Capanema','GloFAS — cota prevista ao fim de dezembro','≈ 290','cm','2026-12-16','até 31/12','previsao',18,'Leitura aproximada; média climatológica ≈ 250–270 cm'),
 _C('Rio Paranapanema — Capivara/Jataizinho','GloFAS — vazão prevista ao fim de dezembro','≈ 900','m³/s','2026-12-16','até 31/12','previsao',18,'Leitura aproximada; média climatológica ≈ 450–550 m³/s'),
 _C('Pacífico equatorial','Anomalia de TSM (El Niño)','2,5','°C','2026-12-17','Diário','indice_diagnostico',19,'NOAA Coral Reef Watch'),
 _C('Pacífico equatorial','Chance de evento histórico (RONI ≥ 2,5 °C)','25','%','2026-12-10','NDJ','previsao',21,'CPC/NOAA: 1 em 4'),
 _O('Subsistema Sudeste/Centro-Oeste','Energia armazenada','61','%','2026-12-16','Diário','observado',5),
 _O('Subsistema Sul','Energia armazenada','86','%','2026-12-16','Diário','observado',5),
 _O('Subsistema Nordeste','Energia armazenada','59','%','2026-12-16','Diário','observado',5),
 _O('Subsistema Norte','Energia armazenada','44','%','2026-12-16','Diário','observado',5),
 _O('Subsistema Sudeste/Centro-Oeste','ENA — novembro','148','% MLT','2026-11','Novembro/2026','observado',4),
 _O('Subsistema Sul','ENA — novembro','316','% MLT','2026-11','Novembro/2026','observado',4),
 _O('Bacia do Paranapanema','ENA — dezembro parcial','292','% MLT','2026-12-16','01–16/12','observado',8),
 _O('Bacia do Tietê','ENA — dezembro parcial','271','% MLT','2026-12-16','01–16/12','observado',8),
 _O('Bacia do Paraná','ENA — dezembro parcial','184','% MLT','2026-12-16','01–16/12','observado',8),
 _O('Bacia do Grande','ENA — dezembro parcial','146','% MLT','2026-12-16','01–16/12','observado',8),
 _O('Bacia do Paranaíba','ENA — dezembro parcial','79','% MLT','2026-12-16','01–16/12','observado',8),
]
for loc,vu,ve,afl,dfl,p in [('UHE Furnas','83','85','1.011','479',13),('UHE Mascarenhas de Moraes','82','80','758','613',14),('UHE Marimbondo','77','73','2.470','3.280',15),
                           ('UHE Água Vermelha','62','68','4.048','1.607',16),('UHE Nova Ponte','50','98','304','128',20),('UHE Emborcação','56','85','335','139',21),
                           ('UHE Itumbiara','66','88','795','934',22),('UHE São Simão','56','65','1.830','1.437',23),('UHE Barra Bonita','87','91','1.440','1.473',26),
                           ('UHE Promissão','94','100','2.483','3.032',27),('UHE Três Irmãos','89','100','2.641','2.680',28),('UHE Ilha Solteira','83','100','5.616','3.764',29)]:
    IND += [_O(loc,'Volume útil',vu,'%','2026-12-16','Diário','observado',p, 'Painel individual; quadro da bacia indica 49%' if loc=='UHE Nova Ponte' else ''),
            _O(loc,'Volume de espera indicado no painel',ve,'%','2026-12-16','Diário','restricao',p,'Leitura do rótulo do painel'),
            _O(loc,'Afluência',afl,'m³/s','2026-12-16','Diário','observado',p),
            _O(loc,'Defluência',dfl,'m³/s','2026-12-16','Diário','observado',p)]
IND += [
 _O('UHE Furnas','Volume útil no início de dezembro (Res. ANA nº 193/2024)','72,1','%','2026-12-01','Início do mês','observado',12,'Faixa de operação normal'),
 _O('UHE Mascarenhas de Moraes','Volume útil no início de dezembro (Res. ANA nº 193/2024)','80,5','%','2026-12-01','Início do mês','observado',12,'Faixa de operação normal'),
 _O('UHE Emborcação','Volume útil no início de dezembro (Res. ANA nº 194/2024)','54,1','%','2026-12-01','Início do mês','observado',19,'Faixa de operação normal'),
 _O('UHE Itumbiara','Volume útil no início de dezembro (Res. ANA nº 194/2024)','64,1','%','2026-12-01','Início do mês','observado',19,'Faixa de operação normal'),
 _O('UHE Barra Bonita','Nível mínimo para navegação no Tietê','47,8','% VU','permanente','—','restricao',26,'446,50 m; FSARH 75-2018'),
 _O('UHE Promissão','Nível mínimo para navegação no Tietê','28,7','% VU','permanente','—','restricao',27,'381 m; FSARH 96-2018'),
 _O('UHE Jupiá','Defluência','10.212','m³/s','2026-12-16','Diário','observado',31),
 _O('UHE Porto Primavera','Defluência','10.640','m³/s','2026-12-16','Diário','observado',31),
 _O('UHE Jupiá','Defluência mínima','3.300','m³/s','permanente','—','restricao',31,'FSARH 5777-2024'),
 _O('UHE Porto Primavera','Defluência mínima','3.900','m³/s','2027-10-28','até 28/10/2027','restricao',31,'FSARH 11423-2026'),
 _O('UHE Três Irmãos','Pass-through — duração estimada','10 a 20','dias','2026-12-15','a partir de 15/12','cadastro',38,'Deslocamento de plantas aquáticas para jusante de Jupiá'),
]

ANNEX = [
 ('Reservatórios da RH Paraná — ONS (dados até 16/12)', ['Reservatório','VU 16/12','Volume de espera','Afluência','Defluência','VU 24/11 (11ª)','Fonte'],
  lambda lk: [['Furnas','<strong>83%</strong>','85%','1.011 m³/s','479 m³/s','70%',lk('ons',13)],
              ['Mascarenhas de Moraes','<strong>82%</strong>','80%','758 m³/s','613 m³/s','81%',lk('ons',14)],
              ['Marimbondo','<strong>77%</strong>','73%','2.470 m³/s','3.280 m³/s','59%',lk('ons',15)],
              ['Água Vermelha','<strong>62%</strong>','68%','4.048 m³/s','1.607 m³/s','37%',lk('ons',16)],
              ['Nova Ponte','<strong>50%</strong> (quadro 49%)','98%','304 m³/s','128 m³/s','46%',lk('ons',20)],
              ['Emborcação','<strong>56%</strong>','85%','335 m³/s','139 m³/s','53%',lk('ons',21)],
              ['Itumbiara','<strong>66%</strong>','88%','795 m³/s','934 m³/s','62%',lk('ons',22)],
              ['São Simão','<strong>56%</strong>','65%','1.830 m³/s','1.437 m³/s','41% / 42%',lk('ons',23)],
              ['Barra Bonita','<strong>87%</strong>','91%','1.440 m³/s','1.473 m³/s','82%',lk('ons',26)],
              ['Promissão','<strong>94%</strong>','100%','2.483 m³/s','3.032 m³/s','73%',lk('ons',27)],
              ['Três Irmãos','<strong>89%</strong>','100%','2.641 m³/s','2.680 m³/s','77%',lk('ons',28)],
              ['Ilha Solteira','<strong>83%</strong>','100%','5.616 m³/s','3.764 m³/s','—',lk('ons',29)]],
  'Valores diários do último registro dos painéis; volume de espera conforme o rótulo de cada painel.'),
 ('Energia natural afluente por bacia — ONS (% MLT)', ['Bacia','Até 24/11 (11ª)','Dezembro até 16/12','Fonte'],
  lambda lk: [[b,a,f'<strong>{c}</strong>',lk('ons',8)] for b,a,c in [('Paranapanema','335%','292%'),('Tietê','220%','271%'),('Paraná','186%','184%'),('Grande','122%','146%'),('Paranaíba','100%','79%')]],
  'Percentuais da MLT do respectivo mês.'),
 ('Chuva observada — CEMADEN e INMET/INPE', ['Indicador','Valor','Referência','Fonte'],
  lambda lk: [['Chuva 01–17/12 (CEMADEN)','<strong>173,3 mm</strong>','Climatologia de dezembro 174,6 mm',lk('cemaden',4)],
              ['Chuva 01/10–17/12 (CEMADEN)','<strong>560,2 mm</strong>','Climatologia out–dez 431,8 mm; indicado 134% da MLT',lk('cemaden',4)],
              ['Chuva dezembro parcial (INPE)','<strong>174,7 mm</strong>','Anomalia +75,0 mm',lk('inmet',4)],
              ['Chuva set–nov (INPE)','<strong>534,7 mm</strong>','Anomalia +200,3 mm',lk('inmet',3)]],
  'O percentual de 134% não se reproduz com os números da lâmina (560,2 ÷ 431,8 = 130%).'),
 ('Chuva prevista em 14 dias — GEFS (rodada 18/12)', ['Recorte','Previsão','Climatologia (≈)','11ª (rodada 26/11)','Fonte'],
  lambda lk: [['Bacia do Paraná','<strong>80 mm</strong>','≈ 107 mm','153 mm',lk('cemaden',15)],['Paranaíba','<strong>42 mm</strong>','≈ 120 mm','154 mm',lk('cemaden',12)],
              ['Grande','<strong>100 mm</strong>','≈ 137 mm','197 mm',lk('cemaden',12)],['Tietê','<strong>100 mm</strong>','≈ 122 mm','153 mm',lk('cemaden',13)],
              ['Paranapanema','<strong>120 mm</strong>','≈ 108 mm','125 mm',lk('cemaden',13)],['Itaipu','<strong>95 mm</strong>','≈ 90 mm','—',lk('cemaden',14)],
              ['Iguaçu','<strong>149 mm</strong>','≈ 102 mm','—',lk('cemaden',14)]],
  'Média do conjunto ao fim do horizonte. Climatologia lida da curva azul (leitura aproximada do gráfico).'),
 ('Índice bivariado de seca chuva–vazão (TSI) — CEMADEN', ['Local','Escala','Novembro','Dezembro parcial','Classe','Fonte'],
  lambda lk: [[l,s,n,f'<strong>{d}</strong>',c,lk('cemaden',p)] for l,s,n,d,c,p in [
     ('Itumbiara','TSI-6','0,10','−1,32','Seca severa',5),('Emborcação','TSI-6','0,04','−1,19','Seca moderada',5),('Nova Ponte','TSI-6','0,82','−0,55','Seca fraca',5),
     ('Furnas','TSI-6','0,57','0,50','Normal',5),('Marimbondo','TSI-6','0,56','0,66','Normal',5),('Rosana','TSI-6','1,85','2,17','Excesso excepcional',6),
     ('Capivara','TSI-6¹','1,92','2,25','Excesso excepcional',6),('Jurumirim','TSI-6','1,35','1,81','Excesso extremo',6),('Salto Caxias','TSI-6','1,62','1,62','Excesso extremo',6),
     ('Salto Santiago','TSI-6','1,53','1,54','Excesso severo',6),('Segredo','TSI-6','1,59','1,51','Excesso severo',6),
     ('Porto Primavera','TSI-12','−0,66','−0,31','Normal',7),('Itaipu','TSI-12','−0,04','0,38','Normal',7)]],
  '¹ Eixo do gráfico de Capivara rotulado SPI-6. Classes conforme a legenda da lâmina.'),
 ('Restrições e condicionantes informadas pelo ONS', ['Usina','Referência','Valor','Fonte'],
  lambda lk: [['Jupiá','Defluência mínima · FSARH 5777-2024 (permanente)','3.300 m³/s',lk('ons',31)],['Porto Primavera','Defluência mínima · FSARH 11423-2026 (até 28/10/2027)','3.900 m³/s',lk('ons',31)],
              ['Barra Bonita','Nível mínimo de navegação · FSARH 75-2018','446,50 m (47,8% VU)',lk('ons',26)],['Promissão','Nível mínimo de navegação · FSARH 96-2018','381 m (28,7% VU)',lk('ons',27)],
              ['Furnas / Mascarenhas de Moraes','Res. ANA nº 193/2024 · VU no início de dezembro','72,1% / 80,5% · faixa normal',lk('ons',12)],
              ['Emborcação / Itumbiara','Res. ANA nº 194/2024 · VU no início de dezembro','54,1% / 64,1% · faixa normal',lk('ons',19)]],
  'Restrições vigentes conforme apresentadas; não constituem decisão desta Sala.'),
]


def CATALOG(n_fig, n_cross, n_ind):
    return ('INMET/INPE, CEMADEN e ONS: dezembro chuvoso (173,3 mm até 17/12), Água Vermelha de 37% para 62% do volume útil e Paranaíba em 79% da MLT, '
            f'com Itumbiara em seca severa no índice chuva–vazão. {n_fig} figuras originais, {n_cross} cruzamentos e {n_ind} registros no Anexo I.')
