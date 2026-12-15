#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os

HTML_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Defensa_10min_CartonVivo_Osorno.html")

SLIDES_JS = r"""[
  {n:1,sec:20,titulo:"1. Portada y Encuadre del Proyecto",chips:["Horizonte 10 años","SNI 2026 (TSD 5,5%)","Osorno"],guion:"Buenos días profesora y comisión. Presentamos la evaluación privada y social del proyecto Cartón Vivo Osorno, que valoriza cartón corrugado comercial del eje Eleuterio Ramírez para fabricar material didáctico escolar y kits cognitivos para personas mayores en un horizonte de 10 años bajo normativa SNI 2026.",simple:"Arranca seguro: qué residuo rescatamos, en qué lo transformamos y dónde."},
  {n:2,sec:40,titulo:"2. Problema Central y Árbol de Problemas",chips:["6 locales E. Ramírez","50 kg/día = 15 t/año","Curaco $48.000/t"],guion:"Siguiendo CEPAL N° 39, el problema se formula estrictamente desde el residuo: el bajo aprovechamiento local y alta disposición en vertedero del cartón corrugado comercial en el centro de Osorno. En seis locales catastrados de calle Eleuterio Ramírez se sacan 50 kilos diarios que el camión municipal mezcla entre las 06:00 y 07:00 AM hacia el Vertedero de Curaco, costándole al municipio $48.000 c/IVA por tonelada.",simple:"El problema NO es 'faltan juegos', sino que se entierra fibra limpia valiosa."},
  {n:3,sec:40,titulo:"3. Árbol de Objetivos y Alternativa C",chips:["Medios M1 + M2 + M3","Alt. C seleccionada","Piloto 3a + ULagos A4–10"],guion:"Al invertir el árbol surgen tres medios directos: retiro selectivo matutino (M1), capacidad industrial local con diseño continuo (M2) y canales diversificados con trazabilidad Ley REP (M3). Elegimos la Alternativa C de manufactura local integrada porque retiene más valor y empleo que el acopio simple o talleres manuales, con fase piloto de 3 años y expansión a pedido con la ULagos desde el año 4.",simple:"M1 + M2 + M3 justifican manufactura industrial en vez de solo enfardar cartón."},
  {n:4,sec:45,titulo:"4. Balance de Masa (70%/30%) y Rahue Bajo",chips:["70% útil = 10,50 t","30% REP = 4,50 t","Excedente ~640 t/año","Uso 2,34%"],guion:"De las 15 toneladas recolectadas en Año 1 descartamos 12% por humedad o grapas y 18% por retazo geométrico, incorporando 10,5 toneladas útiles (70%) y entregando las 4,5 toneladas restantes (30%) a un gestor autorizado Ley REP. Ante ausencia de contacto presencial en Rahue Bajo, adoptamos una estimación conservadora comunal (~180 t/año acopiadas y ~640 t/año de excedente a Curaco), donde el taller usa solo 2,34% del excedente y crece al 3% anual.",simple:"12% humedad + 18% retazo = 30% reciclado con certificado REP."},
  {n:5,sec:50,titulo:"5. Matriz de Impactos del Residuo (Leopold M / I)",chips:["11 factores × 5 activ.","+19 vs. -10 sin proy.","Mejora +29 pts","Mitigación Ley 16.744"],guion:"Construimos una matriz Leopold simplificada de 11 factores por 5 actividades con incidencia +1, 0 y -1 y magnitud de 1 a 3 según alcance y reversibilidad. De 55 interacciones, 22 son positivas, 17 negativas y 16 neutras: balance neto +19 frente a -10 sin proyecto (+29 puntos de mejora). Ganan empleo (+8), educación (+8) y Curaco (+7); los negativos en salud laboral (-8), aire local (-4) y ruido (-4) se mitigan con EPP Ley 16.744, aspiración de polvo y tintas EN-71.",simple:"Menciona +19 vs -10, qué gana más y cómo mitigamos los negativos."},
  {n:6,sec:45,titulo:"6. Mercado, Productos y Canales Diversificados",chips:["3.000 Sets ($17.500)","1.500 Kits ($20.500)","45% Priv / 30% Púb / 25% Retail","EN-71 / D.S. 114"],guion:"Las 10,5 toneladas útiles fabrican 4.500 productos anuales (15 diarios): 3.000 Sets Escolares 'Armando Osorno' a $17.500 c/IVA y 1.500 Kits Adulto Mayor 'Memoria Activa' a $20.500 c/IVA, entre 20% y 30% más baratos que madera y certificados bajo D.S. 114 y EN-71. Para no depender de una sola licitación estatal, repartimos la línea escolar en 45% colegios privados, 30% Mercado Público y 25% retail y familias.",simple:"Diversificamos canales para no quebrar si se pierde una licitación municipal."},
  {n:7,sec:45,titulo:"7. Localización, Croquis 140 m² y Flujo con Tiempos",chips:["Ovejería 3,2 km (10 min)","140 m² = 20 × 7 m","Arriendo $450k exento","50 kg/día -> 15 u/día"],guion:"El taller opera en un galpón de 140 m² (20 × 7 m) en el Sector Industrial de Ovejería (-40,5948° S; -73,1398° O), a 3,2 km del eje generador. Ahorra más de la mitad en arriendo ($450 mil exento vs. >$950 mil en el centro), tiene uso industrial y energía trifásica. El retiro toma 45 minutos (05:30–06:15) y procesar 50 kg diarios en 15 productos cubre cómodamente la jornada.",simple:"Las 6 zonas (35+40+25+20+10+10) suman exactamente 140 m²."},
  {n:8,sec:45,titulo:"8. Inversiones, Calidad y Dotación Legal SNI 2026",chips:["CAPEX $16,5M c/IVA","Diseño $250k/mes","5 trab. ($553.553 + 6,5%)","Planilla $43,3M / $40,8M soc"],guion:"La inversión inicial es modular: $16,5 millones c/IVA ($13,87 millones netos) en troqueladora de 1200 mm, guillotina, matrices, serigrafía al agua y habilitación SEC/SEREMI, más reinversión en Año 5. Destinamos $250 mil mensuales a diseño pedagógico/gráfico y matrices. Los 5 trabajadores respetan el sueldo mínimo ($553.553) más 6,5% de leyes sociales ($43,29 millones empresa -> $40,81 millones sociales).",simple:"Cumplimos sueldo mínimo actualizado, leyes sociales y diseño industrial."},
  {n:9,sec:60,titulo:"9. Privado vs. Social SNI 2026, Externalidad GEI y VAE/CAE",chips:["CT $8,90M (50d)","VAN Priv $30,39M (30,84%)","GEI +$3,22M VP ($71.801/t)","VANS $102,21M (51,25%)","VAE $13,56M | CAE $66,03M"],guion:"Con $8,9 millones de capital de trabajo (50 días), el flujo privado al 12% entrega un VAN de $30,39 millones, TIR de 30,84% y payback de 3,75 años. En evaluación social al 5,5%, eliminamos impuestos y arancel del 6% en equipos importados, ajustamos salarios, sumamos ahorro en Curaco sobre 70% útil y la externalidad GEI (0,5 tCO2e/t a $71.801/t = +$3,22 millones VP). Así el VANS llega a $102,21 millones (TIRS 51,25%), con VAE de $13,56 millones/año y CAE de costos de $66,03 millones/año.",simple:"Lámina estrella (60 seg): Privado $30,4M -> Social $102,2M + GEI $71.801/t + VAE y CAE."},
  {n:10,sec:40,titulo:"10. Sensibilidad y Variable Crítica",chips:["0% crec: VAN +$1,34M","+10% costos: VAN +$0,73M","-15% precio: VAN -$23,32M","VANS siempre positivo"],guion:"Si el proyecto no creciera nada en 10 años (0%) o subieran todos los costos un 10%, el VAN privado sigue positivo (+$1,34 y +$0,73 millones) y el VANS supera $40 millones. La variable crítica es el precio: una caída de 15% vuelve negativo el VAN privado (-$23,3 millones), confirmando que debemos defender margen por calidad y diseño.",simple:"Resistimos estancamiento y alza de costos; el riesgo real es bajar precios."},
  {n:11,sec:40,titulo:"11. Business Model Canvas y Operador Óptimo",chips:["SpA Empresa B / Fundación","4 tareas críticas","Dependencia <= 35%"],guion:"El operador óptimo es una SpA local de triple impacto (Empresa B) o fundación de economía circular articulada con la ULagos. Asume cuatro tareas: convenios matutinos y Ley REP, codiseño con especialistas desde el año 4, fondos CORFO o Sercotec y canales diversificados con tope de 35% por comprador.",simple:"Responde directo quién se apropia del negocio y qué gestiona."},
  {n:12,sec:40,titulo:"12. Matriz de Marco Lógico (MML)",chips:["FIN: sin ind./sup.","Propósito único: 15 t/año","C1–C4 medibles","Actividades = Presupuesto"],guion:"La Matriz de Marco Lógico deriva del árbol de objetivos cumpliendo las reglas de cátedra: en Fin no definimos indicadores ni supuestos; el Propósito único fija metas de eficacia (15 t/año), calidad (rechazo < 3% y satisfacción >= 90%) y eficiencia; los cuatro Componentes miden convenios, galpón, canales y certificados REP; y en Actividades registramos exclusivamente el presupuesto sin supuestos.",simple:"FIN sin indicadores ni supuestos; ACTIVIDADES solo presupuesto sin supuestos."},
  {n:13,sec:50,titulo:"13. Propuesta Metodológica VET (Beneficio Cognitivo)",chips:["Kit Memoria Activa","5 componentes VET","MVC Referéndum doble límite","n = 196 · Logit -α/β"],guion:"Como el flujo social no monetiza el bienestar cognitivo de personas mayores usuarias del Kit 'Memoria Activa', proponemos estimarlo vía Valor Económico Total (uso directo, indirecto por costo evitado de terapia/cuidado, opción, legado y existencia). Proponemos Valoración Contingente referéndum doble límite con piloto de 30 casos, muestra estratificada n = 196 (95% conf., 7% error), modelo Logit (-α/β) y 'cheap talk'. Por prudencia no se suma aún, dejando nuestro VANS como piso conservador.",simple:"Explica por qué MVC doble límite, por qué n=196 y por qué el VANS actual es piso."},
  {n:14,sec:40,titulo:"14. Recomendaciones (Público vs. Privado) y Cierre",chips:["Público R1–R4","Privado R5–R8","Viable Privado y Social"],guion:"Al actor público (Municipio, DAEM, CORFO/GORE, SEREMI) recomendamos habilitar la segregación matutina, premiar circularidad en Compra Ágil y cofinanciar el arranque. Al actor privado (operador, comercios, ULagos, gestor REP) recomendamos convenios de cartón seco, proteger el margen con diseño EN-71 y levantar el estudio VET. Cartón Vivo Osorno es técnica, financiera y socialmente viable. Muchas gracias.",simple:"Separa claramente qué hace el Estado (R1–R4) y qué hacen los privados (R5–R8)."}
]"""

