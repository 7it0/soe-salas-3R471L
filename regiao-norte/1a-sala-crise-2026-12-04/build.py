#!/usr/bin/env python3
"""Build 1ª Reunião da Sala de Crise da Região Norte (04/12/2026) web NT.
Same pipeline and styles as pantanal/14a-2026-12-03 (reuses 13ª Pantanal CSS/JS).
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
BASEURL = 'https://7it0.github.io/soe-salas-prototipo/regiao-norte/1a-sala-crise-2026-12-04/'
DATE_BR = '04/12/2026'
e = html.escape

SOURCES = {
 'inmet': ('INPE/INMET', 'REUNIAO_ANA_Regiao_Norte_INPE_Inmet_04122026.pdf'),
 'cemaden': ('CEMADEN', 'Apres._CEMADEN-Regiao_Norte_041226.pptx.pdf'),
 'sgb': ('SGB', '262104_Sala_de_acompanhamento_ANA_SGB.pdf'),
 'censipam': ('CENSIPAM/SipamHidro', 'Censipam_SALA_CRISE_ANA_12_2026.pdf'),
 'ons': ('ONS', 'Apresentação ONS - Reunião de Crise da Região Norte - 04_12_2026.pdf'),
 'norte': ('Norte Energia (UHE Belo Monte)', '20261204_Cianobacterias_no_Bacaja.pdf'),
}
# Apresentações com aviso de confidencialidade: não hospedadas nem reproduzidas em figura.
NOT_HOSTED = {'norte': 9}
INI = {'inmet': 'I', 'cemaden': 'C', 'sgb': 'S', 'censipam': 'P', 'ons': 'O', 'norte': 'N'}
PENDING = 'A apresentação da Norte Energia traz aviso de informação restrita aos participantes; por isso, foi resumida em texto, sem reprodução de páginas nem hospedagem do arquivo.'

SECTIONS = [
 ('inmet', 'INPE/INMET — diagnóstico meteorológico e previsões', [
  'O diagnóstico de setembro, outubro e novembro de 2026 mostra acumulados baixos e anomalias negativas em quase toda a Região Norte, com o trimestre setembro–novembro deficitário de forma generalizada. O corte parcial de dezembro (até 03/12) concentra a pouca chuva no oeste (Amazonas e Acre); o leste da região segue praticamente sem acumulados.',
  'Para 05 a 07/12, o modelo BAM indica chuva mais organizada no oeste e no centro do Amazonas, com volumes menores no Pará e em Roraima. A previsão subsazonal (referência 02/12) mostra anomalia positiva no oeste na semana 1 (02–08/12) e predomínio de anomalias negativas no norte da região nas semanas 2 a 4 (09–29/12), áreas destacadas na apresentação. A temperatura fica acima da média nas quatro semanas.',
  'O prognóstico multimodelo CPTEC/INMET/FUNCEME para dezembro–fevereiro 2026/27 indica, com alta probabilidade, chuva no tercil inferior em Roraima, Amazonas, Pará e Amapá, justamente no trimestre que climatologicamente concentra a recarga da bacia. A temperatura deve ficar acima da média em todo o país. Implicação para a SOE: não há sinal climático de reversão rápida dos déficits antes de 2027.'],
  [(3,'Precipitação e anomalia — setembro a novembro de 2026','Acumulados e anomalias mensais e do trimestre. Predomínio de anomalias negativas em toda a região.'),
   (4,'Precipitação e anomalia — parcial de dezembro (até 03/12)','Chuva concentrada no oeste. Corte parcial; não representa o fechamento do mês.'),
   (7,'Previsão de curto prazo — 05 a 07/12 (BAM)','Núcleos de chuva no oeste e centro do Amazonas; leste da região com volumes menores.'),
   (8,'Previsão subsazonal de anomalia de precipitação — quatro semanas (BAM, ref. 02/12)','Semana 1 com sinal positivo no oeste; semanas 2 a 4 com anomalias negativas no norte da região.'),
   (9,'Previsão subsazonal de anomalia de temperatura — quatro semanas (BAM, ref. 02/12)','Temperatura acima da média sobre a Região Norte nas quatro semanas.'),
   (12,'Prognóstico multimodelo — dezembro a fevereiro 2026/27','Tercil mais provável de precipitação e de temperatura (CPTEC/INMET/FUNCEME). Destaque para o tercil inferior de chuva no norte amazônico.'),
   (13,'Previsão sazonal mensal de anomalias de precipitação — dezembro, janeiro e fevereiro','Desdobramento mensal do prognóstico: déficits persistem no norte nos três meses.')]),
 ('cemaden', 'CEMADEN — seca, índices TSI, impactos e previsões', [
  'A chuva de 03/11 a 03/12 (MERGE/INPE) ficou abaixo da média em Roraima, no norte do Amazonas e em grande parte do Pará, com anomalias de −50 a −250 mm. O SPI-3 e o SPI-6 de novembro mostram extensas áreas nas classes mais secas (−2,0 a −2,5) no norte do Amazonas, em Roraima e no Pará. O PICS de novembro indica predomínio das categorias de atenção e alerta (chuva e vegetação em queda), com manchas de recuperação parcial no leste.',
  'O índice bivariado TSI de novembro agravou-se em relação à 4ª reunião. Em 12 meses: Branco (Boa Vista) −2,16, seca excepcional; Negro (Manaus) −1,82, extrema; Juruá (Santos Dumont) −3,30, excepcional; Purus (Beruri) −1,55, severa; Tucuruí −1,33, severa. Em até 6 meses, todas as estações destacadas estão em seca excepcional: Branco −2,67, Negro −2,28, Solimões (Tabatinga) −3,32, Purus −2,38, Amazonas (Óbidos) −2,64 e Belo Monte −2,19. A bacia do Madeira aparece em normalidade no mapa de 12 meses.',
  'Em Boa Vista, a cota de 30/11 foi de 14 cm (7% da MLT), abaixo da mínima de 28 cm registrada para a data em 2015. Em Rio Branco (AC), o rio Acre estava em 1,4 m em 26/11 (32% da MLT). O painel de impactos compilado pelo CEMADEN (fontes jornalísticas e Defesa Civil) registra 95% de Roraima em seca grave (out/2026), 52 municípios em emergência no Amazonas com mais de 165 mil famílias afetadas, e 86% do Acre em seca grave, com emergência reconhecida nos 22 municípios. A apresentação reproduz ainda notícia de declaração de escassez hídrica pela ANA nos rios Purus, Acre, Iaco e Juruá, válida até 28/02/2027.',
  'O GEFS (rodada de 04/12) projeta, em 14 dias, cerca de 142 mm no Solimões, 105 mm no Acre e 88 mm no Negro, acima ou próximos da climatologia, e volumes abaixo da climatologia no Madeira (86 mm), no Tapajós (90 mm) e no Araguaia–Tocantins (58 mm). Para as semanas 3 e 4, CFS e ECMWF convergem em anomalias negativas sobre o Norte. O GloFAS (29/11) não mostra recuperação em Boa Vista e Caracaraí até 29/12; indica subida no rio Acre, no Madeira (Porto Velho e Manicoré, abaixo da média climatológica) e, a partir de ~20/12, em Óbidos. El Niño muito forte: Niño 3.4 em +2,4 °C (30/11), pico previsto em NDJ (~+2,5 °C).'],
  [(2,'Precipitação acumulada e anomalia — 03/11 a 03/12/2026 (MERGE)','Déficit no norte e no leste da região; anomalias positivas localizadas no centro-sul.'),
   (3,'SPI-3 e SPI-6 — novembro de 2026','Classes mais secas concentradas em Roraima, norte do Amazonas e Pará.'),
   (5,'Seca no Norte — Amazonas, Roraima e Acre (painel de impactos)','Compilação de Monitor de Secas, Defesa Civil e imprensa. Impactos citados; não são levantamento oficial da Sala.'),
   (7,'Boa Vista e Rio Branco (AC) — regiões mais críticas','Boa Vista em 14 cm (7% MLT) em 30/11, abaixo da mínima de 2015 para a data; rio Acre em 1,4 m (32% MLT) em 26/11.'),
   (8,'TSI — escala de longo prazo (até 12 meses), novembro de 2026','Branco e Juruá em seca excepcional; Negro em seca extrema; Madeira em normalidade.'),
   (9,'TSI — escala de médio prazo (até 6 meses), novembro de 2026','Seca excepcional em Branco, Negro, Solimões, Purus, Amazonas e Belo Monte. Alguns painéis da lâmina estão rotulados como TSI-3.'),
   (10,'GEFS — chuva prevista para as próximas duas semanas (04/12)','Acumulados semanais e anomalias: oeste mais chuvoso; déficit no centro-leste na segunda semana.'),
   (13,'GEFS — bacia do rio Negro, 14 dias','Acumulado médio de ~88 mm até 18/12, ligeiramente acima da climatologia, com grande dispersão entre membros.'),
   (17,'Tendência para a 3ª e 4ª semanas — CFS e ECMWF','Os dois centros indicam anomalias negativas de chuva sobre o Norte entre 14 e 30/12.'),
   (18,'GloFAS — Boa Vista, Caracaraí e Rio Branco (AC) até 29/12','Sem recuperação no rio Branco; subida no rio Acre ainda abaixo da média climatológica.'),
   (19,'GloFAS — Óbidos e Beruri até 29/12','Óbidos estável até ~20/12 e em subida no fim do mês; Beruri em leve subida, abaixo da faixa climatológica.'),
   (21,'El Niño — previsão NOAA/CPC e anomalia de TSM','Categoria muito forte, próximo do pico. A influência no clima persiste mesmo na fase de enfraquecimento.')]),
 ('sgb', 'SGB — condição atual dos rios e prognósticos hidrológicos', [
  'O mapa de percentis do SGB mostra a bacia amazônica dominada por estações nos percentis mais baixos (mínima a 10%), concentradas em Roraima, no rio Negro e nas bacias do Acre e do Purus. No rio Branco, Boa Vista e Caracaraí seguem abaixo da zona de normalidade, junto às mínimas da série. No Negro, as estações do médio curso e Manaus estão abaixo da faixa; em Manaus, a recessão se estabilizou em patamar baixo no início de dezembro.',
  'A chuva observada de 03/11 a 02/12 (categorização de Renato Senna, clima-amazônia) classifica a maioria das sub-bacias como seca a extremamente seca. O prognóstico subsazonal multimodelo calibrado indica, para 02–08/12, anomalias positivas no oeste (Solimões, Juruá, Javari, Içá) e negativas no leste (Branco, Negro, Madeira, Tapajós, Xingu); para 09–15/12, o déficit se expande para a maior parte da bacia.',
  'Os prognósticos hidrológicos (modelos SGB/UFSC em testes operacionais) apontam: Caracaraí (14710000) estável em torno de 57–60 cm até 18/12 (SMAP), com faixa de incerteza ampla; estação 14420000 no rio Negro subindo de ~490 cm para ~555 cm até 18/12 (R3), ainda abaixo da mediana histórica (~625 cm); Porto Velho em subida, abaixo da mediana; Tabatinga em subida; Manaus praticamente estável no curto prazo (SAH Amazonas). São trajetórias de modelos em teste, sujeitas a atualização semanal.'],
  [(3,'Bacia Amazônica — percentis de nível por estação','Predomínio de estações na faixa mínima–10% em Roraima, no Negro e no sudoeste da bacia.'),
   (4,'Rio Branco — Boa Vista e Caracaraí','Níveis observados abaixo da zona de normalidade (P10–P90) desde agosto, junto às mínimas.'),
   (6,'Rio Negro — estações do médio curso','Níveis abaixo da faixa de normalidade na vazante de 2026.'),
   (8,'Solimões, Purus e Negro em Manaus','Manaus em recessão até o fim de novembro, com estabilização em patamar baixo.'),
   (13,'Chuva observada categorizada — 03/11 a 02/12/2026','Maioria das 32 sub-bacias nas categorias seco a extremamente seco.'),
   (14,'Prognóstico subsazonal multimodelo — 02–08/12 e 09–15/12','Oeste chuvoso na primeira semana; déficit predominante na segunda.'),
   (17,'Prognóstico — Caracaraí, rio Branco (SMAP)','Cota prevista estável em ~57 cm até 18/12. Sem sinal de recuperação no curto prazo.'),
   (20,'Prognóstico — rio Negro, estação 14420000 (R3)','Subida prevista até ~555 cm em 18/12, abaixo da mediana histórica.'),
   (23,'Prognóstico — Tabatinga–Manaus (SAH Amazonas)','Manaus com previsão de estabilidade no curto prazo; Fonte Boa e Itapéua abaixo da faixa.')]),
 ('censipam', 'CENSIPAM/SipamHidro — severidade da estiagem, níveis e cota mínima', [
  'Os três produtos de chuva (CPC/NOAA, GPM/NASA e MERGE/INPE) confirmam acumulados baixos em 30 dias no norte da bacia (Roraima e alto Negro), e o SPI de 03/11 a 02/12 indica anomalias negativas severas a extremas no Negro, no Solimões e no Branco. O índice de severidade da estiagem (Dt) mostra estiagem moderada predominante em toda a região em 03/12, com núcleos severos e extremos no nordeste do Pará e Amapá e alívio relativo no oeste.',
  'A evolução dos últimos 30 dias classifica as sub-bacias do Branco, Negro, Trombetas e baixo Amazonas em expansão ou estabilidade com expansão da área afetada, e o oeste e parte do leste em retração. Os alertas ativos de população atingida aumentaram entre 01/11 e 03/12 ao longo da calha Solimões–Amazonas e em Roraima.',
  'Situação das estações (02/12, salvo indicação): Manaus 1.584 cm, −20 cm em 15 dias, anomalia negativa extrema; Humaitá 1.119 cm, extrema; Rio Branco (AC) 232 cm, +30 cm, extrema; Tabatinga 360 cm, −58 cm, severa; Porto Velho 423 cm (04/12), +52 cm, severa; Óbidos 48 cm, severa; Cucuí 1.479 cm, leve; Santarém 117 cm, leve. Em normalidade: Cruzeiro do Sul (657 cm em 04/12, +206 cm), Itaituba (257 cm), Boa Sorte no Xingu (442 cm) e Marabá (342 cm). O resumo de 01/12 destaca atenção em Solimões/Negro/Amazonas, Araguaia/Tocantins e Amapari, e o comparativo com 01/12/2024 mostra mais estações em vermelho em 2026.',
  'A previsão sazonal de cota mínima (modelos com TSM do Pacífico e do Atlântico e pressão em Darwin e Taiti) indica, para Manaus, mínimas observadas de novembro abaixo das trajetórias dos modelos e retomada gradual em dezembro, ainda em faixa de anomalia negativa. Comportamento semelhante aparece em Óbidos, Santarém e Porto Velho.'],
  [(3,'Precipitação acumulada — 7, 15 e 30 dias (ref. 02/12)','Três produtos (CPC, GPM e MERGE) com déficit no norte da bacia.'),
   (4,'SPI — 03/11 a 02/12/2026 (CPC/NOAA)','Anomalias negativas severas a extremas no Negro, Solimões e Branco.'),
   (8,'Severidade da estiagem (Dt) por sub-bacia — 03/10, 03/11 e 03/12','Estiagem moderada predominante; núcleos severos/extremos no nordeste.'),
   (9,'Evolução temporal dos últimos 30 dias','Expansão no Branco, Negro, Trombetas e baixo Amazonas; retração no oeste.'),
   (11,'Alertas ativos — população atingida, 01/11 × 01/12','Aumento dos alertas ao longo da calha Solimões–Amazonas e em Roraima.'),
   (17,'Rio Negro — Manaus','1.584 cm em 02/12, −20 cm em 15 dias. Anomalia negativa extrema.'),
   (15,'Rio Acre — Rio Branco (AC)','232 cm em 02/12, +30 cm em 15 dias. Anomalia negativa extrema apesar da subida recente.'),
   (18,'Rio Madeira — Porto Velho','423 cm em 04/12, +52 cm em 15 dias. Anomalia negativa severa.'),
   (25,'Resumo hidrológico em 01/12/2026','Atenção: Solimões/Negro/Amazonas, Araguaia/Tocantins e Amapari.'),
   (26,'Condição hidrológica — comparativo 01/12/2024 × 01/12/2026','Mais estações em anomalia negativa em 2026 do que no mesmo dia de 2024.'),
   (32,'Previsão sazonal de cota mínima — Manaus','Observado de novembro abaixo das trajetórias dos modelos; retomada gradual em dezembro.')]),
 ('ons', 'ONS — afluências, armazenamento e operação', [
  'A energia armazenada do subsistema Norte caiu para 50% (observado até 02/12), contra 65% na 4ª reunião, e a ENA de novembro ficou em torno de 59% da MLT. As vazões naturais de novembro estão abaixo da MLT em todas as bacias apresentadas: Madeira em Santo Antônio 7.421 m³/s (76% MLT, P21); Xingu em Pimental 1.129 m³/s (60%, P9); Teles Pires em São Manoel 1.044 m³/s (73%, P10); Uatumã em Balbina 106 m³/s (44%, P5); Araguari em Ferreira Gomes 64 m³/s (32%, P4).',
  'Os cenários inferiores para a média de dezembro (SMAP/ONS com precipitação estendida do ECMWF) são: Madeira 10.095 m³/s (63% MLT), Xingu 1.630 m³/s (42%), Teles Pires 1.326 m³/s (58%), Uatumã 123 m³/s (40%) e Araguari 49 m³/s (20%).',
  'Balbina está com 30% do volume útil (02/12), contra cerca de 55% na 4ª reunião, com defluência de 1.183 m³/s para afluência de 116 m³/s. Em Jirau, o replecionamento começou em 01/11 a 20 cm/dia, com previsão de atingir 90,0 m em 21/12; a continuidade foi retomada em 04/12 à mesma taxa. Santo Antônio opera entre 70,5 e 71,3 m. No Xingu, o hidrograma B do TVR para 2027 (FSARH 11546/2026) prevê 1.100 m³/s em janeiro, 1.600 em fevereiro e 4.000 em março, chegando a 8.000 m³/s em abril.'],
  [(5,'ENA e EAR do subsistema Norte','EAR em 50% (02/12); ENA abaixo da MLT desde junho.'),
   (7,'Madeira — vazões naturais em Santo Antônio','Novembro em 76% da MLT; cenário inferior de dezembro em 63%.'),
   (8,'UHE Jirau — operação','Replecionamento a 20 cm/dia desde 01/11; meta de 90,0 m em 21/12.'),
   (11,'Xingu — vazões naturais em Pimental e hidrograma do TVR 2027','Novembro em 60% da MLT; cenário inferior de dezembro em 42%.'),
   (13,'Araguari — vazões naturais em Ferreira Gomes','Novembro em 32% da MLT (P4); cenário inferior de dezembro em 20%.'),
   (15,'Teles Pires — vazões naturais em São Manoel','Novembro em 73% da MLT; cenário inferior de dezembro em 58%.'),
   (17,'Uatumã — vazões naturais em Balbina','Novembro em 44% da MLT (P5); cenário inferior de dezembro em 40%.'),
   (18,'UHE Balbina — operação','Volume útil em 30%; defluência de 1.183 m³/s contra afluência de 116 m³/s (02/12).')]),
 ('norte', 'Norte Energia — floração de cianobactérias no rio Bacajá', [
  'O rio Bacajá, afluente da margem direita do Xingu, deságua no Trecho de Vazão Reduzida (Volta Grande) da UHE Belo Monte, a jusante dos reservatórios. A floração de cianobactérias foi observada pela primeira vez em outubro de 2026, relatada inicialmente por indígenas da TI Trincheira Bacajá a mais de 200 km da foz. O monitoramento da Norte Energia a registrou até cerca de 40 km da foz, além da área de influência direta definida no EIA (30 km). A empresa monitora o rio desde 2011 por condicionante de licenciamento.',
  'A bacia tem cerca de 61.000 km², com 82% de formação florestal e 15% de pastagem (estimativa da apresentação), e forte pressão de garimpo e agropecuária no alto curso. Em 2026, o nível ficou abaixo da média histórica em todo o ano hidrológico. A vazão mínima de outubro foi de 3,6 m³/s, 35% abaixo da mínima histórica do mês (5,5 m³/s), e a temperatura da água chegou a 31,7–33,1 °C nos pontos amostrados em 29/10.',
  'Seis campanhas semanais (29/10 a 02/12), com sonda multiparamétrica e rede de plâncton, confirmaram a floração por cor, odor, pH, oxigênio dissolvido, clorofila-a e densidade elevados. Segundo a empresa, a densidade ficou abaixo de 20.000 células/mL e as cianotoxinas abaixo do valor máximo permitido; o evento se dissipou em 7 a 12 dias, e não houve sinal da pluma 5 km a jusante da foz no Xingu. Os fatores associados apontados são o pulso de nutrientes (fósforo e nitrogênio acima do histórico, ligados a garimpo, desmatamento e agricultura), a seca com El Niño, a vazão reduzida e a origem a montante da área de influência da usina.',
  'Implicação para a Sala: é o primeiro impacto de qualidade da água associado à estiagem registrado nesta série de reuniões. As conclusões sobre causa e área de influência são da empresa responsável pelo empreendimento e não foram avaliadas de forma independente nesta NT.'],
  []),
]

CROSS = [
 ('Chuva observada recente','INPE/INMET: anomalias negativas em set–nov e parcial de dezembro concentrada no oeste [I, pp. 3–4].','CEMADEN, SGB e CENSIPAM: déficit de 30 dias no norte e no leste em MERGE, categorização por sub-bacia, CPC e GPM [C, p. 2; S, p. 13; P, p. 3].','Convergência','Quatro instituições e três produtos de satélite apontam o mesmo padrão: o eixo Branco–Negro e o leste da região seguem sem a chuva que normalmente inicia a enchente.'),
 ('Chuva prevista — duas semanas','CEMADEN (GEFS): Negro ~88 mm em 14 dias, ligeiramente acima da climatologia; Solimões e Acre acima [C, pp. 11, 13, 15].','INPE (BAM) e SGB (multimodelo): anomalias negativas no norte da região a partir da 2ª semana [I, p. 8; S, p. 14].','Divergência parcial','Para o Negro, o GEFS é mais favorável que o BAM e o multimodelo. A diferença de horizonte e de área (bacia inteira × norte da bacia) explica parte dela. Tratar a chuva no Negro como incerta, não como alívio.'),
 ('3ª e 4ª semanas e trimestre DJF','CEMADEN: CFS e ECMWF negativos no Norte (14–30/12) e multimodelos europeu, NMME e WMO abaixo da normal em DJF [C, pp. 17, 22].','INPE/INMET: tercil inferior em DJF no norte amazônico e déficits mensais em dez, jan e fev [I, pp. 12–13].','Convergência','Todos os produtos sazonais apontam chuva abaixo da normal no período da recarga. Não há sinal de reversão antes de 2027.'),
 ('Boa Vista / rio Branco','CEMADEN: 14 cm em 30/11 (7% MLT), abaixo da mínima de 2015 para a data; TSI-12 −2,16 (excepcional) [C, pp. 7–8].','SGB: Boa Vista e Caracaraí abaixo da zona de normalidade; Caracaraí estável em ~57 cm até 18/12 (SMAP). GloFAS sem recuperação até 29/12 [S, pp. 4, 17; C, p. 18].','Convergência','Situação mais crítica da região, sem perspectiva de recuperação em dezembro. Coerente com a escassez declarada pela Res. ANA nº 311/2026 (Tacutu e Maú).'),
 ('Manaus / rio Negro','CENSIPAM: 1.584 cm em 02/12, −20 cm em 15 dias, anomalia negativa extrema [P, p. 17].','CEMADEN: TSI-12 −1,82 (extrema) e TSI-6 −2,28 (excepcional). SGB: estabilização em patamar baixo [C, pp. 8–9; S, pp. 8, 23].','Convergência com métricas distintas','Recessão quase interrompida, mas sem início da enchente. Classes de índices diferentes (TSI × percentil de cota) não devem ser somadas.'),
 ('Rio Acre e Juruá','CEMADEN: rio Acre em 1,4 m em 26/11 (32% MLT); TSI-12 do Juruá −3,30 [C, pp. 7–8].','CENSIPAM: Rio Branco (AC) 232 cm (+30 cm, ainda anomalia extrema) e Cruzeiro do Sul 657 cm (+206 cm, normalidade) [P, pp. 14–15].','Divergência aparente','A chuva do oeste já levanta os níveis, mas o TSI integra 6 a 12 meses de déficit. Subida recente não equivale a fim da seca hidrológica.'),
 ('Madeira','ONS: vazão natural de novembro em 76% MLT; cenário inferior de dezembro em 63% [O, p. 7]. CEMADEN: Madeira em normalidade no TSI-12 [C, p. 8].','CENSIPAM: Porto Velho 423 cm (anomalia severa) e Humaitá 1.119 cm (anomalia extrema) [P, pp. 18–19].','Divergência aparente','O índice de 12 meses ainda reflete a cheia anterior; as cotas atuais mostram déficit. Acompanhar a navegação no trecho Porto Velho–Humaitá e o replecionamento de Jirau até 21/12.'),
 ('Xingu','CENSIPAM: Boa Sorte em 442 cm, normalidade [P, p. 23].','CEMADEN: TSI-6 de Belo Monte −2,19 (excepcional). ONS: Pimental em 60% MLT; cenário inferior de dezembro em 42% [C, p. 9; O, p. 11].','Divergência aparente','Estação de montante em normalidade convive com déficit integrado na usina. Com o fim da flexibilização em 30/11, a vazão mínima volta a 300 m³/s; o hidrograma do TVR de 2027 já está definido.'),
 ('Tapajós','CENSIPAM: Itaituba em normalidade (+82 cm) e Santarém em anomalia leve [P, pp. 21–22].','ONS: Teles Pires em 73% MLT. CEMADEN: GEFS no Tapajós ligeiramente abaixo da climatologia [O, p. 15; C, p. 16].','Convergência parcial','Bacia com recuperação inicial, a mais favorável do conjunto, mas sem folga.'),
 ('Balbina × calha do Amazonas','ONS: Balbina em 30% VU (02/12), defluência de 1.183 m³/s para afluência de 116 m³/s [O, p. 18].','ONS: cenário inferior de dezembro em 40% MLT (123 m³/s) [O, p. 17]. 4ª reunião: ~55% VU.','Tensão operacional','Queda de cerca de 25 pontos percentuais em seis semanas. Deplecionamento nesse ritmo não se sustenta sem recarga; acompanhar a política operativa e os usos a jusante.'),
 ('Xingu: quantidade × qualidade da água','Norte Energia: vazão mínima de outubro no Bacajá de 3,6 m³/s (−35% da mínima histórica) e água a 31,7–33,1 °C; floração confirmada [N, pp. 6, 8].','ONS: Pimental em 60% MLT em novembro; CEMADEN: TSI-6 de Belo Monte −2,19 (excepcional) [O, p. 11; C, p. 9].','Cobertura complementar','A estiagem já produz efeito de qualidade da água num afluente do TVR. O diagnóstico de causa e de área de influência é da empresa; acompanhar com os órgãos de saúde e meio ambiente, sobretudo para as comunidades indígenas.'),
 ('El Niño','CEMADEN: Niño 3.4 em +2,4 °C (30/11), categoria muito forte, pico em NDJ [C, p. 21].','INPE/INMET: prognóstico DJF com tercil inferior no norte amazônico [I, p. 12].','Convergência','O enfraquecimento previsto para 2027 não reduz o impacto no trimestre da recarga.'),
 ('Datas de corte','ONS e CENSIPAM: dados até 02/12; algumas estações em 04/12.','CEMADEN: chuva até 03/12, níveis até 30/11; SGB: chuva até 02/12; INPE: parcial até 03/12.','Cortes distintos','As datas de cada instituição foram preservadas. Valores com datas diferentes não são observações simultâneas.'),
]

FOLLOW = [
 ('SGB / CENSIPAM','Atualizar semanalmente os prognósticos de cota mínima para Boa Vista, Caracaraí e Manaus, e comparar com o observado.'),
 ('ANA / Defesa Civil','Acompanhar a aplicação da Res. ANA nº 311/2026 (Tacutu e Maú) e a declaração de escassez nos rios Purus, Acre, Iaco e Juruá citada pelo CEMADEN, com reflexos no abastecimento de Boa Vista e do Acre.'),
 ('ONS','Informar a política operativa de Balbina diante do volume em 30%, a evolução do replecionamento de Jirau até 21/12 e o retorno do Xingu à vazão mínima de 300 m³/s.'),
 ('INPE/INMET / CEMADEN','Confrontar a chuva prevista para o Negro (GEFS × BAM/multimodelo) com o observado nas próximas duas semanas.'),
 ('CENSIPAM','Acompanhar a expansão dos alertas de população atingida na calha Solimões–Amazonas e em Roraima.'),
 ('Norte Energia / órgãos ambientais e de saúde','Manter as campanhas semanais no Bacajá e no Xingu enquanto durar a estiagem, com divulgação de densidade de cianobactérias e cianotoxinas às comunidades da TI Trincheira Bacajá e da Volta Grande.'),
 ('Sala de Crise','Registrar a periodicidade das reuniões e os encaminhamentos formais do encerramento.'),
]

IND = [
 ('CEMADEN','Boa Vista (rio Branco)','Cota observada','14','cm','2026-11-30','Observação diária','observado','cemaden',7,'7% da MLT; abaixo da mínima de 2015 (28 cm) para a data'),
 ('CEMADEN','Rio Branco (rio Acre)','Cota observada','140','cm','2026-11-26','Observação diária','observado','cemaden',7,'32% da MLT'),
 ('CEMADEN','Rio Branco (Boa Vista)','TSI-12','-2,16','adimensional','2026-11','Até 12 meses','indice_diagnostico','cemaden',8,'Seca excepcional'),
 ('CEMADEN','Rio Negro (Manaus)','TSI-12','-1,82','adimensional','2026-11','Até 12 meses','indice_diagnostico','cemaden',8,'Seca extrema'),
 ('CEMADEN','Rio Juruá (Santos Dumont)','TSI-12','-3,30','adimensional','2026-11','Até 12 meses','indice_diagnostico','cemaden',8,'Seca excepcional'),
 ('CEMADEN','Rio Purus (Beruri)','TSI-12','-1,55','adimensional','2026-11','Até 12 meses','indice_diagnostico','cemaden',8,'Seca severa'),
 ('CEMADEN','UHE Tucuruí','TSI-12','-1,33','adimensional','2026-11','Até 12 meses','indice_diagnostico','cemaden',8,'Seca severa'),
 ('CEMADEN','Rio Branco (Boa Vista)','TSI até 6 meses','-2,67','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',9,'Seca excepcional; painel rotulado TSI-3'),
 ('CEMADEN','Rio Negro (Manaus)','TSI até 6 meses','-2,28','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',9,'Seca excepcional'),
 ('CEMADEN','Rio Solimões (Tabatinga)','TSI até 6 meses','-3,32','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',9,'Seca excepcional'),
 ('CEMADEN','Rio Purus (Beruri)','TSI até 6 meses','-2,38','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',9,'Seca excepcional; painel rotulado TSI-3'),
 ('CEMADEN','Rio Amazonas (Óbidos)','TSI até 6 meses','-2,64','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',9,'Seca excepcional'),
 ('CEMADEN','UHE Belo Monte','TSI até 6 meses','-2,19','adimensional','2026-11','Médio prazo','indice_diagnostico','cemaden',9,'Seca excepcional'),
 ('CEMADEN','Roraima','Área em seca grave','95','% do estado','2026-10','Monitor de Secas','impacto_citado','cemaden',5,'Compilação do CEMADEN'),
 ('CEMADEN','Amazonas','Municípios em emergência','52','municípios','2026-11','Defesa Civil/imprensa','impacto_citado','cemaden',5,'Mais de 165 mil famílias afetadas'),
 ('CEMADEN','Acre','Área em seca grave','86','% do estado','2026-10','Monitor de Secas','impacto_citado','cemaden',5,'Emergência reconhecida nos 22 municípios'),
 ('CEMADEN','Bacia do Solimões','Chuva prevista (GEFS, média)','142','mm','2026-12-04','14 dias (até 18/12)','previsao','cemaden',15,'Acima da climatologia'),
 ('CEMADEN','Bacia do rio Acre','Chuva prevista (GEFS, média)','105','mm','2026-12-04','14 dias (até 18/12)','previsao','cemaden',11,'Abaixo da climatologia no fim do período'),
 ('CEMADEN','Bacia do Negro','Chuva prevista (GEFS, média)','88','mm','2026-12-04','14 dias (até 18/12)','previsao','cemaden',13,'Ligeiramente acima da climatologia'),
 ('CEMADEN','Bacia do Madeira','Chuva prevista (GEFS, média)','86','mm','2026-12-04','14 dias (até 18/12)','previsao','cemaden',14,'Abaixo da climatologia'),
 ('CEMADEN','Bacia do Tapajós','Chuva prevista (GEFS, média)','90','mm','2026-12-04','14 dias (até 18/12)','previsao','cemaden',16,'Ligeiramente abaixo da climatologia'),
 ('CEMADEN','Bacia Araguaia–Tocantins','Chuva prevista (GEFS, média)','58','mm','2026-12-04','14 dias (até 18/12)','previsao','cemaden',12,'Abaixo da climatologia'),
 ('CEMADEN','Pacífico Equatorial (Niño 3.4)','Anomalia de TSM','2,4','°C','2026-11-30','Boletim NOAA','observado','cemaden',21,'El Niño muito forte'),
 ('CENSIPAM','Manaus (rio Negro)','Cota observada','1584','cm','2026-12-02','Telemetria','observado','censipam',17,'−20 cm em 15 dias; anomalia negativa extrema'),
 ('CENSIPAM','Tabatinga (rio Solimões)','Cota observada','360','cm','2026-12-02','Telemetria','observado','censipam',13,'−58 cm em 15 dias; anomalia severa'),
 ('CENSIPAM','Cruzeiro do Sul (rio Juruá)','Cota observada','657','cm','2026-12-04','Telemetria','observado','censipam',14,'+206 cm em 15 dias; normalidade'),
 ('CENSIPAM','Rio Branco (rio Acre)','Cota observada','232','cm','2026-12-02','Telemetria','observado','censipam',15,'+30 cm em 15 dias; anomalia extrema'),
 ('CENSIPAM','Cucuí (rio Negro)','Cota observada','1479','cm','2026-12-02','Telemetria','observado','censipam',16,'−4 cm em 15 dias; anomalia leve'),
 ('CENSIPAM','Porto Velho (rio Madeira)','Cota observada','423','cm','2026-12-04','Telemetria','observado','censipam',18,'+52 cm em 15 dias; anomalia severa'),
 ('CENSIPAM','Humaitá (rio Madeira)','Cota observada','1119','cm','2026-12-02','Telemetria','observado','censipam',19,'−9 cm em 15 dias; anomalia extrema'),
 ('CENSIPAM','Óbidos (rio Amazonas)','Cota observada','48','cm','2026-12-02','Telemetria','observado','censipam',20,'+2 cm em 15 dias; anomalia severa'),
 ('CENSIPAM','Itaituba (rio Tapajós)','Cota observada','257','cm','2026-12-02','Telemetria','observado','censipam',21,'+82 cm em 15 dias; normalidade'),
 ('CENSIPAM','Santarém (rio Tapajós)','Cota observada','117','cm','2026-12-02','Telemetria','observado','censipam',22,'+8 cm em 15 dias; anomalia leve'),
 ('CENSIPAM','Boa Sorte (rio Xingu)','Cota observada','442','cm','2026-12-02','Telemetria','observado','censipam',23,'+50 cm em 15 dias; normalidade'),
 ('CENSIPAM','Marabá (rio Tocantins)','Cota observada','342','cm','2026-12-02','Telemetria','observado','censipam',24,'+87 cm em 15 dias; normalidade'),
 ('SGB','Caracaraí (rio Branco, 14710000)','Cota prevista (SMAP)','57','cm','2026-12-18','Prognóstico de curto prazo','previsao','sgb',17,'Leitura aproximada do gráfico; modelo em teste'),
 ('SGB','Rio Negro (estação 14420000)','Cota prevista (R3)','555','cm','2026-12-18','Prognóstico de curto prazo','previsao','sgb',20,'Leitura aproximada; mediana histórica ~625 cm'),
 ('ONS','Subsistema Norte','Energia armazenada (EAR)','50','%','2026-12-02','Observado','observado','ons',5,'65% na 4ª reunião'),
 ('ONS','UHE Santo Antônio (Madeira)','Vazão natural de novembro','7421','m³/s','2026-11','Média mensal','observado','ons',7,'76% MLT, P21'),
 ('ONS','UHE Santo Antônio (Madeira)','Vazão natural média de dezembro — cenário inferior','10095','m³/s','2026-12','Cenário SMAP/ONS + ECMWF','cenario','ons',7,'63% MLT'),
 ('ONS','UHE Jirau','Previsão de cota máxima (90,0 m)','21/12/2026','data','2026-12-21','Replecionamento a 20 cm/dia','cenario','ons',8,'Retomado em 04/12'),
 ('ONS','Pimental (Xingu)','Vazão natural de novembro','1129','m³/s','2026-11','Média mensal','observado','ons',11,'60% MLT, P9'),
 ('ONS','Pimental (Xingu)','Vazão natural média de dezembro — cenário inferior','1630','m³/s','2026-12','Cenário SMAP/ONS + ECMWF','cenario','ons',11,'42% MLT'),
 ('ONS','Xingu — TVR','Hidrograma B — janeiro de 2027','1100','m³/s','2027-01','FSARH 11546/2026','restricao','ons',11,'Fev 1.600; mar 4.000; abr 8.000 m³/s'),
 ('ONS','UHE Ferreira Gomes (Araguari)','Vazão natural de novembro','64','m³/s','2026-11','Média mensal','observado','ons',13,'32% MLT, P4'),
 ('ONS','UHE Ferreira Gomes (Araguari)','Vazão natural média de dezembro — cenário inferior','49','m³/s','2026-12','Cenário','cenario','ons',13,'20% MLT'),
 ('ONS','UHE São Manoel (Teles Pires)','Vazão natural de novembro','1044','m³/s','2026-11','Média mensal','observado','ons',15,'73% MLT, P10'),
 ('ONS','UHE São Manoel (Teles Pires)','Vazão natural média de dezembro — cenário inferior','1326','m³/s','2026-12','Cenário','cenario','ons',15,'58% MLT'),
 ('ONS','UHE Balbina (Uatumã)','Vazão natural de novembro','106','m³/s','2026-11','Média mensal','observado','ons',17,'44% MLT, P5'),
 ('ONS','UHE Balbina (Uatumã)','Vazão natural média de dezembro — cenário inferior','123','m³/s','2026-12','Cenário','cenario','ons',17,'40% MLT'),
 ('ONS','UHE Balbina','Volume útil','30','% VU','2026-12-02','Dados consolidados','observado','ons',18,'~55% na 4ª reunião'),
 ('ONS','UHE Balbina','Defluência','1183','m³/s','2026-12-02','Último registro','observado','ons',18,''),
 ('ONS','UHE Balbina','Afluência','116','m³/s','2026-12-02','Último registro','observado','ons',18,''),
 ('Norte Energia','Rio Bacajá','Vazão mínima de outubro','3,6','m³/s','2026-10','Mínima mensal','observado','norte',6,'Mínima histórica do mês: 5,5 m³/s (−35%)'),
 ('Norte Energia','Rio Bacajá','Temperatura da água','31,7–33,1','°C','2026-10-29','Pontos amostrados','observado','norte',6,''),
 ('Norte Energia','Rio Bacajá','Extensão monitorada com floração','40','km da foz','2026-12','Monitoramento oficial','observado','norte',2,'Relatos indígenas a mais de 200 km da foz'),
 ('Norte Energia','Rio Bacajá','Densidade de cianobactérias','< 20.000','células/mL','2026-10/2026-12','Campanhas semanais','observado','norte',8,'Cianotoxinas abaixo do VMP, segundo a empresa'),
 ('Norte Energia','Rio Bacajá','Duração da floração','7 a 12','dias','2026-10/2026-12','Dissipação','observado','norte',8,'Sem sinal da pluma 5 km a jusante da foz no Xingu'),
 ('Norte Energia','Bacia do Bacajá','Área de drenagem','61.000','km²','—','Característica','cadastro','norte',5,'82% formação florestal; 15% pastagem'),
]

def render():
    (W/'assets').mkdir(exist_ok=True)
    for key, _, _, figs in SECTIONS:
        if not figs: continue
        pdf = fitz.open(W/'fontes'/f'{key}.pdf')
        for p, _, _ in figs:
            page = pdf[p-1]; z = 1800/page.rect.width
            page.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False).save(W/'assets'/f'{key}_{p:02d}.png')

def build():
    from PIL import Image
    used = {f'assets/{k}_{p:02d}.png' for k,_,_,figs in SECTIONS for p,_,_ in figs}
    for p in (W/'assets').glob('*.png'):
        if f'assets/{p.name}' not in used: p.unlink()
    SIZES = {f'assets/{p.name}': Image.open(p).size for p in (W/'assets').glob('*.png')}
    meta = {}
    for k,(lab,fn) in SOURCES.items():
        if k in NOT_HOSTED:
            meta[k] = {'institution': lab, 'filename': fn, 'sha256': None, 'pages': NOT_HOSTED[k], 'hosted': False, 'note': 'Aviso de informação restrita na apresentação; não hospedada nem reproduzida.'}
            continue
        b = (W/'fontes'/f'{k}.pdf').read_bytes()
        meta[k] = {'institution': lab, 'filename': fn, 'sha256': hashlib.sha256(b).hexdigest(), 'pages': len(fitz.open(W/'fontes'/f'{k}.pdf')), 'bytes': len(b)}
    n = 0; secs = []
    for i,(key,title,paras,figs) in enumerate(SECTIONS,1):
        fl = []
        for p,t,c in figs:
            n += 1; src = f'assets/{key}_{p:02d}.png'
            fl.append(f'<figure id="fig-{n:02d}"><a class="image-link" href="{src}" data-zoom="{src}" aria-label="Ampliar {e(t)}"><img src="{src}" alt="{e(t)} — {meta[key]["institution"]}; página {p}" width="{SIZES[src][0]}" height="{SIZES[src][1]}" loading="lazy"></a><figcaption><strong>Figura {n:02d} · {e(t)}</strong>{e(c)}<span class="figsource">Fonte: {meta[key]["institution"]}, apresentação de {DATE_BR}, página {p}. Reprodução da página original.</span><span class="figlinks"><a href="{src}" data-zoom="{src}">Ampliar figura</a><a href="fontes/{key}.pdf#page={p}" target="_blank" rel="noopener">Ver página na apresentação original</a></span></figcaption></figure>')
        secs.append(f'<section class="chapter" id="{key}"><div class="section-tag">Vertical {i:02d} · {f"{len(figs)} figuras originais" if figs else "resumo em texto"}</div><h2>{e(title)}</h2>{"".join("<p>"+e(x)+"</p>" for x in paras)}{f'<h3>Evidências gráficas da instituição</h3><div class="gallery">{"".join(fl)}</div>' if figs else '<p class="note small">A apresentação traz aviso de informação restrita aos participantes. Por isso, esta NT não reproduz páginas nem hospeda o arquivo; o resumo acima registra o que foi exposto na reunião transmitida publicamente.</p>'}<a class="backtop" href="#topo">Voltar ao início ↑</a></section>')
    final = STATUS == 'final'
    state = 'NT final da reunião · reunião encerrada' if final else 'Versão preliminar · reunião em andamento'
    status_note = ('NT final da reunião — versão '+VERSION+'. ' if final else 'Versão preliminar publicada durante a reunião, a partir das seis apresentações (INPE/INMET, CEMADEN, SGB, CENSIPAM, ONS e Norte Energia). ') + PENDING + ' O quadro de acompanhamento traz recomendações analíticas, não deliberações. Sujeita à revisão da equipe.'
    credit = '<div aria-label="Supervisão técnica e suporte de IA" class="supervision-credit"><p class="credit-name">Supervisionado por <strong>José Aguiar de Lima Jr.</strong></p><p>Especialista em Geoprocessamento<br/>Gabinete da Superintendência de Operações e Eventos Críticos — SOE/ANA</p><p class="credit-ai">Elaboração com suporte de inteligência artificial (IA).</p></div>'
    pdfname = 'NT_Regiao_Norte_1a_Sala_Crise_04-12-2026.pdf'
    pdfbtn = f'<a class="button primary" download="{pdfname}" href="documentos/{pdfname}">Baixar NT completa · PDF</a>' if (W/'documentos'/pdfname).exists() else ''
    buttons = f'<div aria-label="Acesso à Nota Técnica e aos indicadores" class="header-links buttons nt-actions" data-nt-actions-version="1.0" role="group">{pdfbtn}<a class="button{"" if pdfbtn else " primary"}" href="#executivo">Ler NT integral</a><a class="button" download="indicadores.csv" href="indicadores.csv">Baixar indicadores · CSV</a></div><div class="nt-secondary-actions screen-only"><button class="nt-print-button" onclick="window.print()" type="button">Imprimir / salvar PDF</button></div>'
    cross = ''.join(f'<tr><td><strong>{e(t)}</strong></td><td>{e(a)}</td><td>{e(b)}</td><td class="small"><strong>{e(k)}</strong></td><td>{e(l)}</td></tr>' for t,a,b,k,l in CROSS)
    follow = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>Recomendação de acompanhamento; não deliberação formal registrada.</td></tr>' for a,b in FOLLOW)
    srcs = ''.join((f'<li><strong>{e(m["institution"])}</strong> — {m["pages"]} páginas. <a href="fontes/{k}.pdf" target="_blank" rel="noopener">Abrir apresentação integral</a> <span class="small">· SHA-256 {m["sha256"][:16]}…</span></li>' if m.get('sha256') else f'<li><strong>{e(m["institution"])}</strong> — {m["pages"]} páginas. Não hospedada: {e(m["note"])}</li>') for k,m in meta.items())
    tipos = {'observado':'Observado','previsao':'Previsão','cenario':'Cenário','indice_diagnostico':'Índice','restricao':'Restrição','cadastro':'Cadastro','impacto_citado':'Impacto citado','historico':'Histórico'}
    def tbl(head, rows):
        return '<div class="tablewrap"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
    lk = lambda k,p: (f'{INI[k]}, p. {p}' if k in NOT_HOSTED else f'<a href="fontes/{k}.pdf#page={p}" target="_blank" rel="noopener">{INI[k]}, p. {p}</a>')
    rows = ''.join(f'<tr><td>{e(r[0])}</td><td>{e(r[1])}</td><td>{e(r[2])}</td><td><strong>{e(r[3])}</strong></td><td>{e(r[4])}</td><td>{e(r[5])}</td><td>{tipos.get(r[7],r[7])}</td><td>{lk(r[8],r[9])}</td><td class="small">{e(r[10])}</td></tr>' for r in IND)
    comp = tbl(['Indicador','4ª · 23/10','1ª Sala de Crise · 04/12','Leitura'],[
      ['Boa Vista · cota','66 cm (22/10)','<strong>14 cm</strong> (30/11; 7% MLT)','Queda de 52 cm; abaixo da mínima de 2015 para a data'],
      ['TSI-12 · Boa Vista / Manaus','−1,41 / −1,35 (severa)','<strong>−2,16 / −1,82</strong>','Branco passa a excepcional; Negro a extrema'],
      ['Balbina · volume útil','~55%','<strong>30%</strong> (02/12)','Queda de ~25 p.p.; defluência ≫ afluência'],
      ['Subsistema Norte · EAR','65%','<strong>50%</strong> (02/12)','Queda de 15 p.p.'],
      ['Madeira · vazão natural (Santo Antônio)','6.387 m³/s (set; 121% MLT)','<strong>7.421 m³/s</strong> (nov; 76% MLT)','Passou para abaixo da MLT'],
      ['Xingu · vazão natural (Pimental)','807 m³/s (set; 76% MLT)','<strong>1.129 m³/s</strong> (nov; 60% MLT)','Déficit relativo maior'],
      ['Araguari · vazão natural (Ferreira Gomes)','247 m³/s (set; 54% MLT)','<strong>64 m³/s</strong> (nov; 32% MLT)','P4 da série'],
      ['Uatumã · vazão natural (Balbina)','165 m³/s (set; 53% MLT)','<strong>106 m³/s</strong> (nov; 44% MLT)','P5 da série'],
      ['Status institucional','Reunião de Avaliação','Sala de Crise instalada pela ANA','Res. ANA nº 311/2026 (Tacutu e Maú) em vigor']])
    a1 = tbl(['Bacia','~3 dias','~7 dias','~11 dias','14 dias (18/12)','Em relação à climatologia','Fonte'],[
      ['Solimões','45','79','106','<strong>142</strong>','Acima',lk('cemaden',15)],
      ['Acre','34','57','76','<strong>105</strong>','Próximo/abaixo',lk('cemaden',11)],
      ['Negro','24','54','69','<strong>88</strong>','Ligeiramente acima',lk('cemaden',13)],
      ['Tapajós','25','55','69','<strong>90</strong>','Ligeiramente abaixo',lk('cemaden',16)],
      ['Madeira','17','40','60','<strong>86</strong>','Abaixo',lk('cemaden',14)],
      ['Araguaia–Tocantins','13','27','42','<strong>58</strong>','Abaixo',lk('cemaden',12)]])
    a2 = tbl(['Estação','Cota','Data','Variação em 15 dias','Condição (CENSIPAM)','Fonte'],[[r[1],r[3]+' cm',r[5][8:10]+'/'+r[5][5:7],e(r[10].split(';')[0]),e(r[10].split('; ')[-1]),lk(r[8],r[9])] for r in IND if r[0]=='CENSIPAM'])
    a3 = tbl(['Recorte','TSI-12','TSI até 6 meses','Classe (nov/2026)','Fonte'],[
      ['Rio Branco (Boa Vista)','−2,16','−2,67','Excepcional',lk('cemaden',8)+'; '+lk('cemaden',9)],
      ['Rio Negro (Manaus)','−1,82','−2,28','Extrema (12 m) · excepcional (6 m)',lk('cemaden',8)],
      ['Rio Juruá (Santos Dumont)','−3,30','—','Excepcional',lk('cemaden',8)],
      ['Rio Purus (Beruri)','−1,55','−2,38','Severa (12 m) · excepcional (6 m)',lk('cemaden',8)],
      ['Rio Solimões (Tabatinga)','—','−3,32','Excepcional',lk('cemaden',9)],
      ['Rio Amazonas (Óbidos)','—','−2,64','Excepcional',lk('cemaden',9)],
      ['UHE Belo Monte','—','−2,19','Excepcional',lk('cemaden',9)],
      ['UHE Tucuruí','−1,33','—','Severa',lk('cemaden',8)]])
    a4 = tbl(['Sistema','Vazão natural nov/2026','Cenário inferior dez/2026','Fonte'],[
      ['Madeira / Santo Antônio','7.421 m³/s (76% MLT, P21)','10.095 m³/s (63% MLT)',lk('ons',7)],
      ['Xingu / Pimental','1.129 m³/s (60% MLT, P9)','1.630 m³/s (42% MLT)',lk('ons',11)],
      ['Teles Pires / São Manoel','1.044 m³/s (73% MLT, P10)','1.326 m³/s (58% MLT)',lk('ons',15)],
      ['Uatumã / Balbina','106 m³/s (44% MLT, P5)','123 m³/s (40% MLT)',lk('ons',17)],
      ['Araguari / Ferreira Gomes','64 m³/s (32% MLT, P4)','49 m³/s (20% MLT)',lk('ons',13)]])
    a5 = tbl(['Variável','Valor','Natureza','Fonte / ressalva'],[
      ['Roraima — área em seca grave','95%','Impacto citado (out/2026)',lk('cemaden',5)+'. Monitor de Secas, conforme compilação do CEMADEN.'],
      ['Amazonas — municípios em emergência','52 (mais de 165 mil famílias)','Impacto citado',lk('cemaden',5)+'. Defesa Civil/imprensa.'],
      ['Acre — área em seca grave','86%','Impacto citado (out/2026)',lk('cemaden',5)+'. Emergência reconhecida nos 22 municípios.'],
      ['Escassez hídrica — Purus, Acre, Iaco e Juruá','até 28/02/2027','Citação jornalística reproduzida',lk('cemaden',6)+'. Conferir o ato da ANA correspondente.']])
    anexo = f'<section class="chapter" id="anexo-i"><div class="section-tag">Anexo</div><h2>ANEXO I — Resumo para o Relatório Anual / Reunião em números</h2><p>Quadro de consulta por variável, período e fonte. Observações, índices, previsões, cenários e impactos citados permanecem separados. Referências: I = INPE/INMET, C = CEMADEN, S = SGB, P = CENSIPAM, O = ONS, N = Norte Energia, com a página da apresentação. A base completa ({len(IND)} registros) está no <a href="indicadores.csv" download>CSV de indicadores</a>.</p><h3>I.1 Chuva prevista — GEFS, rodada de 04/12 (mm, média de área)</h3>{a1}<p class="small">Valores intermediários lidos dos rótulos dos gráficos (datas aproximadas de 07, 11 e 15/12).</p><h3>I.2 Níveis das estações — CENSIPAM/SipamHidro</h3>{a2}<h3>I.3 Índice TSI — novembro de 2026</h3>{a3}<h3>I.4 ONS — vazões naturais</h3>{a4}<h3>I.5 Impactos citados</h3>{a5}<h3>I.6 Base completa</h3><div class="tablewrap"><table><thead><tr><th>Instituição</th><th>Local</th><th>Indicador</th><th>Valor</th><th>Unidade</th><th>Data</th><th>Tipo</th><th>Fonte</th><th>Observação</th></tr></thead><tbody>{rows}</tbody></table></div><p><a href="#topo">Voltar ao início ↑</a></p></section>'
    NAVL = {'inmet':'INPE/INMET','cemaden':'CEMADEN','sgb':'SGB','censipam':'CENSIPAM','ons':'ONS','norte':'Norte Energia'}
    nav = ''.join(f'<a href="#{k}">{NAVL[k]}</a>' for k,_,_,_ in SECTIONS)
    doc = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="1ª Reunião da Sala de Crise da Região Norte, 04/12/2026: Nota Técnica web com INPE/INMET, CEMADEN, SGB, CENSIPAM, ONS e Norte Energia."><title>Região Norte · 1ª Sala de Crise · Nota Técnica</title>{STYLES}<style>header a.back{{display:inline-block;border:0;padding:0;margin:0 0 18px;font:600 14px system-ui;color:#cce9ed;text-decoration:underline;text-underline-offset:3px;background:none}}header a.back:hover{{color:#fff}}@media print{{header a.back{{display:none}}}}</style></head><body id="topo"><header><a class="back" href="../../salas/#regiao-norte">← Sumário geral — Salas SOE</a><div class="eyebrow">SOE/ANA · Gabinete | Acompanhamento técnico</div><h1>1ª Reunião da Sala de Crise da Região Norte</h1><p class="lead"><strong>Seca extrema a excepcional no eixo Branco–Negro–Solimões, sem sinal de recarga em dezembro</strong></p><p>4 de dezembro de 2026 · {state}</p><p class="hero-meta">{len(SECTIONS)} verticais · {n} figuras originais · Edição web {VERSION}</p>{credit}{buttons}</header><nav aria-label="Navegação da Nota Técnica"><a href="#executivo">Síntese</a>{nav}<a href="#cruzamentos">Cruzamentos</a><a href="#encaminhamentos">Acompanhamento</a><a href="#fontes">Fontes</a><a href="#anexo-i">Anexo I</a></nav><main>
<section class="chapter" id="executivo"><div class="section-tag">Leitura executiva</div><h2>A seca se aprofundou desde a 4ª reunião, e a chuva prevista não reverte o quadro</h2><p>Esta é a primeira reunião com a denominação de Sala de Crise, em continuidade às Reuniões de Avaliação das Condições Hidrometeorológicas da Região Norte (a 4ª ocorreu em 23/10/2026). Desde então, o quadro piorou no eixo Branco–Negro–Solimões. Boa Vista chegou a 14 cm (7% da MLT), abaixo da mínima de 2015 para a data, e o rio Branco passou para seca excepcional no TSI-12. Manaus está em 1.584 cm, com a recessão quase interrompida, mas sem início da enchente. Os índices de até 6 meses colocam Negro, Solimões, Purus, Amazonas e Belo Monte em seca excepcional.</p><p>A chuva voltou ao oeste (Solimões, Juruá e Acre), onde os rios já sobem, e o Tapajós mostra recuperação inicial. No leste e no norte da bacia, porém, as previsões de duas semanas, de 3–4 semanas e do trimestre dezembro–fevereiro convergem para chuva abaixo da normal, sob El Niño muito forte. No setor elétrico, a EAR do subsistema Norte caiu para 50% e Balbina para 30% do volume útil, com defluência muito acima da afluência. A Norte Energia relatou a primeira floração de cianobactérias no rio Bacajá, afluente do Xingu na Volta Grande, associada à vazão mínima histórica, à água quente e ao aporte de nutrientes.</p><div class="metrics"><div class="metric"><span>Boa Vista · cota</span><b>14 cm</b><small>CEMADEN · 30/11 · 7% MLT</small></div><div class="metric"><span>Manaus · cota</span><b>1.584 cm</b><small>CENSIPAM · 02/12 · anomalia extrema</small></div><div class="metric"><span>Balbina · volume útil</span><b>30%</b><small>ONS · 02/12 · ~55% na 4ª</small></div><div class="metric"><span>Subsistema Norte · EAR</span><b>50%</b><small>ONS · 02/12 · 65% na 4ª</small></div></div><div class="note{"" if final else " warning"}"><strong>Escopo e registro.</strong> {e(status_note)}</div><h3>Comparação com a 4ª reunião (23/10/2026)</h3>{comp}<p class="small">Valores da 4ª conforme a <a href="../4a-2026-10-23/index.html">NT de 23/10/2026</a>. Datas de referência distintas entre instituições foram preservadas.</p></section>
{"".join(secs)}
<section class="chapter" id="cruzamentos"><div class="section-tag">Integração entre instituições</div><h2>Cruzamentos técnicos e consequências operacionais</h2><p>Convergência: todas as instituições identificam déficit de chuva recente no norte e no leste da região, e os produtos sazonais apontam chuva abaixo da normal no trimestre da recarga. O rio Branco é o ponto mais crítico em todas as fontes.</p><p>Divergência aparente: no oeste (Acre, Juruá) e no Madeira, os níveis já sobem, enquanto os índices integrados (TSI) seguem em seca severa a excepcional. Uma coisa não invalida a outra: o índice acumula meses de déficit, e a subida recente parte de níveis muito baixos.</p><p>Tensão operacional: Balbina perdeu cerca de 25 pontos percentuais de volume útil desde a 4ª reunião, com cenário inferior de afluência de dezembro em 40% da MLT. Em Jirau, o replecionamento até 90,0 m em 21/12 depende da afluência do Madeira, cujo cenário inferior de dezembro é de 63% da MLT.</p><h3>Confronto de dados entre instituições</h3><p>Referências: I = INPE/INMET, C = CEMADEN, S = SGB, P = CENSIPAM, O = ONS, N = Norte Energia, com a página da apresentação.</p><div class="tablewrap"><table><thead><tr><th>Tema</th><th>Dado A</th><th>Dado B</th><th>Tipo</th><th>Leitura</th></tr></thead><tbody>{cross}</tbody></table></div></section>
<section class="chapter" id="encaminhamentos"><div class="section-tag">Acompanhamento</div><h2>Quadro de acompanhamento</h2><div class="tablewrap"><table><thead><tr><th>Referência</th><th>Acompanhamento proposto</th><th>Status</th></tr></thead><tbody>{follow}</tbody></table></div></section>
<section class="chapter" id="fontes"><div class="section-tag">Documentação e rastreabilidade</div><h2>Fontes e apresentações integrais</h2><p>As figuras reproduzem páginas das apresentações recebidas para a reunião de {DATE_BR}. As cópias abaixo são os arquivos usados nesta edição, identificados por SHA-256 no <a href="manifesto.json">manifesto</a>. Cortes de observação e previsão são os de cada instituição. {PENDING}</p><ul class="source-list">{srcs}</ul><h3>Registro da reunião e referências</h3><ul class="source-list"><li><strong>Apresentações das reuniões (ANA)</strong> — <a href="https://www.gov.br/ana/pt-br/assuntos/monitoramento-e-eventos-criticos/eventos-criticos/apresentacoes-das-reunioes/apresentacoes-das-reunioes" target="_blank" rel="noopener">gov.br/ana · apresentações das reuniões</a></li><li><strong>Transmissão e gravação (YouTube da ANA)</strong> — <a href="https://youtube.com/live/KatwHzdVIBA?feature=share" target="_blank" rel="noopener">youtube.com/live/KatwHzdVIBA</a></li><li><strong>Boletins diários da Sala de Situação</strong> — <a href="https://www.gov.br/ana/pt-br/sala-de-situacao/todos-os-boletins-diarios" target="_blank" rel="noopener">gov.br/ana · todos os boletins diários</a></li><li><strong>Painel El Niño — boletim mensal</strong> — <a href="https://www.gov.br/ana/pt-br/sala-de-situacao/painel-el-nino/el-nino-boletim-mensal" target="_blank" rel="noopener">gov.br/ana · Painel El Niño</a></li></ul><p><a href="#anexo-i">Anexo I — Reunião em números ({len(IND)} registros)</a> · <a href="indicadores.csv" download>Indicadores · CSV</a> · <a href="https://www.gov.br/ana/pt-br/assuntos/monitoramento-e-eventos-criticos/eventos-criticos/apresentacoes-das-reunioes/apresentacoes-das-reunioes" target="_blank" rel="noopener">Apresentações das reuniões — ANA</a></p></section>
{anexo}
</main><footer>{credit}<p>4 de dezembro de 2026 · 1ª Reunião da Sala de Crise da Região Norte · Edição web {VERSION}.<br/>Repositório pessoal de protótipos. Esta publicação não substitui ato administrativo, ata ou manifestação institucional formal.</p><p><a href="../../salas/#regiao-norte">← Sumário geral — Salas SOE (Região Norte)</a> · <a href="#topo">Voltar ao início</a></p></footer><dialog id="zoom" aria-label="Figura ampliada"><button type="button">Fechar ×</button><img alt="Figura ampliada"><p id="zoom-caption"></p></dialog><script>{SCRIPT}</script></body></html>'''
    (W/'index.html').write_text(doc, encoding='utf-8')
    with open(W/'indicadores.csv','w',encoding='utf-8-sig',newline='') as f:
        wr = csv.writer(f, delimiter=';'); wr.writerow(['instituicao','local','indicador','valor','unidade','data_referencia','periodo','tipo','pagina_fonte','fonte_url','observacoes'])
        for r in IND: wr.writerow([*r[:8], r[9], ('' if r[8] in NOT_HOSTED else f'{BASEURL}fontes/{r[8]}.pdf#page={r[9]}'), r[10]])
    (W/'manifesto.json').write_text(json.dumps({'publication_version':VERSION,'version':VERSION,'date':'2026-12-04',
      'status':('NT final da reunião' if final else 'Versão preliminar · reunião em andamento'),
      'catalog_description':f'Primeira reunião como Sala de Crise. INPE/INMET, CEMADEN, SGB, CENSIPAM, ONS e Norte Energia: Boa Vista em 14 cm (7% MLT), rio Branco em seca excepcional, Manaus em anomalia extrema, Balbina em 30%, EAR Norte em 50% e floração de cianobactérias no rio Bacajá. {n} figuras originais, {len(CROSS)} cruzamentos e {len(IND)} registros no Anexo I.',
      'meeting':'2026-12-04 / 1ª Sala de Crise Região Norte','generated_at_utc':datetime.now(timezone.utc).isoformat(),
      'figure_count':n,'indicator_rows':len(IND),'sources':meta,'missing_sources':[],'not_hosted_sources':list(NOT_HOSTED)},ensure_ascii=False,indent=2),encoding='utf-8')
    print('ok', n, 'figs', len(IND), 'ind')

if __name__ == '__main__':
    render(); build()
