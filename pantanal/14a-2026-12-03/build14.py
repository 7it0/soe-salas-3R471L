#!/usr/bin/env python3
"""Build 14ª Pantanal (03/12/2026) web NT from local source PDFs. Reuses 13ª styles."""
import re, html, json, hashlib, csv, sys
from pathlib import Path
from datetime import datetime, timezone
import pymupdf as fitz

REPO = Path('/home/claude/soe-salas-prototipo')
W = REPO / 'pantanal/14a-2026-12-03'
REF = (REPO / 'pantanal/13a-2026-10-21/index.html').read_text(encoding='utf-8')
STYLES = ''.join(re.findall(r'<style[^>]*>.*?</style>', REF, re.S))
SCRIPT = re.findall(r'<script>(.*?)</script>', REF, re.S)[0]
VERSION = sys.argv[1] if len(sys.argv) > 1 else '0.1'
STATUS = sys.argv[2] if len(sys.argv) > 2 else 'andamento'
BASEURL = 'https://7it0.github.io/soe-salas-prototipo/pantanal/14a-2026-12-03/'
e = html.escape

SOURCES = {
 'inmet': ('INMET/INPE', 'REUNIAO_ANA_AltoParaguai_03122026.pptx.pdf'),
 'cemaden': ('CEMADEN', 'Apres.Cemaden_Pantanal_20261203.pptx.pdf'),
 'sgb': ('SGB', '20261203_SGB_CPRM_PARAGUAI.pdf'),
 'ons': ('ONS', 'Apresentação ONS - Sala de Acompanhamento da Bacia do Alto Paraguai (Pantanal) - 03_12_2026.pdf'),
}