QA_JS = r"""[
  {cat:"Finanzas y SNI 2026",q:"1. ¿Por qué el VANS ($102,21 MM) triplica al VAN Privado ($30,39 MM)?",a:"Por cuatro ajustes normativos SNI 2026: tasa social 5,5% vs 12%, eliminación de impuestos (transferencias) y arancel 6% en importados, precios sombra de mano de obra (0,97/0,95/0,91) y ahorro en Curaco + externalidad GEI ($71.801/t) solo sobre el 70% útil."},
  {cat:"Finanzas y SNI 2026",q:"2. ¿Cómo valoraron la externalidad GEI y qué tan sensible es?",a:"0,50 tCO2e/t sobre el 70% útil (60,19 tCO2e en 10 años) × Precio Social del Carbono SNI 2026 ($71.801/tCO2e) = $376.955 en Año 1 y +$3,22 MM en VP (5,5%). Incluso a 0,25 tCO2e/t el VANS supera $100,6 MM."},
  {cat:"Finanzas y SNI 2026",q:"3. ¿Diferencia entre VAE ($13,56M) y CAE ($66,03M)?",a:"VAE (VAN × FRC) anualiza el beneficio neto total ($5,38M/a privado y $13,56M/a social). CAE GIRS (VAC × FRC) anualiza solo los costos sociales netos ($497,68M VAC -> $66,03M/año) para comparar tecnologías de distinta vida útil."},
  {cat:"Finanzas y SNI 2026",q:"4. ¿Cómo ajustaron bienes importados y qué pasa con divisa 1,04?",a:"En troqueladora y serigrafía se retira el arancel de 6% y se aplica divisa 1,00 (ahorro social $508.958 en Año 0 y $104.646 en Año 5). Con divisa 1,04 el VANS apenas baja $374.862."},
  {cat:"Finanzas y SNI 2026",q:"5. ¿Por qué 50 días de Capital de Trabajo ($8,90 MM)?",a:"Promedia el cobro de los canales diversificados: 45–60d en Mercado Público (30%), 30d en colegios privados (45%) y contado–15d en retail/familias (25%). Se recupera íntegro en Año 10."},
  {cat:"Matriz de Impacto",q:"6. ¿Cómo se lee la Matriz de Impactos (+19 vs -10) y cómo mitigan negativos?",a:"11 factores × 5 actividades (I: +1,0,-1; M: 1–3 por alcance y reversibilidad). Mejora de +29 pts respecto a -10 sin proyecto. Negativos en salud laboral (-8), aire (-4) y ruido (-4) se mitigan con EPP Ley 16.744, aspiración y tintas al agua EN-71."},
  {cat:"Residuo y Terreno",q:"7. ¿Qué hacen con el 30% del cartón que no entra a los juegos?",a:"12% se descarta en recepción por humedad/grapas y 18% es retazo geométrico de troquelado; ese 30% (4,50 t/año = 375 kg/mes) se compacta y entrega con certificado a un gestor autorizado bajo Ley REP N° 20.920."},
  {cat:"Residuo y Terreno",q:"8. ¿Cómo justifican Rahue Bajo si no lograron ubicar al encargado?",a:"Se informa con transparencia: ante llamadas y visita sin atención, se usa estimación normal conservadora SINADER/Osorno (~180 t/año Rahue Bajo y ~640 t/año excedente a Curaco); el proyecto usa solo 2,34% del excedente."},
  {cat:"Residuo y Terreno",q:"9. ¿Cómo aseguran calidad industrial y cumplimiento laboral?",a:"Troqueladora industrial 1200 mm, barniz lavable EN-71 (D.S. 114), $250k/mes permanentes en diseño/matrices, sueldo mínimo legal ($553.553) y 6,5% de leyes sociales del empleador ($43,29M/año)."},
  {cat:"VET y Gestión",q:"10. ¿Por qué proponen MVC referéndum doble límite para el VET cognitivo?",a:"Porque el beneficio cognitivo, menor estrés de cuidadores y valores de opción/legado/existencia no tienen precio de mercado; MVC doble límite (n = 196, Logit -α/β, cheap talk) capta uso y no uso, complementado con costo evitado de terapia."},
  {cat:"VET y Gestión",q:"11. ¿Por qué aún no suman ese VET al VANS?",a:"Por rigor: mientras no se levante la encuesta (n = 196) no se inventa una DAP; el VANS actual ($102,21 MM) queda como un piso conservador."},
  {cat:"VET y Gestión",q:"12. ¿Cuál es el mayor riesgo y qué recomiendan a público y privado?",a:"Caída de precios de -15% (VAN privado -$23,3M). Al privado (R5–R8): defender margen por calidad/diseño y tope 35% por cliente. Al público (R1–R4): segregación matutina 05:30–06:15, Compra Ágil circular y cofinanciamiento CORFO/GORE."}
]"""