SECTIONS = [
 ('inmet', 'INMET/INPE — diagnóstico meteorológico e previsões', [
  'O diagnóstico trimestral (agosto a outubro e acumulado) e o corte parcial de 01/12 mostram que a chuva voltou à bacia de forma irregular no espaço. Na média da área da bacia (MERGE), outubro e novembro de 2026 registram anomalias positivas, depois de meses de déficit no ciclo 2025/2026.',
  'Para os próximos dias (04 a 06/12), o modelo BAM indica núcleos de chuva distribuídos sobre a bacia. A previsão subsazonal (quatro semanas a partir de 02/12) e o prognóstico multimodelo para dezembro–fevereiro completam a leitura em escalas de tempo distintas. A climatologia de dezembro–fevereiro (1981–2010) corresponde ao trimestre mais chuvoso da região.',
  'O El Niño segue ativo no diagnóstico de outubro, e as previsões apresentadas indicam enfraquecimento ao longo de 2027. Implicação para a SOE: acompanhar a persistência e a localização da chuva nas cabeceiras do Alto Paraguai, sem converter probabilidades sazonais em afluências determinísticas.'],
  [(3,'Precipitação e anomalia — agosto a outubro de 2026','Acumulados mensais e trimestral, com as anomalias correspondentes. Chuva total e desvio em relação à climatologia devem ser lidos em conjunto.'),
   (5,'Anomalia de chuva na média da bacia — outubro de 2025 a novembro de 2026','Barras mensais (MERGE). Outubro e novembro de 2026 aparecem com anomalias positivas, depois de déficits relevantes no início do ciclo.'),
   (4,'Precipitação e anomalia — corte parcial em 01/12/2026','Corte parcial no início de dezembro. Não representa o fechamento do mês.'),
   (8,'Previsão de curto prazo — 04 a 06/12','Sequência diária do modelo BAM. A posição dos núcleos em relação às áreas contribuintes condiciona a resposta hidrológica.'),
   (9,'Previsão subsazonal — quatro semanas (BAM/INPE, referência 02/12)','Painéis semanais de anomalia de 02/12 a 29/12. A alternância de sinais entre semanas impede tratar o horizonte como condição uniforme.'),
   (14,'Prognóstico multimodelo — dezembro a fevereiro 2026/27','Probabilidade do tercil mais provável de temperatura e de precipitação (CPTEC/INMET/FUNCEME). O destaque da apresentação incide sobre a área do Pantanal.')]),
 ('cemaden', 'CEMADEN — níveis do rio Paraguai, seca hidrológica e previsões', [
  'Os níveis do rio Paraguai divergem fortemente entre as estações. Em Ladário, a média de novembro ficou em 54% da média histórica (MLT 1991–2020), e a cota de 02/12 é de 103 cm (69% da média). Em Porto Murtinho, a média de novembro ficou em 89%, mas a cota saltou de 258 cm (31/10) para 566 cm (30/11) e 573 cm (02/12), 180% da média para a data.',
  'A apresentação associa a subida em Porto Murtinho a uma cheia repentina, com registro jornalístico (g1) de decretação de calamidade pelo município após chuva que alagou cerca de 50% da cidade e desalojou 50 famílias. A informação de impacto é a reproduzida pelo CEMADEN; não há, no material, levantamento oficial de danos.',
  'O índice TSI de novembro melhora em relação a outubro, mas ainda indica seca hidrológica: TSI-12 de −1,50 em Ladário e −1,42 em Porto Murtinho (seca severa); TSI-6 de −1,26 em Ladário (severa) e −1,02 em Porto Murtinho (moderada). O acumulado de chuva desde dezembro de 2024 aparece em 93% da MLT.',
  'As previsões GEFS indicam cerca de 92 mm em 14 dias na média da bacia e cerca de 69 mm na sub-bacia de Ladário. O GloFAS/CEMADEN projeta cerca de 140 cm em Ladário e cerca de 715 cm em Porto Murtinho em 31/12. São trajetórias de modelo, sujeitas a atualização semanal.'],
  [(5,'Evolução dos níveis do rio Paraguai — Ladário e Porto Murtinho','Médias mensais de novembro (54% e 89% da MLT) e cotas diárias de 31/10, 30/11 e 02/12. O percentual de 02/12 compara a cota com a média histórica do dia; não é percentil.'),
   (6,'Porto Murtinho — cheia repentina no início de dezembro','Cota de 573 cm (180% da média histórica) após subida brusca no fim de novembro. Impactos citados conforme reportagem reproduzida na apresentação.'),
   (7,'TSI de novembro — persistência de seca hidrológica','Índice bivariado precipitação–cota em janelas de 12 e 6 meses. A melhora frente a outubro (−1,59) não equivale a normalização: as quatro leituras seguem em seca severa ou moderada.'),
   (2,'Precipitação nos últimos 30 dias — 02/11 a 02/12/2026','Acumulado e anomalia (INPE). Áreas com anomalia positiva convivem com déficits locais dentro da bacia.'),
   (9,'GEFS — chuva prevista para a bacia do Alto Paraguai (15 dias)','Curva acumulada e dispersão dos membros: cerca de 35 mm em 3 dias, 73 mm em 10 dias e 92 mm em 14 dias na média da área. Não é chuva uniforme em toda a bacia.'),
   (12,'GloFAS/CEMADEN — previsão de cotas até 31/12/2026','Ladário (~140 cm) e Porto Murtinho (~715 cm) em 31/12, com faixas de percentil da climatologia sazonal de cada estação.'),
   (13,'Condição do Pacífico — El Niño ativo','Anomalia de temperatura da superfície do mar de +2,4 °C destacada no produto NOAA de 29/11. Referência climática contextual, sem relação direta com a vazão de cada estação.')]),
 ('sgb', 'SGB — cotas, faixas de normalidade e cenários de Ladário', [
  'O quadro do Sistema de Alerta Hidrológico (SAH) Paraguai, com dados de 02/12/2026 (7h) em 16 estações, separa a bacia em três situações. Estão acima da faixa de normalidade para a época (percentis de permanência de 10% a 90%) Porto Murtinho (569 cm; faixa de 174 a 481 cm), Miranda (704 cm; faixa de 147 a 624 cm e acima do máximo histórico da data, 669 cm) e Coxim (411 cm; faixa de 206 a 404 cm). Porto Conceição está ligeiramente abaixo da faixa (276 cm; 278 a 406 cm). As demais, incluindo Ladário (103 cm; 41 a 235 cm) e Cáceres (180 cm; 128 a 355 cm), estão dentro da faixa, em geral abaixo da mediana.',
  'As subidas mais fortes em 14 dias estão em Porto Murtinho (+358 cm) e Miranda (+337 cm). O rio Miranda deságua no Paraguai a jusante de Ladário, o que reforça a leitura de que a cheia em Porto Murtinho vem de chuva intensa nas sub-bacias do sul (Miranda, Bonito, Porto Murtinho), e não da calha superior. O mapa MERGE de novembro do SGB confirma: anomalia de −16,5 mm na média da área contribuinte de Porto Murtinho, com núcleo positivo concentrado no sul.',
  'Em Ladário, o SGB lembra que a seca de 2019 (mínima de 85 cm em 30/11/2019) é a última comparável à de 2026. O mínimo de 2026 informado pelo CEMADEN, 95 cm em 30/11, está nessa ordem de grandeza. Os cotagramas análogos de 180 dias indicam subida gradual a partir de dezembro, mas com dispersão; não definem uma trajetória única.',
  'Ressalvas documentais: vários slides trazem o carimbo "Atualizado em 05/11/2026", embora os gráficos e a tabela indiquem 02/12/2026. A tabela mensal da página 10 (coluna "2025", novembro = 8 mm) não é coerente com o gráfico de barras da mesma lâmina e foi desconsiderada nesta NT.'],
  [(6,'Tabela resumo — 16 estações em 02/12/2026 (7h)','Cotas, variações de 7 e 14 dias, mediana e faixas de normalidade (P10–P90) e de mínimo/máximo para a data. Porto Murtinho, Miranda e Coxim acima da faixa; Ladário dentro dela.'),
   (8,'Ladário e Porto Murtinho — condição atual e previsão','Níveis de 2026 comparados com a zona de normalidade, mediana, máximos e mínimos. Porto Murtinho rompe a faixa no fim de novembro; Ladário segue na parte baixa da faixa.'),
   (9,'Cuiabá e Miranda — condição atual e previsão','Miranda acima do máximo histórico da data. A subida no rio Miranda, afluente a jusante de Ladário, é coerente com a cheia observada em Porto Murtinho.'),
   (10,'Anomalia de chuva de novembro — área contribuinte de Porto Murtinho (MERGE)','Anomalia média de −16,5 mm, com núcleo positivo no sul da bacia. Barras mensais comparadas à normal 1998–2024. A tabela à direita da lâmina não foi usada (ver ressalva).'),
   (13,'Ladário — cotagramas análogos para 180 dias','Anos históricos mais próximos do observado em 2026 e trajetória indicada. Sugere subida gradual a partir de dezembro; a dispersão entre análogos é grande.'),
   (4,'Ladário — mínimas anuais de 2016 a 2025','A seca de 2019 (85 cm em 30/11/2019) é apontada como a última comparável à de 2026. Recorde histórico: −69 cm em 17/10/2024.')]),
 ('ons', 'ONS — armazenamento e operação de Manso', [
  'A bacia do rio Paraguai responde por 0,3% da energia armazenada do subsistema Sudeste/Centro-Oeste. A EAR da bacia está em 68% (dados até 01/12/2026), e a ENA observada de novembro ficou abaixo da MLT.',
  'Em Manso, o volume útil está em 69,7% em 01/12, com pulso de afluência no fim de novembro (último registro de 260 m³/s) e defluência de 101 m³/s. A simulação de 02/12/2026 a 01/01/2027 usa afluência natural média de 99 m³/s (SMAP/ONS com chuva estendida do ECMWF) e defluência média de 92,7 m³/s, com geração de 45 MW. Nessas condições, o volume passa de 69,8% para 70,8%.',
  'A restrição de defluência mínima de 80 m³/s (FSARH 5645/2024, permanente) segue como referência operativa. Os cenários de vazão natural de Ponte de Pedra, Itiquira II, Jauru e Manso foram atualizados em 01/12/2026.'],
  [(11,'UHE Manso — afluência, defluência e volume útil','Série de dezembro de 2025 a dezembro de 2026. Volume útil de 69,7% em 01/12, depois de deplecionamento contínuo desde abril e de leve recuperação no fim de novembro.'),
   (19,'UHE Manso — evolução do volume e cenário até 01/01/2027','Cenário inferior: de 69,8% para 70,8%. É um resultado condicional às premissas de afluência e de defluência da simulação.'),
   (18,'Premissas da simulação de Manso','Horizonte, modelo de afluência, vazões médias e condição operativa (45 MW). Defluência mínima de 80 m³/s pela FSARH 5645/2024.'),
   (16,'Cenários de vazão natural — Manso','SMAP/ONS com precipitação estendida do ECMWF, previsão de 01/12/2026. A ampla dispersão das faixas de percentil indica incerteza elevada no horizonte.'),
   (6,'ENA e EAR da bacia do rio Paraguai','ENA observada abaixo da MLT ao longo de 2026; EAR da bacia em 68% em 01/12, acima das trajetórias de 2024 e 2025 na mesma época.')]),
]