FC_JS = r"""[
  ["Catastro E. Ramírez","6 locales · 50 kg/día = 1.250 kg/mes = 15,00 t/año (+3%/año)."],
  ["Balance de Masa","70% útil (10,50 t -> 4.500 juegos) / 30% REP (4,50 t = 12% + 18%)."],
  ["Matriz de Impactos","11 × 5: +19 con proyecto vs. -10 sin proyecto (mejora +29 pts)."],
  ["CAPEX y Capital Trabajo","$16,50M c/IVA ($13,87M netos) + A5 $5,04M | CT (50d): $8.895.221."],
  ["Planilla 5 trabajadores","$43,29M empresa ($553.553 + 6,5%) -> $40,81M social (0,97/0,95/0,91)."],
  ["VAN Privado (12%)","$30.394.720 | TIR 30,84% | Payback 3,75 años (5,31 desc.)."],
  ["Externalidad GEI SNI 2026","0,50 tCO2e/t × 60,19 t × $71.801 = $376.955 A1 | +$3,22M VP."],
  ["VANS Social (5,5%)","$102.213.351 | TIRS 51,25% | Payback 2,30 años (2,50 desc.)."],
  ["VAE y CAE Social","VAE $13,56M/a ($5,38M priv) | CAE Costos $66,03M/a (VAC $497,68M)."],
  ["Propuesta VET Cognitivo","Kit Memoria Activa · MVC doble límite · n = 196 · Logit (-α/β)."],
  ["Variable crítica","Caída -15% precios (VAN -$23,32M). Con 0% crec. y +10% costos sigue viable."],
  ["Galpón Ovejería","140 m² (20 × 7 m), a 3,2 km (10 min), arriendo $450.000/mes exento."]
]"""