CROSS = [
 ('Chuva observada recente', 'INMET/INPE: anomalia na média da bacia (MERGE) positiva em outubro (~+70 mm) e novembro (~+38 mm) [I, p. 5].', 'CEMADEN: mapa de 30 dias (02/11–02/12) com anomalias positivas e negativas dentro da bacia [C, p. 2]; acumulado desde dez/2024 em 93% da MLT [C, p. 4].', 'Convergência com cobertura complementar', 'A média de área do INMET e o mapa do CEMADEN apontam o mesmo sinal recente, mas o mapa mostra déficits locais que a média esconde. O acumulado de dois anos ainda abaixo da MLT explica por que a chuva recente não normalizou os rios.'),
 ('Chuva prevista no curto prazo', 'INMET/INPE: BAM, mapas diários de 04 a 06/12 com núcleos sobre a bacia [I, p. 8].', 'CEMADEN: GEFS, média de área de ~35 mm em 3 dias e ~92 mm em 14 dias; ~69 mm na sub-bacia de Ladário [C, pp. 9–10].', 'Cobertura complementar', 'Modelos, horizontes e formatos diferentes (distribuição espacial diária × acumulado médio). Não somar nem comparar diretamente os valores: o BAM indica onde chove, o GEFS indica quanto em média.'),
 ('Tendência para a 2ª quinzena de dezembro', 'INMET/INPE: BAM subsazonal, semanas 3 e 4 (16–29/12) [I, p. 9].', 'CEMADEN: CFS/NOAA (17–30/12) e ECMWF (14–27/12) [C, p. 11].', 'Convergência parcial', 'Os três produtos sugerem sinal neutro a negativo sobre a bacia nas semanas 3 e 4, com intensidade e localização diferentes. Os recortes semanais não coincidem exatamente: a comparação é de tendência, não de valores.'),
 ('El Niño', 'INMET/INPE: ATSM e vento de outubro/2026 e plumas ECMWF, UKMO, CFSv2, WMO, IRI e JMA [I, pp. 12–13].', 'CEMADEN: TSM NOAA de 29/11 com +2,4 °C e previsões NOAA/CPC (RONI) de intensidade [C, pp. 13–15].', 'Convergência com bases e datas distintas', 'As duas instituições caracterizam El Niño em curso e enfraquecimento ao longo de 2027. Diferem a base (ATSM mensal × produto diário) e a data de referência (outubro × 29/11).'),
 ('Prognóstico sazonal DJF', 'INMET/INPE: multimodelo brasileiro CPTEC/INMET/FUNCEME, tercil mais provável [I, p. 14].', 'CEMADEN: multimodelos europeu, norte-americano (NMME) e da WMO [C, p. 16].', 'Cobertura complementar', 'Conjuntos de modelos independentes para o mesmo trimestre. Devem ser lidos lado a lado; a NT não converte os sinais em um valor único de chuva ou de afluência.'),
 ('Vazões e níveis previstos', 'CEMADEN: GloFAS para a calha do rio Paraguai (Ladário ~140 cm e Porto Murtinho ~715 cm em 31/12) e vazões naturais sazonais [C, pp. 12 e 17].', 'ONS: SMAP/ONS com ECMWF para as cabeceiras em Mato Grosso (Manso, Ponte de Pedra, Itiquira, Jauru) [O, pp. 13–16].', 'Cobertura espacial distinta', 'O CEMADEN cobre a planície e a calha principal; o ONS, as sub-bacias de cabeceira com aproveitamentos. Não são resultados comparáveis entre si, mas descrevem trechos ligados do mesmo sistema.'),
 ('Ladário: % da média × faixa de normalidade', 'CEMADEN: 103 cm em 02/12, 69% da média histórica do dia [C, p. 5].', 'SGB: 103 cm em 02/12 (7h), dentro da faixa P10–P90 de 41 a 235 cm, abaixo da mediana de 130 cm [S, p. 6].', 'Divergência aparente', 'Mesma cota, métricas diferentes. Abaixo da média não significa fora da normalidade: a faixa do SGB é larga nesta época. Os dois enquadramentos devem ser citados juntos.'),
 ('Porto Murtinho: cota em 02/12', 'CEMADEN: 573 cm [C, pp. 5–6].', 'SGB: 569 cm às 7h, acima da faixa P10–P90 (174 a 481 cm) [S, p. 6].', 'Convergência', 'Diferença de 4 cm, compatível com horários de leitura distintos em um rio em subida (+137 cm em 7 dias). As duas fontes confirmam situação fora da normalidade.'),
 ('Origem da cheia em Porto Murtinho', 'CEMADEN: Ladário entre 95 e 103 cm em novembro, enquanto Porto Murtinho sobe 315 cm [C, p. 5].', 'SGB: Miranda em 704 cm, acima do máximo histórico da data, e +337 cm em 14 dias; núcleo de chuva positivo no sul da bacia [S, pp. 6, 9–10].', 'Convergência com cobertura complementar', 'O SGB fornece a peça que faltava: a água vem dos afluentes do sul, a jusante de Ladário. A cheia é regional e não indica recuperação do pulso do Pantanal.'),
 ('Chuva de novembro na bacia', 'INMET/INPE: anomalia de ≈ +38 mm na média da bacia, parte brasileira (MERGE) [I, p. 5].', 'SGB: anomalia de −16,5 mm na área contribuinte de Porto Murtinho, que inclui trechos na Bolívia e no Paraguai; normal 1998–2024 [S, p. 10].', 'Divergência aparente', 'Mesma base (MERGE), áreas e normais diferentes, com sinais opostos. Não se pode afirmar que novembro foi chuvoso em toda a bacia; a chuva foi concentrada no sul.'),
 ('Ladário: cenário para dezembro', 'CEMADEN: GloFAS indica cerca de 140 cm em 31/12 [C, p. 12].', 'SGB: cotagramas análogos sugerem subida gradual a partir de dezembro [S, p. 13].', 'Convergência parcial', 'Métodos diferentes (modelo hidrológico × análogos históricos) apontam para subida lenta. Nenhum dos dois indica retorno rápido à mediana.'),
 ('Porto Murtinho: evento × índice', 'CEMADEN: cota de 573 cm (180% da média) em 02/12, após subida no fim de novembro [C, pp. 5–6].', 'CEMADEN: TSI-6 de novembro em Porto Murtinho de −1,02, seca moderada [C, p. 7].', 'Divergência aparente', 'O TSI integra 6 e 12 meses até novembro e não capta plenamente um evento concentrado nos últimos dias do mês. A cheia não invalida o índice, e o índice não descarta a cheia.'),
 ('Volume útil de Manso', 'ONS: 69,7% no gráfico de operação, dados até 01/12 [O, p. 11].', 'ONS: 69,8% no início da simulação a partir de 02/12 [O, p. 19].', 'Divergência aparente (mesma instituição)', 'Diferença de 0,1 ponto percentual, provavelmente pela data de corte. A NT usa 69,7% como observado em 01/12 e 69,8% como ponto de partida da simulação.'),
 ('Datas de corte', 'CEMADEN: cotas até 02/12; chuva de 30 dias até 02/12.', 'ONS: dados até 01/12. INMET/INPE: parcial até 01/12 e previsões com referência 02/12.', 'Cortes distintos', 'As datas de cada instituição foram preservadas. Valores com datas diferentes não são observações simultâneas.'),
]

FOLLOW = [
 ('CEMADEN / municípios', 'Acompanhar a evolução de Porto Murtinho e os registros oficiais de danos (Defesa Civil), distinguindo cheia local de recuperação do pulso pantaneiro.'),
 ('ONS', 'Atualizar semanalmente a simulação de Manso, com afluência observada e defluência praticada, mantendo a referência de 80 m³/s da FSARH 5645/2024.'),
 ('INMET/INPE', 'Monitorar a persistência da chuva nas cabeceiras durante o trimestre DJF e a evolução do El Niño.'),
 ('SGB', 'Acompanhar Miranda, Coxim e Porto Murtinho acima da faixa de normalidade e confrontar semanalmente os cotagramas análogos de Ladário com o observado.'),
]