html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cartón Vivo Osorno — Entrenador Defensa 10 Min</title>
<style>
:root{{--navy:#0F294A;--blue:#00549F;--bl:#EFF6FF;--teal:#0F766E;--tl:#F0FDF4;--amb:#D97706;--al:#FFFBEB;--red:#DC2626;--sd:#0F172A;--sm:#475569;--bd:#CBD5E1;--bg:#F4F6F9;--wh:#FFF}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Calibri,Arial,sans-serif;background:var(--bg);color:var(--sd);line-height:1.5;padding-bottom:44px}}
.top{{background:linear-gradient(135deg,var(--navy),var(--blue));color:#fff;padding:16px;border-bottom:4px solid var(--amb);position:sticky;top:0;z-index:50}}
.in{{max-width:1000px;margin:0 auto}}.top h1{{font-size:1.12rem;font-weight:800}}.sub{{font-size:.82rem;color:#DBEAFE;margin-top:2px}}
.pill{{display:inline-block;margin-top:7px;background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.32);color:#FEF08A;font-size:.77rem;font-weight:700;padding:4px 10px;border-radius:99px}}
.wrap{{max-width:1000px;margin:12px auto 0;padding:0 12px}}
.tabs{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-bottom:12px}}@media(max-width:660px){{.tabs{{grid-template-columns:repeat(2,1fr)}}}}
.tb{{border:1.5px solid var(--bd);background:#fff;padding:10px 8px;border-radius:9px;font-size:.82rem;font-weight:800;cursor:pointer}}.tb.on{{background:var(--navy);color:#fff;border-color:var(--navy)}}
.pan{{display:none}}.pan.on{{display:block}}
.tcard{{background:#fff;border:1.5px solid var(--bd);border-left:5px solid var(--blue);border-radius:10px;padding:12px 14px;margin-bottom:12px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px}}
.td{{font-family:Consolas,monospace;font-size:2rem;font-weight:800;color:var(--navy);line-height:1}}.td.w{{color:var(--amb)}}.td.d{{color:var(--red)}}
.tm{{font-size:.78rem;color:var(--sm);font-weight:600;margin-top:3px}}.row{{display:flex;flex-wrap:wrap;gap:6px;align-items:center}}
.btn{{border:1px solid var(--bd);background:#fff;color:var(--sd);padding:7px 12px;border-radius:7px;font-size:.8rem;font-weight:700;cursor:pointer}}
.bp{{background:var(--blue);color:#fff;border-color:var(--blue)}}.bt{{background:var(--teal);color:#fff;border-color:var(--teal)}}.ba{{background:var(--amb);color:#fff;border-color:var(--amb)}}.bo{{background:var(--navy);color:#FEF08A;border-color:var(--navy)}}
.pw{{background:#fff;border:1px solid var(--bd);border-radius:9px;padding:10px 14px;margin-bottom:12px}}.ph{{display:flex;justify-content:space-between;font-size:.82rem;font-weight:700;margin-bottom:6px}}
.pt{{height:9px;background:#E2E8F0;border-radius:99px;overflow:hidden}}.pf{{height:100%;background:linear-gradient(90deg,var(--blue),var(--teal));width:0%;transition:width .25s}}
.sc{{background:#fff;border:1.5px solid var(--bd);border-radius:10px;margin-bottom:10px;overflow:hidden}}.sc.done{{border-color:#10B981;background:#FAFFFC}}
.sh{{background:#F8FAFC;padding:10px 14px;border-bottom:1px solid #E2E8F0;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}}.sc.done .sh{{background:#ECFDF5}}
.st{{font-size:.92rem;font-weight:800;color:var(--navy)}}.btim{{background:var(--bl);color:var(--blue);border:1px solid #BFDBFE;font-family:Consolas,monospace;font-size:.75rem;font-weight:800;padding:2px 8px;border-radius:99px}}
.sb{{padding:12px 14px}}.gbox{{font-size:.9rem;background:#F8FAFC;border-left:3.5px solid var(--blue);padding:9px 12px;border-radius:0 7px 7px 0;margin-bottom:9px}}
.bl-on .gbox{{filter:blur(5.5px);user-select:none;cursor:pointer}}.bl-on .gbox.pk{{filter:none}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}}.ch{{background:var(--al);border:1px solid #FDE68A;color:#92400E;font-size:.76rem;font-weight:800;padding:3px 8px;border-radius:6px}}
.sbox{{font-size:.82rem;color:#134E4A;background:var(--tl);border:1px solid #A7F3D0;border-radius:7px;padding:7px 10px}}
.rbox{{background:linear-gradient(135deg,#0F294A,#1E3A8A);color:#fff;border-radius:11px;padding:16px;margin-bottom:14px;text-align:center}}
.rnm{{font-size:1.5rem;font-weight:900;color:#FDE047;margin:8px 0;min-height:34px}}
.qc{{background:#fff;border:1.5px solid var(--bd);border-left:4px solid var(--teal);border-radius:10px;padding:12px 14px;margin-bottom:10px}}
.qt{{display:inline-block;font-size:.72rem;font-weight:800;text-transform:uppercase;color:var(--blue);background:var(--bl);padding:2px 8px;border-radius:99px;margin-bottom:5px}}
.qq{{font-size:.92rem;font-weight:800;color:var(--navy);margin-bottom:8px}}.qa{{display:none;margin-top:8px;padding:9px 11px;background:var(--tl);border:1px solid #A7F3D0;border-radius:7px;font-size:.86rem;color:#064E3B}}.qa.op{{display:block}}
.fg{{display:grid;grid-template-columns:repeat(auto-fill,minmax(265px,1fr));gap:10px}}
.fc{{background:#fff;border:1.5px solid var(--bd);border-top:4px solid var(--blue);border-radius:10px;padding:14px;cursor:pointer;min-height:128px;display:flex;flex-direction:column;justify-content:space-between}}
.fc.fl{{background:var(--navy);color:#fff;border-top-color:var(--amb)}}.ff{{font-size:.88rem;font-weight:800;color:var(--navy)}}.fc.fl .ff{{display:none}}.fb{{display:none;font-size:.86rem}}.fc.fl .fb{{display:block}}.fh{{font-size:.72rem;color:var(--sm);margin-top:10px;font-weight:700}}.fc.fl .fh{{color:#FDE047}}
.g2{{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}}@media(max-width:720px){{.g2{{grid-template-columns:1fr}}}}
.sum{{background:#fff;border:1px solid var(--bd);border-top:4px solid var(--navy);border-radius:10px;padding:12px 14px;font-size:.84rem}}.sum h3{{font-size:.92rem;color:var(--navy);margin-bottom:8px}}
.sr{{display:flex;justify-content:space-between;gap:8px;padding:4px 0;border-bottom:1px dashed #E2E8F0}}.sr:last-child{{border-bottom:none}}.sv{{font-family:Consolas,monospace;font-weight:800;color:var(--blue);text-align:right}}
</style></head><body>
<div class="top"><div class="in"><h1>Cartón Vivo Osorno — Entrenador de Defensa Final (SNI 2026)</h1>
<div class="sub">Mauricio Vargas · Oliver Muñoz · Josué Jofré | Evaluación Integrada de Proyectos</div>
<div class="pill">⏱️ 10:00 MINUTOS EXACTOS · 1 INTEGRANTE PRESENTA AL AZAR · TODOS DEFIENDEN</div></div></div>
<div class="wrap">
<div class="tabs">
<button class="tb on" onclick="oT('p1',this)">1. Guion 10 Min (14 Láminas)</button>
<button class="tb" onclick="oT('p2',this)">2. Sorteo + 12 Preguntas</button>
<button class="tb" onclick="oT('p3',this)">3. Flashcards Cifras</button>
<button class="tb" onclick="oT('p4',this)">4. Mapa Rápido (1 Vista)</button>
</div>
<div id="p1" class="pan on">
<div class="tcard"><div><div id="tmr" class="td">10:00</div><div id="tm" class="tm">Meta: 14 láminas = 600 segundos</div></div>
<div class="row"><button class="btn bp" onclick="sT()">▶ Iniciar 10:00</button><button class="btn" onclick="pT()">⏸ Pausar</button><button class="btn" onclick="rT()">↺ Reiniciar</button><button id="bb" class="btn ba" onclick="tB()">👁️ Modo Ciego: OFF</button></div></div>
<div class="pw"><div class="ph"><span>Progreso individual</span><span id="pt">0 / 14</span></div><div class="pt"><div id="pf" class="pf"></div></div></div>
<div id="sc"></div>
</div>
<div id="p2" class="pan">
<div class="rbox"><div style="font-size:.82rem;color:#DBEAFE;font-weight:700;">SIMULADOR DE SALA — ¿QUIÉN SALE A PRESENTAR LOS 10 MINUTOS?</div>
<div id="ro" class="rnm">Presiona para sortear expositor</div>
<div class="row" style="justify-content:center;"><button class="btn ba" onclick="spin()">🎲 Sortear Expositor</button><button class="btn bt" onclick="rq()">🎯 Sortear Pregunta</button></div></div>
<div id="rqs"></div><div id="qc"></div>
</div>
<div id="p3" class="pan"><div id="fc" class="fg"></div></div>
<div id="p4" class="pan"><div class="g2">
<div class="sum" style="border-top-color:var(--blue)"><h3>1. Residuo y Producción</h3>
<div class="sr"><span>Catastro E. Ramírez</span><span class="sv">6 locales · 50 kg/día</span></div>
<div class="sr"><span>Balance de masa</span><span class="sv">70% (10,5t) / 30% REP (4,5t)</span></div>
<div class="sr"><span>Rahue / Excedente Curaco</span><span class="sv">~180 t/a · ~640 t/a (uso 2,34%)</span></div>
<div class="sr"><span>Producción Año 1</span><span class="sv">15 u/día · 4.500 u/año</span></div>
<div class="sr"><span>Galpón Ovejería</span><span class="sv">140 m² (20×7m) · $450k</span></div></div>
<div class="sum" style="border-top-color:var(--teal)"><h3>2. Privado vs. Social SNI 2026</h3>
<div class="sr"><span>Inversión / CT (50d)</span><span class="sv">$16,5M c/IVA · $8,90M CT</span></div>
<div class="sr"><span>Planilla 5 trab. (+6,5%)</span><span class="sv">$43,29M priv / $40,81M soc</span></div>
<div class="sr"><span>VAN Privado (12%)</span><span class="sv">$30.394.720 (TIR 30,84%)</span></div>
<div class="sr"><span>GEI ($71.801/t · 0,5)</span><span class="sv">$376.955 A1 · +$3,22M VP</span></div>
<div class="sr"><span>VANS (5,5%) / TIRS</span><span class="sv">$102.213.351 · 51,25%</span></div>
<div class="sr"><span>VAE / CAE Costos</span><span class="sv">$13,56M/a · $66,03M/a</span></div></div>
<div class="sum" style="border-top-color:var(--amb)"><h3>3. Matriz de Impactos</h3>
<div class="sr"><span>Estructura</span><span class="sv">11 factores × 5 activ.</span></div>
<div class="sr"><span>Con vs. Sin Proyecto</span><span class="sv">+19 vs. -10 (mejora +29)</span></div>
<div class="sr"><span>Positivos top</span><span class="sv">Empleo +8, Educ. +8, Curaco +7</span></div>
<div class="sr"><span>Negativos mitigables</span><span class="sv">Salud -8, Aire -4, Ruido -4</span></div></div>
<div class="sum" style="border-top-color:#7C3AED"><h3>4. VET Cognitivo y Recomendaciones</h3>
<div class="sr"><span>Beneficio VET</span><span class="sv">Salud cognitiva Memoria Activa</span></div>
<div class="sr"><span>Método y muestra</span><span class="sv">MVC doble límite · n = 196</span></div>
<div class="sr"><span>Actor Público (R1–R4)</span><span class="sv">Muni 05:30, DAEM, CORFO, SEREMI</span></div>
<div class="sr"><span>Actor Privado (R5–R8)</span><span class="sv">Diseño, <=35% cli., ULagos, REP</span></div></div>
</div></div></div>
<script>
const SL={SLIDES_JS},QA={QA_JS},FC={FC_JS};
let dn=new Set(JSON.parse(localStorage.getItem("cv_d")||"[]")),bl=false,sec=600,iv=null;
function rS(){{document.getElementById("sc").innerHTML=SL.map(s=>`<div class="sc ${{dn.has(s.n)?'done':''}}"><div class="sh"><div class="st">${{s.titulo}}</div><div class="row"><span class="btim">⏱ ${{s.sec}}s</span><button class="btn ${{dn.has(s.n)?'bt':''}}" onclick="tD(${{s.n}})">${{dn.has(s.n)?'✓ Dominada':'Marcar'}}</button></div></div><div class="sb"><div class="chips">${{s.chips.map(c=>`<span class="ch">${{c}}</span>`).join("")}}</div><div class="gbox" onclick="this.classList.toggle('pk')">${{s.guion}}</div><div class="sbox"><b>En simple:</b> ${{s.simple}}</div></div></div>`).join("");document.getElementById("pt").textContent=`${{dn.size}} / ${{SL.length}}`;document.getElementById("pf").style.width=`${{dn.size/SL.length*100}}%`;}}
function tD(n){{dn.has(n)?dn.delete(n):dn.add(n);localStorage.setItem("cv_d",JSON.stringify([...dn]));rS();}}
function tB(){{bl=!bl;document.getElementById("sc").classList.toggle("bl-on",bl);const b=document.getElementById("bb");b.classList.toggle("bo",bl);b.textContent=bl?"👁️ Modo Ciego: ON":"👁️ Modo Ciego: OFF";}}
function rQ(){{document.getElementById("qc").innerHTML=QA.map((q,i)=>`<div class="qc"><span class="qt">${{q.cat}}</span><div class="qq">${{q.q}}</div><button class="btn bt" onclick="tA('a${{i}}',this)">Ver respuesta</button><div id="a${{i}}" class="qa">${{q.a}}</div></div>`).join("");}}
function tA(id,b){{const o=document.getElementById(id).classList.toggle("op");b.textContent=o?"Ocultar":"Ver respuesta";}}
function spin(){{const nm=["Mauricio Vargas","Oliver Muñoz","Josué Jofré"],o=document.getElementById("ro");let k=0,si=setInterval(()=>{{o.textContent="🎲 "+nm[k%3]+"...";if(++k>12){{clearInterval(si);o.textContent="🎤 PRESENTA: "+nm[Math.floor(Math.random()*3)].toUpperCase()+" (10:00)";}}}},70);}}
function rq(){{const q=QA[Math.floor(Math.random()*QA.length)];document.getElementById("rqs").innerHTML=`<div class="qc" style="border-left-color:var(--amb);background:var(--al)"><span class="qt">${{q.cat}}</span><div class="qq">${{q.q}}</div><button class="btn ba" onclick="tA('ar',this)">Ver respuesta</button><div id="ar" class="qa">${{q.a}}</div></div>`;}}
function rF(){{document.getElementById("fc").innerHTML=FC.map((f,i)=>`<div class="fc" onclick="this.classList.toggle('fl')"><div class="ff">${{i+1}}. ${{f[0]}}</div><div class="fb"><b>Respuesta:</b><br>${{f[1]}}</div><div class="fh">Toca para voltear ↻</div></div>`).join("");}}
function oT(id,b){{document.querySelectorAll(".pan").forEach(p=>p.classList.remove("on"));document.querySelectorAll(".tb").forEach(x=>x.classList.remove("on"));document.getElementById(id).classList.add("on");b.classList.add("on");}}
function beep(f=880){{try{{const c=new(window.AudioContext||window.webkitAudioContext)(),o=c.createOscillator();o.frequency.value=f;o.connect(c.destination);o.start();setTimeout(()=>{{o.stop();c.close();}},300);}}catch(e){{}}}}
function pTm(){{const el=document.getElementById("tmr");el.textContent=`${{String(Math.floor(sec/60)).padStart(2,"0")}}:${{String(sec%60).padStart(2,"0")}}`;el.className="td"+(sec<=60?" d":sec<=120?" w":"");let ac=0,cs=SL[SL.length-1];for(const s of SL){{ac+=s.sec;if(600-sec<=ac){{cs=s;break;}}}}document.getElementById("tm").textContent=sec===600?"Meta: 14 láminas = 600 segundos":`Ritmo sugerido: Lámina ${{cs.n}} (${{cs.titulo.split(". ")[1]}})`;}}
function sT(){{if(iv)return;iv=setInterval(()=>{{if(sec>0){{sec--;pTm();if(sec===120)beep(660);if(sec===0){{beep(980);pT();}}}}}},1000);}}
function pT(){{clearInterval(iv);iv=null;}}function rT(){{pT();sec=600;pTm();}}
rS();rQ();rF();pTm();
</script></body></html>"""

open(HTML_OUT, "w", encoding="utf-8").write(html)
print(f"[OK] HTML generado: {HTML_OUT} ({os.path.getsize(HTML_OUT)/1024:.1f} KB)")

# Subir copia aparte a Dropbox (/ESTUDIO_DEFENSA_PROYECTOS_2026/) si existe ~/.env
env_p = os.path.expanduser("~/.env")
if os.path.exists(env_p):
    try:
        import dropbox
        env = dict(l.strip().replace('"', "").split("=", 1) for l in open(env_p, encoding="utf-8") if "=" in l and not l.strip().startswith("#"))
        dbx = dropbox.Dropbox(app_key=env["DROPBOX_APP_KEY"], app_secret=env["DROPBOX_APP_SECRET"], oauth2_refresh_token=env["DROPBOX_REFRESH_TOKEN"], timeout=60)
        dest = "/ESTUDIO_DEFENSA_PROYECTOS_2026/Defensa_10min_CartonVivo_Osorno.html"
        dbx.files_upload(open(HTML_OUT, "rb").read(), dest, mode=dropbox.files.WriteMode.overwrite)
        print(f"[DROPBOX OK] {dest}")
    except Exception as e:
        print(f"[AVISO DROPBOX] {e}")