IND = [
 ('CEMADEN','Ladário','Cota observada','103','cm','2026-10-31','Observação diária','observado','cemaden',5,'Cota e não percentil'),
 ('CEMADEN','Ladário','Cota observada','95','cm','2026-11-30','Observação diária','observado','cemaden',5,'Cota e não percentil'),
 ('CEMADEN','Ladário','Cota observada','103','cm','2026-12-02','Observação diária','observado','cemaden',5,'69% da média histórica do dia'),
 ('CEMADEN','Ladário','Média mensal de cota','54','% da MLT','2026-11','Média de novembro','observado','cemaden',5,'MLT 1991-2020'),
 ('CEMADEN','Porto Murtinho','Cota observada','258','cm','2026-10-31','Observação diária','observado','cemaden',5,'Cota e não percentil'),
 ('CEMADEN','Porto Murtinho','Cota observada','566','cm','2026-11-30','Observação diária','observado','cemaden',5,'Cota e não percentil'),
 ('CEMADEN','Porto Murtinho','Cota observada','573','cm','2026-12-02','Observação diária','observado','cemaden',5,'180% da média histórica do dia'),
 ('CEMADEN','Porto Murtinho','Média mensal de cota','89','% da MLT','2026-11','Média de novembro','observado','cemaden',5,'MLT 1991-2020'),
 ('CEMADEN','Ladário','TSI-12','-1,50','adimensional','2026-11','Janela de 12 meses','indice_diagnostico','cemaden',7,'Seca hidrológica severa'),
 ('CEMADEN','Porto Murtinho','TSI-12','-1,42','adimensional','2026-11','Janela de 12 meses','indice_diagnostico','cemaden',7,'Seca hidrológica severa'),
 ('CEMADEN','Ladário','TSI-6','-1,26','adimensional','2026-11','Janela de 6 meses','indice_diagnostico','cemaden',7,'Seca hidrológica severa'),
 ('CEMADEN','Porto Murtinho','TSI-6','-1,02','adimensional','2026-11','Janela de 6 meses','indice_diagnostico','cemaden',7,'Seca hidrológica moderada'),
 ('CEMADEN','Bacia do Rio Paraguai','Precipitação acumulada desde dez/2024','93','% da MLT','2026-12-02','Acumulado','observado','cemaden',4,''),
 ('CEMADEN','Bacia do Alto Paraguai','Chuva prevista (GEFS, média)','92','mm','2026-12-03','14 dias','previsao','cemaden',9,'Média de área'),
 ('CEMADEN','Sub-bacia de Ladário','Chuva prevista (GEFS, média)','69','mm','2026-12-03','14 dias','previsao','cemaden',10,'Média de área'),
 ('CEMADEN','Ladário','Cota prevista (GloFAS)','140','cm','2026-12-31','Horizonte até 31/12','previsao','cemaden',12,'Valor aproximado'),
 ('CEMADEN','Porto Murtinho','Cota prevista (GloFAS)','715','cm','2026-12-31','Horizonte até 31/12','previsao','cemaden',12,'Valor aproximado'),
 ('CEMADEN','Pacífico Equatorial','Anomalia de TSM','2,4','°C','2026-11-29','NOAA Coral Reef Watch','observado','cemaden',13,'El Niño'),
 ('INMET/INPE','Bacia do Alto Paraguai','Anomalia de chuva – outubro','~70','mm','2026-10','Média mensal da bacia (MERGE)','observado','inmet',5,'Leitura aproximada do gráfico de barras'),
 ('INMET/INPE','Bacia do Alto Paraguai','Anomalia de chuva – novembro','~38','mm','2026-11','Média mensal da bacia (MERGE)','observado','inmet',5,'Leitura aproximada do gráfico de barras'),
 ('CEMADEN','Bacia do Alto Paraguai','Chuva prevista (GEFS, média) – 3 dias','35','mm','2026-12-03','3 dias','previsao','cemaden',9,'Média de área'),
 ('CEMADEN','Bacia do Alto Paraguai','Chuva prevista (GEFS, média) – 7 dias','60','mm','2026-12-03','7 dias','previsao','cemaden',9,'Média de área'),
 ('CEMADEN','Bacia do Alto Paraguai','Chuva prevista (GEFS, média) – 10 dias','73','mm','2026-12-03','10 dias','previsao','cemaden',9,'Média de área'),
 ('CEMADEN','Sub-bacia de Ladário','Chuva prevista (GEFS, média) – 3 dias','27','mm','2026-12-03','3 dias','previsao','cemaden',10,'Média de área'),
 ('CEMADEN','Sub-bacia de Ladário','Chuva prevista (GEFS, média) – 7 dias','44','mm','2026-12-03','7 dias','previsao','cemaden',10,'Média de área'),
 ('CEMADEN','Sub-bacia de Ladário','Chuva prevista (GEFS, média) – 10 dias','52','mm','2026-12-03','10 dias','previsao','cemaden',10,'Média de área'),
 ('CEMADEN','Porto Murtinho','Área urbana alagada (citação jornalística)','50','%','2026-12','Reportagem g1 reproduzida','impacto_citado','cemaden',6,'Não é levantamento oficial'),
 ('CEMADEN','Porto Murtinho','Famílias desalojadas (citação jornalística)','50','famílias','2026-12','Reportagem g1 reproduzida','impacto_citado','cemaden',6,'Não é levantamento oficial'),
 ('SGB','Ladário','Cota observada','103','cm','2026-12-02','02/12 7h','observado','sgb',6,'Dentro da faixa P10–P90 (41 a 235 cm)'),
 ('SGB','Porto Murtinho','Cota observada','569','cm','2026-12-02','02/12 7h','observado','sgb',6,'Acima da faixa P10–P90 (174 a 481 cm)'),
 ('SGB','Porto Murtinho','Variação em 14 dias','+358','cm','2026-12-02','14 dias','observado','sgb',6,''),
 ('SGB','Miranda','Cota observada','704','cm','2026-12-02','02/12 7h','observado','sgb',6,'Acima do máximo da data (669 cm)'),
 ('SGB','Miranda','Variação em 14 dias','+337','cm','2026-12-02','14 dias','observado','sgb',6,''),
 ('SGB','Coxim','Cota observada','411','cm','2026-12-02','02/12 7h','observado','sgb',6,'Acima da faixa P10–P90 (206 a 404 cm)'),
 ('SGB','Cáceres','Cota observada','180','cm','2026-12-02','02/12 7h','observado','sgb',6,'Dentro da faixa (128 a 355 cm)'),
 ('SGB','Cuiabá','Cota observada','123','cm','2026-12-02','02/12 7h','observado','sgb',6,'Dentro da faixa (90 a 345 cm)'),
 ('SGB','Porto Conceição','Cota observada','276','cm','2026-12-02','02/12 7h','observado','sgb',6,'Ligeiramente abaixo da faixa (278 a 406 cm)'),
 ('SGB','Área contribuinte de Porto Murtinho','Anomalia de chuva – novembro','-16,5','mm','2026-11','MERGE, normal 1998-2024','observado','sgb',10,'Núcleo positivo no sul da bacia'),
 ('SGB','Ladário','Mínima anual de 2019','85','cm','2019-11-30','Referência histórica','historico','sgb',4,'Última seca comparável à de 2026'),
 ('SGB','Ladário','Mínima histórica','-69','cm','2024-10-17','Série desde 1900','historico','sgb',3,''),
 ('SGB','SAH Paraguai','Pontos de monitoramento','16','estações','2026-12-03','Cadastro','cadastro','sgb',2,'~937.500 habitantes em municípios com previsão'),
 ('ONS','UHE Manso','Volume útil (capacidade)','2.888','hm³','—','Característica','cadastro','ons',5,''),
 ('ONS','UHE Ponte de Pedra','Volume útil (capacidade)','42','hm³','—','Característica','cadastro','ons',5,''),
 ('ONS','UHE Jauru','Volume útil (capacidade)','2,35','hm³','—','Característica','cadastro','ons',5,''),
 ('ONS','UHE Itiquira I e II','Volume útil (capacidade)','0,66','hm³','—','Característica','cadastro','ons',5,''),
 ('ONS','UHE Manso','Vazão MLT','167','m³/s','—','Média de longo termo','cadastro','ons',5,''),
 ('ONS','UHE Jauru','Vazão MLT','84','m³/s','—','Média de longo termo','cadastro','ons',5,''),
 ('ONS','UHE Ponte de Pedra','Vazão MLT','77','m³/s','—','Média de longo termo','cadastro','ons',5,''),
 ('ONS','UHE Itiquira I e II','Vazão MLT','75','m³/s','—','Média de longo termo','cadastro','ons',5,''),
 ('ONS','Bacia do Rio Paraguai','EAR','543','MWmês','2026-12-01','—','observado','ons',5,'0,3% da EAR do Sudeste/Centro-Oeste (200.339 MWmês)'),
 ('ONS','Bacia do Rio Paraguai','ENA de novembro','84','% da MLT','2026-11','Rótulo mensal do gráfico','observado','ons',6,'Leitura do rótulo do gráfico'),
 ('ONS','UHE Ponte de Pedra','Afluência','76','m³/s','2026-12-01','Último registro','observado','ons',8,''),
 ('ONS','UHE Ponte de Pedra','Defluência','89','m³/s','2026-12-01','Último registro','observado','ons',8,''),
 ('ONS','UHE Itiquira I','Afluência e defluência','55','m³/s','2026-12-01','Último registro','observado','ons',9,''),
 ('ONS','UHE Manso','Afluência','260','m³/s','2026-12-01','Último registro (pulso)','observado','ons',11,''),
 ('ONS','UHE Manso','Geração na simulação','45','MW','2026-12-02/2027-01-01','Condição operativa','cenario','ons',18,''),
 ('ONS','Bacia do Rio Paraguai','Energia armazenada (EAR)','68','%','2026-12-01','Dados até 01/12','observado','ons',6,''),
 ('ONS','UHE Manso','Volume útil observado','69,7','% VU','2026-12-01','Dados até 01/12','observado','ons',11,'Página 19 marca 69,8% no início da simulação'),
 ('ONS','UHE Manso','Defluência','101','m³/s','2026-12-01','Último registro','observado','ons',11,''),
 ('ONS','UHE Manso','Afluência natural média simulada','99','m³/s','2026-12-02/2027-01-01','Horizonte da simulação','cenario','ons',18,'SMAP/ONS com ECMWF'),
 ('ONS','UHE Manso','Defluência média simulada','92,7','m³/s','2026-12-02/2027-01-01','Horizonte da simulação','cenario','ons',18,''),
 ('ONS','UHE Manso','Volume útil ao fim da simulação','70,8','% VU','2027-01-01','Cenário inferior','cenario','ons',19,''),
 ('ONS','UHE Manso','Defluência mínima','80','m³/s','permanente','FSARH 5645/2024','restricao','ons',18,''),
]

def render():
    (W/'assets').mkdir(exist_ok=True)
    for key, _, _, figs in SECTIONS:
        pdf = fitz.open(W/'fontes'/f'{key}.pdf')
        for p, _, _ in figs:
            page = pdf[p-1]; z = 1800/page.rect.width
            page.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False).save(W/'assets'/f'{key}_{p:02d}.png')

def build():
    from PIL import Image
    global SIZES
    SIZES={f'assets/{p.name}':Image.open(p).size for p in (W/'assets').glob('*.png')}
    meta = {}
    for k,(lab,fn) in SOURCES.items():
        b = (W/'fontes'/f'{k}.pdf').read_bytes()
        meta[k] = {'institution': lab, 'filename': fn, 'sha256': hashlib.sha256(b).hexdigest(), 'pages': len(fitz.open(W/'fontes'/f'{k}.pdf')), 'bytes': len(b)}
    n = 0; secs = []
    for i,(key,title,paras,figs) in enumerate(SECTIONS,1):
        fl=[]
        for p,t,c in figs:
            n+=1; src=f'assets/{key}_{p:02d}.png'
            fl.append(f'<figure id="fig-{n:02d}"><a class="image-link" href="{src}" data-zoom="{src}" aria-label="Ampliar {e(t)}"><img src="{src}" alt="{e(t)} — {meta[key]["institution"]}; página {p}" width="{SIZES[src][0]}" height="{SIZES[src][1]}" loading="eager"></a><figcaption><strong>Figura {n:02d} · {e(t)}</strong>{e(c)}<span class="figsource">Fonte: {meta[key]["institution"]}, apresentação de 03/12/2026, página {p}. Reprodução da página original.</span><span class="figlinks"><a href="{src}" data-zoom="{src}">Ampliar figura</a><a href="fontes/{key}.pdf#page={p}" target="_blank" rel="noopener">Ver página na apresentação original</a></span></figcaption></figure>')
        secs.append(f'<section class="chapter" id="{key}"><div class="section-tag">Vertical {i:02d} · {len(figs)} figuras originais</div><h2>{e(title)}</h2>{"".join("<p>"+e(x)+"</p>" for x in paras)}<h3>Evidências gráficas da instituição</h3><div class="gallery">{"".join(fl)}</div><a class="backtop" href="#topo">Voltar ao início ↑</a></section>')
    final = STATUS == 'final'
    state = 'NT final da reunião · reunião encerrada' if final else 'Versão preliminar · reunião em andamento (15:00–17:00)'
    status_note = ('NT final da reunião — versão '+VERSION+'. Reunião encerrada, conforme informação do responsável. INMET/INPE, CEMADEN, SGB e ONS incorporados; quatro verticais, cruzamentos, Anexo I, '+str(sum(len(x[3]) for x in SECTIONS))+' reproduções e '+str(len(IND))+' registros numéricos. Não foram informadas ressalvas ou encaminhamentos formais da reunião; o quadro de acompanhamento traz recomendações analíticas, não deliberações. Ressalvas documentais preservadas. Sujeita à revisão da equipe.' if final else
       'Versão preliminar publicada durante a reunião, a partir das quatro apresentações recebidas (INMET/INPE, CEMADEN, SGB e ONS). Sujeita a revisão após o encerramento, com eventuais ressalvas e encaminhamentos registrados na reunião.')
    credit = '<div aria-label="Supervisão técnica e suporte de IA" class="supervision-credit"><p class="credit-name">Supervisionado por <strong>José Aguiar de Lima Jr.</strong></p><p>Especialista em Geoprocessamento<br/>Gabinete da Superintendência de Operações e Eventos Críticos — SOE/ANA</p><p class="credit-ai">Elaboração com suporte de inteligência artificial (IA).</p></div>'
    pdfname = 'NT_Pantanal_14a_03-12-2026_FINAL.pdf'
    pdfbtn = f'<a class="button primary" download="{pdfname}" href="documentos/{pdfname}">NT final da reunião · PDF</a>' if (W/'documentos'/pdfname).exists() or final else ''
    buttons = f'<div aria-label="Acesso à Nota Técnica e aos indicadores" class="header-links buttons nt-actions" data-nt-actions-version="1.0" role="group">{pdfbtn}<a class="button{"" if pdfbtn else " primary"}" href="#executivo">Ler NT integral</a><a class="button" download="indicadores.csv" href="indicadores.csv">Baixar indicadores · CSV</a></div><div class="nt-secondary-actions screen-only"><button class="nt-print-button" onclick="window.print()" type="button">Imprimir / salvar PDF</button></div>'
    cross = ''.join(f'<tr><td><strong>{e(t)}</strong></td><td>{e(a)}</td><td>{e(b)}</td><td class="small"><strong>{e(k)}</strong></td><td>{e(l)}</td></tr>' for t,a,b,k,l in CROSS)
    follow = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>Recomendação de acompanhamento; não deliberação formal registrada.</td></tr>' for a,b in FOLLOW)
    srcs = ''.join(f'<li><strong>{e(m["institution"])}</strong> — {m["pages"]} páginas. <a href="fontes/{k}.pdf" target="_blank" rel="noopener">Abrir apresentação integral</a> <span class="small">· SHA-256 {m["sha256"][:16]}…</span></li>' for k,m in meta.items())
    tipos={'observado':'Observado','previsao':'Previsão','cenario':'Cenário','indice_diagnostico':'Índice','restricao':'Restrição','cadastro':'Cadastro','impacto_citado':'Impacto citado','historico':'Histórico'}
    ini={'inmet':'I','cemaden':'C','sgb':'S','ons':'O'}
    rows=''.join(f'<tr><td>{e(r[0])}</td><td>{e(r[1])}</td><td>{e(r[2])}</td><td><strong>{e(r[3])}</strong></td><td>{e(r[4])}</td><td>{e(r[5])}</td><td>{tipos.get(r[7],r[7])}</td><td><a href="fontes/{r[8]}.pdf#page={r[9]}" target="_blank" rel="noopener">{ini[r[8]]}, p. {r[9]}</a></td><td class="small">{e(r[10])}</td></tr>' for r in IND)
    def tbl(head, rows):
        return '<div class="tablewrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    lk=lambda k,p: f'<a href="fontes/{k}.pdf#page={p}" target="_blank" rel="noopener">{ini[k]}, p. {p}</a>'
    a1=tbl(['Variável / recorte','Valor','Unidade','Período / natureza','Fonte / leitura'],[
      ['Anomalia de chuva na bacia — outubro','≈ +70','mm','Out/2026 · observado (MERGE), média de área',lk('inmet',5)+'. Leitura aproximada do gráfico.'],
      ['Anomalia de chuva na bacia — novembro','≈ +38','mm','Nov/2026 · observado (MERGE), média de área',lk('inmet',5)+'. Leitura aproximada do gráfico.'],
      ['Chuva acumulada desde dez/2024','93','% MLT','Até 02/12/2026 · observado acumulado',lk('cemaden',4)+'. Déficit de longo prazo persiste.'],
      ['GEFS — bacia do Alto Paraguai','35 · 60 · 73 · 92','mm','3 · 7 · 10 · 14 dias · previsão (média de área)',lk('cemaden',9)+'. Não é chuva uniforme.'],
      ['GEFS — sub-bacia de Ladário','27 · 44 · 52 · 69','mm','3 · 7 · 10 · 14 dias · previsão (média de área)',lk('cemaden',10)+'.'],
      ['Anomalia de TSM (El Niño)','+2,4','°C','29/11/2026 · NOAA Coral Reef Watch',lk('cemaden',13)+'. Contexto climático, não impacto local.']])
    a2=tbl(['Estação','21/10 (13ª)','31/10','30/11','02/12','% da média em 02/12','Média de nov. (% MLT)','GloFAS 31/12','Fonte'],[
      ['Ladário','123 cm','103 cm','95 cm','<strong>103 cm</strong>','69%','54%','≈ 140 cm',lk('cemaden',5)+'; '+lk('cemaden',12)],
      ['Porto Murtinho','320 cm','258 cm','566 cm','<strong>573 cm</strong>','180%','89%','≈ 715 cm',lk('cemaden',5)+'; '+lk('cemaden',12)]])
    st=[('Barra do Bugres','118','+30','+58','119','60 a 252','37 a 544','Dentro'),('Cáceres','180','−12','+45','240','128 a 355','56 a 448','Dentro'),('Porto Conceição','276','+6','+8','356','278 a 406','227 a 440','Abaixo'),('Bela Vista do Norte','297','−4','−11','311','281 a 364','250 a 391','Dentro'),('Cuiabá','123','+5','+12','194','90 a 345','38 a 738','Dentro'),('Barão de Melgaço','294','+19','+65','357','276 a 482','216 a 806','Dentro'),('Acima do Córrego Grande','134','+68','+48','155','98 a 266','25 a 426','Dentro'),('São José do Piquiri','202','+5','+8','235','192 a 290','163 a 348','Dentro'),('Pousada Taiamã','300','+30','+66','341','294 a 375','248 a 449','Dentro'),('Ladário','103','+15','+27','130','41 a 235','−8 a 330','Dentro'),('Coxim','411','−18','−6','338','206 a 404','145 a 466','Acima'),('Miranda','704','+145','+337','283','147 a 624','100 a 669','Acima (acima do máximo)'),('Palmeiras','255','+78','+48','201','138 a 381','102 a 518','Dentro'),('Porto Esperança','80','+28','+52','106','−32 a 217','−81 a 362','Dentro'),('Forte Coimbra','46','+45','+68','47','−91 a 177','−151 a 342','Dentro'),('Porto Murtinho','569','+137','+358','280','174 a 481','111 a 632','Acima')]
    a2b=tbl(['Estação','Cota (cm)','Var. 7 dias','Var. 14 dias','Mediana','Faixa P10–P90','Mín./máx. da data','Situação'],[[a,f'<strong>{b}</strong>',c,d,e_,f,g,h] for a,b,c,d,e_,f,g,h in st])
    a3=tbl(['Estação','TSI-12 out.','TSI-12 nov.','TSI-6 out.','TSI-6 nov.','Classe em novembro','Fonte'],[
      ['Ladário','−1,59','<strong>−1,50</strong>','−1,31','<strong>−1,26</strong>','Severa (12 e 6 meses)',lk('cemaden',7)],
      ['Porto Murtinho','−1,59','<strong>−1,42</strong>','−1,25','<strong>−1,02</strong>','Severa (12 meses) · moderada (6 meses)',lk('cemaden',7)]])
    a4=tbl(['Usina','Volume útil','Vazão MLT','Afluência (01/12)','Defluência (01/12)','Fonte / ressalva'],[
      ['Manso','2.888 hm³','167 m³/s','260 m³/s','101 m³/s',lk('ons',5)+'; '+lk('ons',11)+'. Afluência é pulso do fim de novembro.'],
      ['Ponte de Pedra','42 hm³','77 m³/s','76 m³/s','89 m³/s',lk('ons',5)+'; '+lk('ons',8)],
      ['Itiquira I e II','0,66 hm³','75 m³/s','55 m³/s','55 m³/s',lk('ons',5)+'; '+lk('ons',9)],
      ['Jauru','2,35 hm³','84 m³/s','—','—',lk('ons',5)+'. Valores finais do gráfico não legíveis com segurança.']])
    a5=tbl(['Variável','Valor','Natureza','Fonte / ressalva'],[
      ['EAR da bacia do rio Paraguai','68% · 543 MWmês','Observado até 01/12',lk('ons',5)+'; '+lk('ons',6)+'. 0,3% da EAR do SE/CO (200.339 MWmês).'],
      ['ENA de novembro','84% MLT','Observado mensal',lk('ons',6)+'. Rótulo do gráfico.'],
      ['Manso — volume útil','69,7%','Observado em 01/12',lk('ons',11)+'. A 13ª projetava 65,4% para 30/11.'],
      ['Manso — volume no início da simulação','69,8%','Ponto de partida, 02/12',lk('ons',19)],
      ['Manso — afluência natural média simulada','99 m³/s','Cenário 02/12/2026–01/01/2027',lk('ons',18)+'. SMAP/ONS com ECMWF.'],
      ['Manso — defluência média simulada','92,7 m³/s','Cenário · geração 45 MW',lk('ons',18)],
      ['Manso — volume útil ao fim da simulação','70,8%','Cenário inferior, 01/01/2027',lk('ons',19)+'. Condicional às premissas.'],
      ['Defluência mínima de Manso','80 m³/s','Restrição permanente',lk('ons',18)+'. FSARH 5645/2024.']])
    a6=tbl(['Variável','Valor','Natureza','Fonte / ressalva'],[
      ['Porto Murtinho — área urbana alagada','≈ 50%','Impacto citado (reportagem g1)',lk('cemaden',6)+'. Não é levantamento oficial.'],
      ['Ladário — seca comparável mais recente','85 cm','Mínima de 2019 (30/11/2019)',lk('sgb',4)+'. Mínimo de 2026: 95 cm em 30/11 (CEMADEN).'],
      ['Ladário — recorde histórico de mínima','−69 cm','17/10/2024',lk('sgb',3)+'. Série desde 1900.'],
      ['Porto Murtinho — famílias desalojadas','50','Impacto citado (reportagem g1)',lk('cemaden',6)+'. Decretação de calamidade citada na mesma lâmina.']])
    anexo=f'<section class="chapter" id="anexo-i"><div class="section-tag">Anexo</div><h2>ANEXO I — Resumo para o Relatório Anual / Reunião em números</h2><p>Quadro de consulta por variável, período e fonte. Observações, índices, previsões, cenários e impactos citados permanecem separados. Valores precedidos de ≈ foram lidos de gráficos. Referências: I = INMET/INPE, C = CEMADEN, S = SGB, O = ONS, com a página da apresentação. A base completa ({len(IND)} registros) está no <a href="indicadores.csv" download>CSV de indicadores</a>.</p><h3>I.1 Chuva observada, prevista e clima</h3>{a1}<h3>I.2 Níveis do rio Paraguai</h3>{a2}<p class="small">A coluna de 21/10 reproduz a 13ª reunião (CEMADEN). Percentuais da média referem-se ao dia; não são percentis.</p><h3>I.2b SGB — 16 estações do SAH Paraguai em 02/12/2026 (7h)</h3>{a2b}<p class="small">Fonte: {lk('sgb',6)}. Situação em relação à faixa de normalidade (percentis de permanência de 10% a 90% para a época do ano).</p><h3>I.3 Índice de seca TSI — 12 e 6 meses</h3>{a3}<h3>I.4 ONS — usinas da bacia do rio Paraguai</h3>{a4}<h3>I.5 ONS — armazenamento e simulação de Manso</h3>{a5}<h3>I.6 Impactos citados e referências históricas</h3>{a6}<p><a href="#topo">Voltar ao início ↑</a></p></section>'
    doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="14ª reunião do Pantanal, 03/12/2026: Nota Técnica web com INMET/INPE, CEMADEN e ONS."><title>Pantanal · 14ª reunião · Nota Técnica</title>{STYLES}<style>header a.back{{display:inline-block;border:0;padding:0;margin:0 0 18px;font:600 14px system-ui;color:#cce9ed;text-decoration:underline;text-underline-offset:3px;background:none}}header a.back:hover{{color:#fff}}@media print{{header a.back{{display:none}}}}</style></head><body id="topo"><header><a class="back" href="../../salas/#pantanal">← Sumário geral — Salas SOE</a><div class="eyebrow">SOE/ANA · Gabinete | Acompanhamento técnico</div><h1>14ª Reunião de Avaliação das Condições Hidrometeorológicas da Bacia do Alto Paraguai (Pantanal)</h1><p class="lead"><strong>Cheia localizada em Porto Murtinho, seca hidrológica persistente</strong></p><p>3 de dezembro de 2026 · {state}</p><p class="hero-meta">4 verticais · {n} figuras originais · Edição web {VERSION}</p>{credit}{buttons}</header><nav aria-label="Navegação da Nota Técnica"><a href="#executivo">Síntese</a><a href="#inmet">INMET/INPE</a><a href="#cemaden">CEMADEN</a><a href="#sgb">SGB</a><a href="#ons">ONS</a><a href="#cruzamentos">Cruzamentos</a><a href="#encaminhamentos">Acompanhamento</a><a href="#fontes">Fontes</a><a href="#anexo-i">Anexo I</a></nav><main>
<section class="chapter" id="executivo"><div class="section-tag">Leitura executiva</div><h2>Chuva de volta, rio ainda em seca — exceto onde transbordou</h2><p>A chuva de outubro e novembro ficou acima da média na bacia, mas a resposta dos rios é desigual. Porto Murtinho saltou para 573 cm (180% da média), com cheia repentina e decretação de calamidade no município. Ladário, a montante, segue baixo: 103 cm, 69% da média, embora ainda dentro da faixa de normalidade do SGB. A cheia vem das sub-bacias do sul: o rio Miranda está acima do máximo histórico para a data. O TSI de novembro melhora, mas ainda caracteriza seca hidrológica severa em Ladário. Em Manso, o volume útil está em 69,7% (01/12), cerca de 4 pontos acima do projetado na 13ª reunião, e a simulação do ONS indica 70,8% em 01/01/2027.</p><div class="metrics"><div class="metric"><span>Porto Murtinho · cota</span><b>573 cm</b><small>CEMADEN · 02/12 · 180% da média</small></div><div class="metric"><span>Ladário · cota</span><b>103 cm</b><small>CEMADEN · 02/12 · 69% da média</small></div><div class="metric"><span>Manso · volume útil</span><b>69,7%</b><small>ONS · 01/12 · 13ª projetava 65,4%</small></div><div class="metric"><span>Manso · cenário 01/01/2027</span><b>70,8%</b><small>ONS · defluência média 92,7 m³/s</small></div></div><div class="note{"" if final else " warning"}"><strong>Escopo e registro.</strong> {e(status_note)}</div><h3>Comparação com a 13ª reunião (21/10/2026)</h3><div class="tablewrap"><table><thead><tr><th>Indicador</th><th>13ª · 21/10</th><th>14ª · 03/12</th><th>Leitura</th></tr></thead><tbody><tr><td>Ladário · cota</td><td>123 cm</td><td>103 cm (02/12)</td><td>Queda de 20 cm; mínimo de 95 cm em 30/11</td></tr><tr><td>Porto Murtinho · cota</td><td>320 cm</td><td>573 cm (02/12)</td><td>Alta de 253 cm, concentrada no fim de novembro</td></tr><tr><td>TSI-12 · Ladário / P. Murtinho</td><td>−1,59 / −1,59</td><td>−1,50 / −1,42</td><td>Melhora; ambos ainda em seca severa</td></tr><tr><td>TSI-6 · Ladário / P. Murtinho</td><td>−1,31 / −1,25</td><td>−1,26 / −1,02</td><td>Ladário severa; Porto Murtinho moderada</td></tr><tr><td>Manso · volume útil</td><td>71,9% (20/10)</td><td>69,7% (01/12)</td><td>Acima dos 65,4% projetados para 30/11</td></tr></tbody></table></div><p class="small">Valores da 13ª conforme a <a href="../13a-2026-10-21/index.html">NT de 21/10/2026</a>. Datas de referência distintas entre instituições foram preservadas.</p></section>
{"".join(secs)}
<section class="chapter" id="cruzamentos"><div class="section-tag">Integração entre instituições</div><h2>Cruzamentos técnicos e consequências operacionais</h2><p>Convergência: INMET/INPE e CEMADEN identificam chuva acima da média em outubro e novembro, e as duas instituições caracterizam El Niño em curso com enfraquecimento em 2027. Os índices de seca do CEMADEN mostram que os rios respondem com defasagem.</p><p>Divergência aparente: Porto Murtinho em cheia (573 cm, 180% da média) convive com TSI de seca moderada no mesmo ponto e com Ladário, a montante, em 69% da média. É uma resposta localizada a chuva intensa a jusante de Ladário, não a volta do pulso de inundação do Pantanal.</p><p>Tensão operacional: em Manso, a afluência média simulada pelo ONS (99 m³/s) supera a defluência média (92,7 m³/s), o que permite leve recuperação do volume até 01/01/2027. O resultado depende de a chuva prevista se realizar nas cabeceiras em Mato Grosso, área que os produtos do CEMADEN para a calha do Paraguai não cobrem.</p><p>Incerteza: as previsões subsazonais e sazonais dos dois centros têm recortes e modelos distintos. Servem para acompanhar tendências e exigem revisão semanal; não autorizam inferir cheia generalizada nem normalização hidrológica.</p><h3>Confronto de dados entre instituições</h3><p>Confronto de dados de instituições diferentes (ou de páginas diferentes da mesma instituição) que tratam do mesmo tema com valores aparentemente distintos, coberturas espaciais diferentes ou informações complementares. Referências: I = INMET/INPE, C = CEMADEN, S = SGB, O = ONS, com a página da apresentação.</p><div class="tablewrap"><table><thead><tr><th>Tema</th><th>Dado A</th><th>Dado B</th><th>Tipo</th><th>Leitura</th></tr></thead><tbody>{cross}</tbody></table></div></section>
<section class="chapter" id="encaminhamentos"><div class="section-tag">Acompanhamento</div><h2>Quadro de acompanhamento</h2><div class="tablewrap"><table><thead><tr><th>Referência</th><th>Acompanhamento proposto</th><th>Status</th></tr></thead><tbody>{follow}</tbody></table></div></section>
<section class="chapter" id="fontes"><div class="section-tag">Documentação e rastreabilidade</div><h2>Fontes e apresentações integrais</h2><p>As figuras reproduzem páginas das apresentações recebidas para a reunião de 03/12/2026. As cópias abaixo são os arquivos usados nesta edição, identificados por SHA-256 no <a href="manifesto.json">manifesto</a>. Cortes de observação e previsão são os de cada instituição.</p><ul class="source-list">{srcs}</ul><p><a href="#anexo-i">Anexo I — Reunião em números ({len(IND)} registros)</a> · <a href="indicadores.csv" download>Indicadores · CSV</a> · <a href="https://www.gov.br/ana/pt-br/assuntos/monitoramento-e-eventos-criticos/eventos-criticos/apresentacoes-das-reunioes/apresentacoes-das-reunioes" target="_blank" rel="noopener">Apresentações das reuniões — ANA</a></p></section>
{anexo}
</main><footer>{credit}<p>3 de dezembro de 2026 · 14ª reunião do Pantanal · Edição web {VERSION}.<br/>Repositório pessoal de protótipos. Esta publicação não substitui ato administrativo, ata ou manifestação institucional formal.</p><p><a href="../../salas/#pantanal">← Sumário geral — Salas SOE (Alto Paraguai · Pantanal)</a> · <a href="#topo">Voltar ao início</a></p></footer><dialog id="zoom" aria-label="Figura ampliada"><button type="button">Fechar ×</button><img alt="Figura ampliada"><p id="zoom-caption"></p></dialog><script>{SCRIPT}</script></body></html>'''
    (W/'index.html').write_text(doc, encoding='utf-8')
    with open(W/'indicadores.csv','w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f,delimiter=';'); wr.writerow(['instituicao','local','indicador','valor','unidade','data_referencia','periodo','tipo','pagina_fonte','fonte_url','observacoes'])
        for r in IND: wr.writerow([*r[:8], r[9], f'{BASEURL}fontes/{r[8]}.pdf#page={r[9]}', r[10]])
    (W/'manifesto.json').write_text(json.dumps({'publication_version':VERSION,'version':VERSION,'date':'2026-12-03','status':('NT final da reunião' if STATUS=='final' else 'Versão preliminar · reunião em andamento'),'catalog_description':'INMET/INPE, CEMADEN e ONS: cheia localizada em Porto Murtinho (573 cm), seca hidrológica persistente em Ladário e Manso em 69,7%. 18 figuras originais, 9 cruzamentos e '+str(len(IND))+' registros no Anexo I. Inclui SGB (16 estações).','meeting':'2026-12-03 / 14ª Pantanal','generated_at_utc':datetime.now(timezone.utc).isoformat(),'figure_count':n,'indicator_rows':len(IND),'sources':meta,'missing_sources':['SGB']},ensure_ascii=False,indent=2),encoding='utf-8')
    print('ok', n, 'figs', len(IND), 'ind')

render(); build()
