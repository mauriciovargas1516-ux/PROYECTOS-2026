#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_entrenador_html.py — ENTRENADOR VISUAL 10 MIN CON GRAFICOS REALES DE LA PPTX
Extrae automaticamente los 9 diagramas desde la PPTX dentro de Vargas,Muñoz,Jofre.zip,
construye un HTML autonomo 1-a-1 (flechas <- ->) con guia visual de que senalar en pantalla
y guion hablado fluido, y lo sube a Dropbox afuera del ZIP oficial.
"""

import base64
import io
import json
import os
import zipfile
from PIL import Image
from pptx import Presentation

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Defensa_10min_CartonVivo_Osorno.html")


def extraer_imagenes_desde_pptx_en_zip(zip_path, max_w=1100):
    imgs = {}
    if not os.path.exists(zip_path):
        return imgs
    with zipfile.ZipFile(zip_path, "r") as zf:
        ppt_name = next((n for n in zf.namelist() if n.lower().endswith(".pptx")), None)
        if not ppt_name:
            return imgs
        prs = Presentation(io.BytesIO(zf.read(ppt_name)))
        for idx, sl in enumerate(prs.slides, 1):
            for sh in sl.shapes:
                if sh.shape_type == 13:
                    im = Image.open(io.BytesIO(sh.image.blob)).convert("RGB")
                    if im.width > max_w:
                        nh = int(round(im.height * (max_w / im.width)))
                        im = im.resize((max_w, nh), Image.LANCZOS)
                    buf = io.BytesIO()
                    im.save(buf, format="JPEG", quality=84, optimize=True)
                    imgs[idx] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
                    break
    return imgs


SLIDES_DATA = [
  {
    "n": 1, "sec": 20,
    "etq": "Lámina 1 · Portada",
    "tit": "Cartón Vivo Osorno — Evaluación Privada y Social SNI 2026",
    "senala": "Mira a la comisión, no a la pantalla. El título resume todo: cartón comercial de Eleuterio Ramírez transformado en juegos didácticos y kits cognitivos en Osorno.",
    "mini_html": "<div class='mini-grid g1'><div class='mbox accent'><b>Cartón Vivo Osorno</b><br>Valorización de cartón corrugado comercial del eje Eleuterio Ramírez → Material didáctico infantil + Kits cognitivos adulto mayor · Horizonte 10 años · SNI 2026</div></div>",
    "hablado": [
      "Buenos días profesora y comisión. Hoy presentamos <b>Cartón Vivo Osorno</b>.",
      "Nuestro proyecto rescata el cartón corrugado limpio que hoy se descarta en el centro de Osorno para fabricar, en un taller local, <b>juegos didácticos infantiles</b> y <b>kits cognitivos para personas mayores</b>.",
      "Lo evaluamos a <b>10 años</b> desde el punto de vista privado y social bajo normativa <b>SNI 2026</b>."
    ],
    "puente": "Partamos mirando el problema que levantamos en terreno."
  },
  {
    "n": 2, "sec": 40,
    "etq": "Lámina 2 · 1. Diagnóstico del Problema",
    "tit": "Árbol de Problemas: el foco es el residuo, no los juegos",
    "senala": "Recorre el árbol de abajo hacia arriba: abajo (amarillo) están las 3 causas raíz, al centro (celeste) el problema del residuo, y arriba (rosado) los 3 efectos sobre Curaco y el gasto municipal.",
    "hablado": [
      "Como muestra el <b>bloque celeste central</b> del árbol, definimos el problema estrictamente desde el residuo según CEPAL: en el eje céntrico de Osorno se aprovecha muy poco el cartón comercial y casi todo va al vertedero.",
      "Abajo, en <b>amarillo</b>, están las tres causas: recolección municipal mixta sin retiro temprano, falta de talleres industriales locales y nula trazabilidad Ley REP.",
      "En terreno catastramos <b>6 locales de calle Eleuterio Ramírez</b> que botan <b>50 kilos diarios</b> —<b>15 toneladas al año</b>—. Como el camión pasa entre las 6 y 7 de la mañana, arriba en <b>rosado</b> vemos el efecto: sobrecarga en Curaco y un gasto municipal de <b>48 mil pesos por tonelada</b>."
    ],
    "puente": "Al invertir este árbol en positivo aparecen los medios que definen el proyecto."
  },
  {
    "n": 3, "sec": 35,
    "etq": "Lámina 3 · 2. Objetivos y Alternativas",
    "tit": "Árbol de Objetivos y elección de Manufactura Local (Alt. C)",
    "senala": "Señala los 3 bloques celestes de abajo (M1, M2 y M3): de combinar esos tres medios nace la Alternativa C seleccionada, y arriba (verde) están los fines para Osorno.",
    "hablado": [
      "El árbol de objetivos nos muestra los <b>tres medios clave en la fila celeste</b>: <b>M1</b> retiro selectivo matutino, <b>M2</b> capacidad industrial con buen diseño, y <b>M3</b> canales diversificados con trazabilidad REP.",
      "Al evaluar cuatro alternativas posibles, elegimos la <b>Alternativa C de manufactura local integrada</b> porque combina los tres medios y retiene más valor y empleo en Osorno que solo acopiar cartón o hacer talleres artesanales.",
      "Y para manejar la incertidumbre en 10 años, partimos con <b>3 años de piloto con cartera fija</b> y desde el año 4 sumamos línea a pedido junto a especialistas y la <b>Universidad de Los Lagos</b>."
    ],
    "puente": "Ahora veamos en el gráfico cuánto de ese cartón se aprovecha realmente."
  },
  {
    "n": 4, "sec": 40,
    "etq": "Lámina 4 · 3. Balance de Masa (70% / 30%)",
    "tit": "Oferta recuperable vs. fibra útil y retazo trazable",
    "senala": "Apunta directo a las tres zonas del gráfico: línea azul arriba = 15,0 a 19,6 t recolectadas; línea verde abajo = 10,5 a 13,7 t útiles (70%); franja celeste sombreada entre ambas = 30% reciclado bajo Ley REP.",
    "hablado": [
      "En este gráfico se ve el balance de masa real a 10 años. La <b>línea azul superior</b> muestra el cartón que recogemos: parte en <b>15 toneladas</b> en el Año 1 y crece de forma prudente al <b>3% anual</b> hasta <b>19,6 toneladas</b>.",
      "La <b>línea verde inferior</b> es la fibra que de verdad entra a los juegos: <b>10,5 toneladas el primer año</b>, o sea un <b>70% útil</b>, subiendo hasta 13,7 toneladas en el Año 10.",
      "Y la <b>franja celeste del medio</b> representa el <b>30% restante</b> —12% de descarte por humedad o grapas y 18% de retazo al troquelar— que jamás vuelve a la basura: se compacta y va a un gestor autorizado <b>Ley REP</b>. Ante falta de contacto en Rahue Bajo, estimamos un excedente comunal de <b>640 toneladas</b>, así que ocupamos apenas un <b>2,3%</b>."
    ],
    "puente": "Con ese flujo de material definido, evaluamos qué impacto tiene cada actividad en la ciudad."
  },
  {
    "n": 5, "sec": 50,
    "etq": "Lámina 5 · 4. Matriz de Impactos del Residuo",
    "tit": "Mapa de calor (M / I) y balance neto de +19 frente a -10",
    "senala": "Divide la mirada en los dos gráficos: a la izquierda está el cruce 11×5 (verde = positivo, rojo/naranjo = negativo); a la derecha las barras muestran el puntaje por factor (verdes a la derecha ganan, rojas a la izquierda se mitigan).",
    "hablado": [
      "Aquí presentamos nuestra matriz tipo <b>Leopold simplificada</b>. A la izquierda cruzamos <b>11 factores ambientales y sociales</b> con las <b>5 actividades del proyecto</b>, asignando magnitud de 1 a 3 e incidencia positiva, neutra o negativa.",
      "A la derecha, las <b>barras de balance neto</b> resumen el resultado: pasamos de <b>menos 10 sin proyecto</b> a <b>más 19 con proyecto</b>, una mejora de <b>29 puntos</b>. Las barras verdes más largas son <b>empleo local (+8)</b>, <b>educación y cultura (+8)</b> y <b>suelo y vida útil de Curaco (+7)</b>.",
      "Y en las barras rojas hacia la izquierda —<b>salud laboral (-8)</b>, <b>aire local (-4)</b> y <b>ruido (-4)</b>— todos son efectos acotados y mitigables con <b>EPP bajo Ley 16.744</b>, aspiración localizada de polvo, tintas al agua y retiro antes de las 6:15 AM."
    ],
    "puente": "Pasemos ahora a ver los productos concretos que fabricamos y cómo se venden."
  },
  {
    "n": 6, "sec": 40,
    "etq": "Lámina 6 · 5. Productos y Mercado",
    "tit": "Dos líneas concretas y canales diversificados",
    "senala": "Señala los dos cuadros de la PPT: a la izquierda en azul la Línea 1 Escolar ($17.500, 3 juegos concretos) y a la derecha en verde la Línea 2 Adulto Mayor ($20.500, dominó gigante, tangram y memoria).",
    "hablado": [
      "En pantalla ven las dos líneas que fabrican <b>4.500 productos al año</b>, unos <b>15 diarios</b>.",
      "A la izquierda, en <b>azul</b>, el <b>Set Didáctico Escolar Armando Osorno</b>: 3.000 unidades a <b>17.500 pesos</b> con tablero silábico, figuras táctiles y puzle de flora y fauna local. A la derecha, en <b>verde</b>, el <b>Kit Adulto Mayor Memoria Activa</b>: 1.500 unidades a <b>20.500 pesos</b> con dominó táctil gigante, tangram ergonómico y pares de memoria.",
      "Son entre <b>20% y 30% más baratos</b> y livianos que la madera, cumplen <b>D.S. 114 y EN-71</b>, y para no depender de una licitación estatal repartimos la línea escolar en <b>45% colegios privados</b>, <b>30% Mercado Público</b> y <b>25% retail y familias</b>."
    ],
    "puente": "Veamos en el mapa de Osorno cómo conectamos los comercios con el taller."
  },
  {
    "n": 7, "sec": 40,
    "etq": "Lámina 7 · 6. Localización y Logística",
    "tit": "Mapa de Osorno: Eje Eleuterio Ramírez hacia Ovejería",
    "senala": "Sigue la flecha naranja punteada del mapa: arriba en azul están los 6 locales de Eleuterio Ramírez (del L1 Lynch al L6 Liquimax) y abajo el cuadro verde es el galpón de 140 m² en Ovejería a 3,2 km.",
    "hablado": [
      "En el mapa se ve claramente la lógica logística. Arriba, en la <b>línea azul</b>, están los <b>6 locales generadores</b> a lo largo de calle Eleuterio Ramírez, desde Hojalatería Lynch hasta Liquimax.",
      "La <b>flecha naranja</b> muestra la ruta matutina del furgón contratado: solo <b>3,2 kilómetros —unos 10 minutos—</b> hasta el cuadro verde del <b>galpón de 140 metros cuadrados</b> en el Sector Industrial de Ovejería.",
      "Elegimos Ovejería porque ahorra <b>más de la mitad del arriendo</b> frente al centro —450 mil pesos exentos vs. casi un millón—, tiene uso industrial compatible, energía trifásica Saesa y conexión directa a la <b>Ruta 5 Sur</b> a la derecha del mapa."
    ],
    "puente": "Dentro de ese galpón de 140 metros cuadrados, así funciona la línea de producción."
  },
  {
    "n": 8, "sec": 40,
    "etq": "Lámina 8 · 7. Operación, Calidad y Dotación",
    "tit": "Flujo industrial de 7 etapas, diseño continuo y 5 trabajadores",
    "senala": "Recorre las 7 cajas azules de izquierda a derecha (del retiro 05:30–06:15 al despacho multicanal) y señala la nota en cursiva abajo: el 30% residual (12% + 18%) va certificado a Ley REP.",
    "hablado": [
      "El diagrama muestra las <b>7 etapas ordenadas</b> dentro del taller: retiro temprano, recepción con 12% de descarte, diseño y matrices actualizadas, troquelado industrial con 18% de retazo, impresión segura EN-71, control de calidad y despacho.",
      "Para arrancar sin sobredimensionar capital, la inversión inicial es de <b>16,5 millones con IVA</b> —<b>13,9 millones netos</b>— concentrada en la troqueladora de 1200 milímetros, guillotina, serigrafía y habilitación, más una reinversión en el <b>Año 5</b> y <b>250 mil pesos mensuales</b> permanentes para diseño profesional.",
      "Todo opera con <b>5 trabajadores formales</b> respetando el sueldo mínimo legal de <b>553.553 pesos</b> más <b>6,5% de leyes sociales</b>: <b>43,3 millones al año</b> para la empresa que bajan a <b>40,8 millones</b> a precios sociales SNI 2026."
    ],
    "puente": "Con la operación costeada al detalle, pasemos al gráfico principal de evaluación financiera y social."
  },
  {
    "n": 9, "sec": 60,
    "etq": "Lámina 9 · 8. Evaluación Privada vs. Social (LÁMINA ESTRELLA)",
    "tit": "Barras anuales: Flujo Privado (azul) vs. Flujo Social SNI 2026 (verde)",
    "senala": "Señala 3 puntos del gráfico: Año 0 abajo (-22,8M azul / -21,9M verde), el escalón en Año 5 por la reinversión (4,7M / 10,9M), y el salto del Año 10 (28,1M / 36,6M) por la recuperación del capital de trabajo y valor residual.",
    "hablado": [
      "Este gráfico compara año a año el <b>flujo privado en azul</b> con el <b>flujo social SNI 2026 en verde</b>. En el <b>Año 0</b> partimos invirtiendo 22,8 millones en privado —incluyendo <b>8,9 millones de capital de trabajo</b> para 50 días—; en el <b>Año 5</b> se nota el bache por la reinversión de equipos, y en el <b>Año 10</b> el salto final por recuperar íntegro el capital de trabajo.",
      "En lo <b>privado al 12%</b>, el proyecto es rentable: logra un <b>VAN de 30,4 millones</b>, una <b>TIR de 30,8%</b> y recupera la inversión en <b>3,75 años</b>.",
      "En las <b>barras verdes sociales al 5,5%</b> aplicamos los ajustes del SNI 2026: sacamos impuestos y el arancel del 6% en equipos importados, ajustamos salarios por factores sombra, sumamos el ahorro en Curaco y la <b>externalidad positiva por GEI evitados</b> a <b>71.801 pesos por tonelada</b> (+3,2 millones en valor presente).",
      "Así el <b>VANS alcanza 102,2 millones</b> y la <b>TIRS 51,3%</b>, con un beneficio anual equivalente (VAE) de <b>13,6 millones al año</b> y un <b>CAE de costos de 66 millones anuales</b>."
    ],
    "puente": "Para comprobar qué tan resistente es este resultado, veamos el gráfico de sensibilidad."
  },
  {
    "n": 10, "sec": 40,
    "etq": "Lámina 10 · 9. Sensibilidad",
    "tit": "Barras horizontales: resistimos costos y 0%, ojo con bajar precios",
    "senala": "Apunta a las 4 parejas de barras (naranja = VANS social, azul = VAN privado): las tres de arriba quedan a la derecha del cero (viables); solo abajo la barra azul pesimista (-15% precios) cruza a negativo (-23,3M).",
    "hablado": [
      "El gráfico de sensibilidad muestra de inmediato dónde está el riesgo. Las <b>barras naranjas (VANS social)</b> se mantienen siempre a la derecha del cero en los cuatro escenarios.",
      "Y mirando las <b>barras azules (VAN privado)</b>, incluso si <b>no crecemos nada en 10 años</b> o si <b>suben todos los costos un 10%</b>, seguimos en terreno positivo (+1,3 y +0,7 millones), con un VANS social de <b>42,4 y 53,7 millones</b>.",
      "La única barra azul que cruza a negativo es la de abajo: una <b>caída de 15% en precios</b> deja el VAN privado en <b>menos 23,3 millones</b>, aunque el VANS sigue positivo en <b>12,7 millones</b>. Conclusión clara: debemos defender el precio con calidad y diseño, no con descuentos."
    ],
    "puente": "Viendo esta viabilidad, revisemos quién opera el negocio y cómo se controla."
  },
  {
    "n": 11, "sec": 35,
    "etq": "Lámina 11 · 10. Business Model Canvas",
    "tit": "3 bloques de gestión y operador óptimo",
    "senala": "Señala las 3 columnas de la diapositiva de izquierda a derecha: Socios y Actividades, Propuesta de Valor y Canales, y Estructura Económica con las 4 tareas críticas del operador.",
    "mini_html": "<div class='mini-grid g3'><div class='mbox'><b>1. Socios y Actividades</b><br>6 comercios + Gestor REP + Diseño + ULagos A4.</div><div class='mbox'><b>2. Valor y Canales</b><br>EN-71 · 20–30% bajo madera · 45% Priv / 30% Púb / 25% Retail.</div><div class='mbox accent'><b>3. Gestión Óptima</b><br>SpA Empresa B o Fundación · 4 tareas · Tope 35%/cliente.</div></div>",
    "hablado": [
      "Las tres columnas resumen nuestro Modelo Canvas. Por su rentabilidad privada y alto impacto social, el operador óptimo es una <b>SpA local de triple impacto (Empresa B)</b> o una <b>fundación de economía circular</b>.",
      "Su gestión descansa en cuatro tareas concretas: <b>firmar convenios matutinos y Ley REP</b>, <b>codiseñar con la ULagos desde el año 4</b>, <b>postular a fondos CORFO o Sercotec</b>, y cuidar la caja diversificando ventas sin superar el <b>35% por comprador</b>."
    ],
    "puente": "Y para controlar metas y presupuesto en la práctica, pasamos a la Matriz de Marco Lógico."
  },
  {
    "n": 12, "sec": 35,
    "etq": "Lámina 12 · 11. Matriz de Marco Lógico",
    "tit": "Consistencia vertical: Fin, Propósito, Componentes y Actividades",
    "senala": "Recorre las 4 filas de arriba a abajo (azul oscuro para Fin y Propósito; verde para Componentes y Actividades), remarcando que Fin no lleva indicadores y Actividades registra el presupuesto sin supuestos.",
    "mini_html": "<div class='mini-grid g1'><div class='mbox'><b>FIN:</b> Menor presión Curaco y economía circular (sin indicadores ni supuestos).</div><div class='mbox'><b>PROPÓSITO:</b> >= 15 t/año (70% juegos / 30% REP), rechazo < 3%, satisfacción >= 90%.</div><div class='mbox'><b>COMPONENTES (C1–C4):</b> 6 convenios · Galpón 140 m² · >= 3 canales (<=35%) · 100% REP.</div><div class='mbox accent'><b>ACTIVIDADES:</b> Año 0 = $22,76 MM | Operación Año 1 = $64,94 MM (sin supuestos).</div></div>",
    "hablado": [
      "La Matriz de Marco Lógico baja el árbol de objetivos a cuatro niveles respetando estrictamente la pauta de cátedra.",
      "En <b>Fin</b> no fijamos indicadores ni supuestos. En el <b>Propósito único</b> exigimos recuperar al menos <b>15 toneladas anuales</b> con rechazo menor al <b>3%</b> y satisfacción sobre <b>90%</b>.",
      "Los <b>cuatro componentes</b> miden convenios, galpón, canales y certificados REP, y en la fila de <b>Actividades</b> registramos solo el <b>presupuesto neto desglosado sin supuestos</b>."
    ],
    "puente": "Además, identificamos un beneficio social importante que quedó fuera del flujo y propusimos cómo medirlo."
  },
  {
    "n": 13, "sec": 50,
    "etq": "Lámina 13 · 12. Propuesta Metodológica VET",
    "tit": "Valor Económico Total del beneficio cognitivo en personas mayores",
    "senala": "Apunta a las 3 columnas de la lámina: izquierda (beneficio y los 5 componentes del VET), centro en verde (método MVC Referéndum doble límite y n = 196), y derecha (modelo Logit e integración conservadora).",
    "mini_html": "<div class='mini-grid g3'><div class='mbox'><b>Beneficio y VET</b><br>Kit Memoria Activa · Uso Directo, Indirecto (costo evitado), Opción, Legado y Existencia.</div><div class='mbox accent'><b>MVC Doble Límite</b><br>Piloto 30 casos ($5k–$25k) · Muestra n = 196 (95% conf., 7% error) · Cheap talk.</div><div class='mbox'><b>Logit y Piso VANS</b><br>DAP media (-α/β) · No se suma aún: VANS $102,2 MM es piso conservador.</div></div>",
    "hablado": [
      "Como indica la <b>primera columna</b>, nuestro flujo social aún no valora el beneficio en <b>salud cognitiva y autonomía</b> que entrega el Kit <b>Memoria Activa</b> a personas mayores.",
      "Para medirlo proponemos el <b>Valor Económico Total</b>, sumando uso directo, uso indirecto —vía <b>costo evitado en horas de terapia y cuidado</b>—, valor de opción, legado y existencia.",
      "En la <b>columna central verde</b> definimos el método: <b>Valoración Contingente en referéndum de doble límite</b>, con piloto de <b>30 casos</b>, muestra estratificada de <b>196 encuestas</b> y técnica de <b>cheap talk</b> contra sesgo hipotético. En la <b>tercera columna</b>, estimamos la DAP con un modelo <b>Logit</b>, y por prudencia todavía no se suma al flujo, dejando nuestros <b>102,2 millones de VANS como un piso conservador</b>."
    ],
    "puente": "Con esto pasamos a las recomendaciones separadas para actores públicos y privados."
  },
  {
    "n": 14, "sec": 40,
    "etq": "Lámina 14 · 13. Recomendaciones Público y Privado",
    "tit": "Hoja de ruta coordinada: R1–R4 Público vs. R5–R8 Privado",
    "senala": "Señala los dos bloques grandes de la lámina: azul a la izquierda para el Actor Público (R1 a R4) y verde a la derecha para el Actor Privado (R5 a R8).",
    "mini_html": "<div class='mini-grid g2'><div class='mbox'><b>Actor Público (R1–R4)</b><br>R1 Muni segregación 05:30 · R2 DAEM Compra Ágil circular · R3–R4 CORFO/GORE y SEREMI.</div><div class='mbox accent'><b>Actor Privado (R5–R8)</b><br>R5 Operador (diseño y <=35%) · R6 Comercios cartón seco · R7–R8 ULagos VET y Gestor REP.</div></div>",
    "hablado": [
      "A la izquierda, en <b>azul</b>, resumimos las recomendaciones para el <b>actor público</b>: que la <b>Municipalidad</b> habilite la ventana matutina de segregación, que <b>DAEM y SLEP</b> premien la circularidad en Compra Ágil, y que <b>CORFO, GORE y SEREMI</b> apoyen el cofinanciamiento y las certificaciones.",
      "A la derecha, en <b>verde</b>, para el <b>actor privado</b>: que el operador proteja el margen con diseño continuo y ventas diversificadas, que los <b>comercios</b> firmen convenios de cartón seco, que la <b>ULagos</b> colabore en el rediseño y el estudio VET, y que el <b>gestor REP</b> certifique el 30% de retazos."
    ],
    "puente": "Y cerramos con nuestras cuatro conclusiones centrales."
  },
  {
    "n": 15, "sec": 35,
    "etq": "Lámina 15 · 14. Conclusiones y Cierre",
    "tit": "Viable en lo técnico, financiero y social bajo SNI 2026",
    "senala": "Mira a la profesora y cierra con los 4 puntos del recuadro verde en orden: 15 t (70/30), VAN privado $30,4 MM, VANS social $102,2 MM y respaldo territorial de apenas 2,34% del excedente.",
    "mini_html": "<div class='mini-grid g1'><div class='mbox accent'><b>1.</b> 15 t/año → 70% en 4.500 juegos + 30% Ley REP &nbsp;|&nbsp; <b>2.</b> VAN Privado $30,4 MM (TIR 30,8%)<br><b>3.</b> VANS Social $102,2 MM (TIRS 51,3%) &nbsp;|&nbsp; <b>4.</b> Solo 2,34% del excedente urbano (~640 t/año)</div></div>",
    "hablado": [
      "Para cerrar, los cuatro puntos en pantalla confirman que <b>Cartón Vivo Osorno es viable en todos los frentes</b>.",
      "Primero, valoriza <b>15 toneladas anuales</b> con 70% en 4.500 juegos y 30% reciclado bajo Ley REP. Segundo, en lo privado logra un <b>VAN de 30,4 millones</b> cubriendo todos los sueldos legales y diseño profesional.",
      "Tercero, en lo social alcanza un <b>VANS de 102,2 millones</b> con un impacto neto de <b>+19 puntos</b>. Y cuarto, usa apenas el <b>2,34%</b> del excedente urbano de Osorno.",
      "Muchas gracias profesora y comisión, quedamos atentos a sus preguntas."
    ],
    "puente": "Fin de la presentación — respira, agradece y atiende las preguntas."
  }
]

QA_DATA = [
  {"cat":"Finanzas y SNI 2026","q":"1. ¿Por qué el VANS ($102,2 MM) es más del triple que el VAN Privado ($30,4 MM)?","a":"Por cuatro ajustes normativos SNI 2026: tasa social baja de 12% a 5,5%, se eliminan impuestos (transferencias) y arancel del 6% en máquinas importadas, se ajustan sueldos por factores sombra (0,97/0,95/0,91) y se suma el ahorro en Curaco más la externalidad GEI ($71.801/t) solo sobre el 70% útil."},
  {"cat":"Finanzas y SNI 2026","q":"2. ¿Cómo calcularon la externalidad GEI y qué tan sensible es?","a":"Aplicamos un factor conservador de 0,5 tCO2e/t sobre el 70% útil (60,19 tCO2e en 10 años) por el Precio Social del Carbono oficial SNI 2026 ($71.801/tCO2e): aporta $376.955 el Año 1 y +$3,22 MM en VP. Incluso bajando el factor a 0,25 tCO2e/t el VANS supera $100,6 MM."},
  {"cat":"Finanzas y SNI 2026","q":"3. ¿Cuál es la diferencia entre el VAE ($13,6 MM) y el CAE ($66 MM)?","a":"El VAE (VAN × FRC) anualiza el beneficio neto total: $5,38 MM/año para el privado y $13,56 MM/año para la sociedad. El CAE GIRS (VAC × FRC) anualiza solo los costos sociales netos ($497,7 MM VAC → $66,0 MM/año) para comparar alternativas de distinta vida útil."},
  {"cat":"Finanzas y SNI 2026","q":"4. ¿Cómo trataron los bienes importados y qué pasa si la divisa sube a 1,04?","a":"En la troqueladora y serigrafía se retira el arancel del 6% y se aplica divisa 1,00 (ahorro social de $508.958 en Año 0 y $104.646 en Año 5). Si la divisa subiera a 1,04 el VANS apenas bajaría $374.862 sin cambiar la viabilidad."},
  {"cat":"Finanzas y SNI 2026","q":"5. ¿Por qué 50 días de Capital de Trabajo ($8,9 MM) y cómo cubren el riesgo de licitaciones?","a":"Porque acotamos Mercado Público/Compra Ágil (pago 45–60 días) al 30% escolar, mientras 45% va a colegios privados (30 días) y 25% a retail/familias (contado–15 días). Los 50 días cubren ese ciclo ponderado y se recuperan íntegros en el Año 10."},
  {"cat":"Matriz de Impacto","q":"6. ¿Cómo se lee la Matriz de Impactos (+19 vs. -10) y cuál es su principal negativo?","a":"Cruza 11 factores por 5 actividades con incidencia (+1, 0, -1) y magnitud (1 a 3 por alcance y reversibilidad). Mejora 29 puntos frente a -10 sin proyecto. Los negativos (salud laboral -8, aire -4, ruido -4) se mitigan con protecciones de máquinas, EPP Ley 16.744, aspiración de polvo y tintas al agua EN-71."},
  {"cat":"Residuo y Terreno","q":"7. ¿Qué pasa con el 30% de cartón que no entra a los juegos?","a":"12% se descarta al ingreso por humedad o grapas y 18% es retazo de troquelado. Ese 30% (4,50 t/año = 375 kg/mes) se compacta y entrega con certificado a un gestor autorizado bajo Ley REP N° 20.920."},
  {"cat":"Residuo y Terreno","q":"8. ¿Cómo justifican Rahue Bajo si no lograron ubicar al encargado?","a":"Con total transparencia: tras llamados y visita presencial sin atención en Rahue Bajo (Calle Chillán), adoptamos una estimación normal conservadora basada en SINADER/Osorno (~180 t/año Rahue y ~640 t/año de excedente a Curaco). Ocupamos solo 2,34% del excedente y nuestro retazo es 2,5% del acopio de Rahue."},
  {"cat":"Residuo y Terreno","q":"9. ¿Cómo garantizan que no quede artesanal y cumpla sueldos legales?","a":"Troqueladora industrial 1200 mm, barniz lavable y tintas EN-71 (D.S. 114/2005 MINSAL), $250.000/mes fijos para diseño y renovación de matrices, sueldo mínimo legal ($553.553) y 6,5% de leyes sociales del empleador ($43,3 MM/año)."},
  {"cat":"VET y Gestión","q":"10. ¿Por qué eligieron Valoración Contingente (doble límite) para el VET cognitivo?","a":"Porque el bienestar cognitivo, menor estrés de cuidadores y valores de opción/legado/existencia no tienen precio de mercado. MVC doble límite (n = 196, Logit -α/β y cheap talk) es el único método que capta uso y no uso a la vez, complementado con costo evitado de terapia para el uso indirecto."},
  {"cat":"VET y Gestión","q":"11. ¿Por qué aún no sumaron ese VET al VANS de $102,2 MM?","a":"Por rigor metodológico: como la encuesta (n = 196) aún no se aplica en terreno, no corresponde inventar una DAP. Así, los $102,2 MM quedan como un piso conservador que aumentaría al validar empíricamente el VET."},
  {"cat":"VET y Gestión","q":"12. ¿Cuál es el mayor riesgo y qué recomiendan a público y privado?","a":"Bajar precios un 15% vuelve negativo el VAN privado (-$23,3 MM), aunque el VANS sigue positivo (+$12,7 MM). Por eso al privado (R5–R8) recomendamos defender margen por diseño/calidad y tope 35% por comprador; al público (R1–R4), ventana de segregación 05:30–06:15, Compra Ágil circular y cofinanciamiento CORFO/GORE."}
]

FC_DATA = [
  ["Catastro E. Ramírez","6 locales · 50 kg/día = 1.250 kg/mes = 15,00 t/año (+3%/año)."],
  ["Balance de Masa","70% útil (10,50 t → 4.500 juegos) | 30% REP (4,50 t = 12% + 18%)."],
  ["Matriz de Impactos","11 × 5: +19 con proyecto vs. -10 sin proyecto (mejora +29 pts)."],
  ["Inversión y Capital Trabajo","$16,50 MM c/IVA ($13,87 MM netos) + A5 $5,04 MM | CT (50d): $8,90 MM."],
  ["Planilla 5 trabajadores","$43,29 MM empresa ($553.553 + 6,5%) → $40,81 MM social (0,97/0,95/0,91)."],
  ["VAN Privado (12%)","$30.394.720 | TIR 30,84% | Payback 3,75 años (5,31 desc.)."],
  ["Externalidad GEI SNI 2026","0,50 tCO2e/t × 60,19 t × $71.801 = $376.955 A1 | +$3,22 MM VP."],
  ["VANS Social (5,5%)","$102.213.351 | TIRS 51,25% | Payback 2,30 años (2,50 desc.)."],
  ["VAE y CAE Social","VAE $13,56 MM/a ($5,38 MM priv) | CAE Costos $66,03 MM/a (VAC $497,68 MM)."],
  ["Propuesta VET Cognitivo","Kit Memoria Activa · MVC doble límite · n = 196 · Logit (-α/β)."],
  ["Sensibilidad VANS","0% crec: +$42,4 MM | +10% costos: +$53,7 MM | -15% precio: +$12,7 MM."],
  ["Galpón Ovejería","140 m² (20 × 7 m), a 3,2 km (10 min), arriendo $450.000/mes exento."]
]


def main():
    zip_path = os.path.join(BASE_DIR, "Vargas,Muñoz,Jofre.zip")
    imgs = extraer_imagenes_desde_pptx_en_zip(zip_path)
    for s in SLIDES_DATA:
        s["img"] = imgs.get(s["n"], "")
    print(f"[OK] Graficos reales incrustados desde la PPTX: {len(imgs)} diagramas.")

    sl_json = json.dumps(SLIDES_DATA, ensure_ascii=False)
    qa_json = json.dumps(QA_DATA, ensure_ascii=False)
    fc_json = json.dumps(FC_DATA, ensure_ascii=False)

    html = """<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Cartón Vivo Osorno — Entrenador Visual con Láminas PPT (10 Min)</title>
<style>
:root{--navy:#0F294A;--blue:#00549F;--bl:#EFF6FF;--teal:#0F766E;--tl:#F0FDF4;--amb:#D97706;--al:#FFFBEB;--red:#DC2626;--sd:#0F172A;--sm:#475569;--bd:#CBD5E1;--bg:#F1F5F9;--wh:#FFF}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Calibri,Arial,sans-serif;background:var(--bg);color:var(--sd);line-height:1.58;padding-bottom:50px}
.top{background:linear-gradient(135deg,var(--navy),var(--blue));color:#fff;padding:14px 16px;border-bottom:4px solid var(--amb);position:sticky;top:0;z-index:60;box-shadow:0 3px 12px rgba(15,41,74,.2)}
.top-in{max-width:1120px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px}
.top h1{font-size:1.06rem;font-weight:800}.top-sub{font-size:.78rem;color:#DBEAFE}
.tmr-pill{display:flex;align-items:center;gap:8px;background:rgba(255,255,255,.13);border:1px solid rgba(255,255,255,.28);padding:5px 11px;border-radius:999px}
.tmr-num{font-family:Consolas,monospace;font-size:1.25rem;font-weight:900;color:#FEF08A;min-width:58px;text-align:center}.tmr-num.w{color:#FDBA74}.tmr-num.d{color:#FCA5A5}
.tbtn{border:none;background:rgba(255,255,255,.2);color:#fff;padding:4px 9px;border-radius:999px;font-size:.74rem;font-weight:800;cursor:pointer}.tbtn:hover{background:rgba(255,255,255,.35)}
.wrap{max-width:1120px;margin:14px auto 0;padding:0 12px}
.tabs{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin-bottom:14px}@media(max-width:760px){.tabs{grid-template-columns:repeat(2,1fr)}}
.tab{border:1.5px solid var(--bd);background:#fff;color:var(--sd);padding:9px 8px;border-radius:9px;font-size:.8rem;font-weight:800;cursor:pointer}.tab.on{background:var(--navy);color:#fff;border-color:var(--navy)}
.pan{display:none}.pan.on{display:block}
.stage-bar{background:#fff;border:1px solid var(--bd);border-radius:10px;padding:10px 14px;margin-bottom:12px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px}
.nav-pills{display:flex;gap:5px;flex-wrap:wrap;align-items:center}
.dot{width:28px;height:28px;border-radius:7px;border:1px solid var(--bd);background:#F8FAFC;font-size:.76rem;font-weight:800;cursor:pointer;color:var(--sd)}.dot.cur{background:var(--blue);color:#fff;border-color:var(--blue)}.dot.ok{background:#DCFCE7;border-color:#10B981;color:#065F46}.dot.cur.ok{background:var(--teal);color:#fff;border-color:var(--teal)}
.stage{display:grid;grid-template-columns:1.12fr 1fr;gap:14px;align-items:start}@media(max-width:880px){.stage{grid-template-columns:1fr}}
.vis-card{background:#fff;border:1.5px solid var(--bd);border-radius:12px;overflow:hidden;box-shadow:0 2px 8px rgba(15,23,42,.05)}
.vis-head{background:#F8FAFC;padding:10px 14px;border-bottom:1px solid #E2E8F0;display:flex;justify-content:space-between;align-items:center;gap:8px}
.vis-etq{font-size:.76rem;font-weight:800;color:var(--blue);text-transform:uppercase}.vis-tit{font-size:1rem;font-weight:800;color:var(--navy);margin-top:2px}
.vis-img-wrap{padding:10px;background:#fff;text-align:center;border-bottom:1px solid #E2E8F0}.vis-img{max-width:100%;height:auto;border-radius:6px;cursor:zoom-in;border:1px solid #E2E8F0}
.senala-box{background:var(--al);border-top:1px solid #FDE68A;padding:10px 14px;font-size:.86rem;color:#78350F}.senala-box b{color:#92400E}
.mini-grid{display:grid;gap:8px;padding:14px;background:#F8FAFC}.mini-grid.g1{grid-template-columns:1fr}.mini-grid.g2{grid-template-columns:repeat(2,1fr)}.mini-grid.g3{grid-template-columns:repeat(3,1fr)}@media(max-width:600px){.mini-grid.g2,.mini-grid.g3{grid-template-columns:1fr}}
.mbox{background:#fff;border:1.5px solid var(--bd);border-top:4px solid var(--blue);border-radius:8px;padding:10px;font-size:.82rem;text-align:left}.mbox.accent{border-top-color:var(--teal);background:var(--tl)}
.speak-card{background:#fff;border:1.5px solid var(--bd);border-radius:12px;padding:16px;box-shadow:0 2px 8px rgba(15,23,42,.05)}
.speak-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;flex-wrap:wrap;gap:6px}
.sec-tag{background:var(--bl);color:var(--blue);font-family:Consolas,monospace;font-size:.78rem;font-weight:800;padding:3px 10px;border-radius:999px;border:1px solid #BFDBFE}
.hablado p{font-size:1.02rem;color:var(--sd);margin-bottom:11px;padding-left:11px;border-left:3.5px solid var(--blue)}.hablado p b{color:var(--navy)}
.blind-on .hablado{filter:blur(6px);cursor:pointer;user-select:none}.blind-on .hablado.pk{filter:none}
.puente{background:var(--tl);border:1px solid #A7F3D0;border-radius:8px;padding:9px 12px;font-size:.86rem;color:#065F46;margin-top:6px}
.btn{border:1px solid var(--bd);background:#fff;color:var(--sd);padding:7px 13px;border-radius:8px;font-size:.8rem;font-weight:800;cursor:pointer}.bp{background:var(--blue);color:#fff;border-color:var(--blue)}.bt{background:var(--teal);color:#fff;border-color:var(--teal)}.ba{background:var(--amb);color:#fff;border-color:var(--amb)}
.list-item{background:#fff;border:1.5px solid var(--bd);border-radius:11px;padding:14px;margin-bottom:12px;display:grid;grid-template-columns:280px 1fr;gap:14px;align-items:start}@media(max-width:740px){.list-item{grid-template-columns:1fr}}
.list-thumb{width:100%;border-radius:7px;border:1px solid #E2E8F0;cursor:zoom-in}
.rbox{background:linear-gradient(135deg,#0F294A,#1E3A8A);color:#fff;border-radius:11px;padding:16px;margin-bottom:14px;text-align:center}.rnm{font-size:1.45rem;font-weight:900;color:#FDE047;margin:8px 0;min-height:34px}
.qc{background:#fff;border:1.5px solid var(--bd);border-left:4px solid var(--teal);border-radius:10px;padding:12px 14px;margin-bottom:10px}.qt{display:inline-block;font-size:.72rem;font-weight:800;text-transform:uppercase;color:var(--blue);background:var(--bl);padding:2px 8px;border-radius:99px;margin-bottom:5px}.qq{font-size:.94rem;font-weight:800;color:var(--navy);margin-bottom:8px}.qa{display:none;margin-top:8px;padding:10px 12px;background:var(--tl);border:1px solid #A7F3D0;border-radius:7px;font-size:.88rem;color:#064E3B}.qa.op{display:block}
.fg{display:grid;grid-template-columns:repeat(auto-fill,minmax(265px,1fr));gap:10px}.fc{background:#fff;border:1.5px solid var(--bd);border-top:4px solid var(--blue);border-radius:10px;padding:14px;cursor:pointer;min-height:126px;display:flex;flex-direction:column;justify-content:space-between}.fc.fl{background:var(--navy);color:#fff;border-top-color:var(--amb)}.ff{font-size:.9rem;font-weight:800;color:var(--navy)}.fc.fl .ff{display:none}.fb{display:none;font-size:.88rem}.fc.fl .fb{display:block}.fh{font-size:.72rem;color:var(--sm);margin-top:10px;font-weight:700}.fc.fl .fh{color:#FDE047}
.g2{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(max-width:720px){.g2{grid-template-columns:1fr}}.sum{background:#fff;border:1px solid var(--bd);border-top:4px solid var(--navy);border-radius:10px;padding:12px 14px;font-size:.85rem}.sum h3{font-size:.94rem;color:var(--navy);margin-bottom:8px}.sr{display:flex;justify-content:space-between;gap:8px;padding:4px 0;border-bottom:1px dashed #E2E8F0}.sr:last-child{border-bottom:none}.sv{font-family:Consolas,monospace;font-weight:800;color:var(--blue);text-align:right}
.modal{display:none;position:fixed;inset:0;background:rgba(15,23,42,.88);z-index:200;align-items:center;justify-content:center;padding:16px;cursor:zoom-out}.modal.op{display:flex}.modal img{max-width:96vw;max-height:92vh;border-radius:8px;background:#fff}
</style></head><body>
<div class="top"><div class="top-in"><div><h1>Cartón Vivo Osorno — Entrenador Visual con Láminas PPT (10:00)</h1>
<div class="top-sub">Mauricio Vargas · Oliver Muñoz · Josué Jofré | 1 expositor al azar · Todos defienden | Flechas ← → para avanzar</div></div>
<div class="tmr-pill"><span id="tmr" class="tmr-num">10:00</span><button class="tbtn" onclick="sT()">▶</button><button class="tbtn" onclick="pT()">⏸</button><button class="tbtn" onclick="rT()">↺</button><button id="bb" class="tbtn" onclick="tB()">👁️ Ciego: OFF</button></div></div></div>
<div class="wrap">
<div class="tabs">
<button class="tab on" onclick="oT('p-pres',this)">1. Ensayo Visual (1 a 1)</button>
<button class="tab" onclick="oT('p-list',this)">2. Guion Completo (15)</button>
<button class="tab" onclick="oT('p-qa',this)">3. Sorteo + 12 Preguntas</button>
<button class="tab" onclick="oT('p-fc',this)">4. Flashcards Cifras</button>
<button class="tab" onclick="oT('p-map',this)">5. Resumen 1 Vista</button>
</div>
<div id="p-pres" class="pan on"><div class="stage-bar"><div class="nav-pills" id="dots"></div><div class="nav-pills"><button class="btn" onclick="go(-1)">◀ Anterior</button><button class="btn bp" onclick="go(1)">Siguiente ▶</button></div></div><div id="stage" class="stage"></div></div>
<div id="p-list" class="pan"><div id="full-list"></div></div>
<div id="p-qa" class="pan"><div class="rbox"><div style="font-size:.8rem;color:#DBEAFE;font-weight:700;">SIMULADOR DE SALA — ¿QUIÉN SALE A PRESENTAR LOS 10 MINUTOS?</div><div id="ro" class="rnm">Presiona para sortear expositor</div><div class="nav-pills" style="justify-content:center;"><button class="btn ba" onclick="spin()">🎲 Sortear Expositor</button><button class="btn bt" onclick="rq()">🎯 Sortear Pregunta</button></div></div><div id="rqs"></div><div class="nav-pills" style="margin-bottom:10px;"><button class="btn bp" onclick="fQ('Todas',this)">Todas (12)</button><button class="btn" onclick="fQ('Residuo y Terreno',this)">Residuo y Terreno</button><button class="btn" onclick="fQ('Matriz de Impacto',this)">Matriz de Impacto</button><button class="btn" onclick="fQ('Finanzas y SNI 2026',this)">Finanzas y SNI 2026</button><button class="btn" onclick="fQ('VET y Gestión',this)">VET y Gestión</button></div><div id="qc"></div></div>
<div id="p-fc" class="pan"><div id="fc" class="fg"></div></div>
<div id="p-map" class="pan"><div class="g2">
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
<div class="sr"><span>Mayores ganancias</span><span class="sv">Empleo +8, Educ. +8, Curaco +7</span></div>
<div class="sr"><span>Negativos mitigables</span><span class="sv">Salud -8, Aire -4, Ruido -4</span></div></div>
<div class="sum" style="border-top-color:#7C3AED"><h3>4. VET Cognitivo y Recomendaciones</h3>
<div class="sr"><span>Beneficio VET</span><span class="sv">Salud cognitiva Memoria Activa</span></div>
<div class="sr"><span>Método y muestra</span><span class="sv">MVC doble límite · n = 196</span></div>
<div class="sr"><span>Actor Público (R1–R4)</span><span class="sv">Muni 05:30, DAEM, CORFO, SEREMI</span></div>
<div class="sr"><span>Actor Privado (R5–R8)</span><span class="sv">Diseño, <=35% cli., ULagos, REP</span></div></div>
</div></div></div>
<div id="modal" class="modal" onclick="this.classList.remove('op')"><img id="mimg" src=""></div>
<script>
const SL = __SL_JSON__;
const QA = __QA_JSON__;
const FC = __FC_JSON__;
let cur=0,dn=new Set(JSON.parse(localStorage.getItem("cv_v2_done")||"[]")),bl=false,sec=600,iv=null;
function zoomImg(s){document.getElementById("mimg").src=s;document.getElementById("modal").classList.add("op");}
function renderDots(){document.getElementById("dots").innerHTML=SL.map((s,i)=>`<button class="dot ${i===cur?'cur':''} ${dn.has(s.n)?'ok':''}" onclick="jump(${i})" title="${s.etq}">${s.n}</button>`).join("");}
function renderStage(){const s=SL[cur],ok=dn.has(s.n);const vis=s.img?`<div class="vis-img-wrap"><img class="vis-img" src="${s.img}" onclick="zoomImg(this.src)" title="Toca para agrandar"></div>`:(s.mini_html||"");document.getElementById("stage").innerHTML=`<div class="vis-card"><div class="vis-head"><div><div class="vis-etq">${s.etq}</div><div class="vis-tit">${s.tit}</div></div><span class="sec-tag">⏱ ${s.sec}s</span></div>${vis}<div class="senala-box"><b>👉 Qué señalar en la PPT:</b> ${s.senala}</div></div><div class="speak-card ${bl?'blind-on':''}"><div class="speak-hdr"><strong style="color:var(--navy);font-size:.95rem;">🎤 Qué decir en voz alta (fluido)</strong><button class="btn ${ok?'bt':''}" onclick="tD(${s.n})">${ok?'✓ Dominada':'Marcar dominada'}</button></div><div class="hablado" onclick="this.classList.toggle('pk')">${s.hablado.map(p=>`<p>${p}</p>`).join("")}</div><div class="puente"><b>➡ Enlace a la siguiente:</b> ${s.puente}</div></div>`;renderDots();}
function renderList(){document.getElementById("full-list").innerHTML=SL.map(s=>`<div class="list-item"><div><div class="vis-etq">${s.etq} · ⏱ ${s.sec}s</div><div style="font-weight:800;color:var(--navy);margin:3px 0 8px;font-size:.9rem;">${s.tit}</div>${s.img?`<img class="list-thumb" src="${s.img}" onclick="zoomImg(this.src)">`:(s.mini_html||"")}</div><div><div class="senala-box" style="border-radius:7px;margin-bottom:9px;"><b>👉 En pantalla:</b> ${s.senala}</div><div class="hablado">${s.hablado.map(p=>`<p style="font-size:.92rem;">${p}</p>`).join("")}</div><div class="puente"><b>➡ Siguiente:</b> ${s.puente}</div></div></div>`).join("");}
function jump(i){cur=Math.max(0,Math.min(SL.length-1,i));renderStage();}function go(d){jump(cur+d);}
function tD(n){dn.has(n)?dn.delete(n):dn.add(n);localStorage.setItem("cv_v2_done",JSON.stringify([...dn]));renderStage();}
function tB(){bl=!bl;document.getElementById("bb").textContent=bl?"👁️ Ciego: ON":"👁️ Ciego: OFF";renderStage();}
document.addEventListener("keydown",e=>{if(!document.getElementById("p-pres").classList.contains("on"))return;if(e.key==="ArrowRight")go(1);if(e.key==="ArrowLeft")go(-1);});
function rQ(c="Todas"){const l=c==="Todas"?QA:QA.filter(x=>x.cat===c);document.getElementById("qc").innerHTML=l.map((q,i)=>`<div class="qc"><span class="qt">${q.cat}</span><div class="qq">${q.q}</div><button class="btn bt" onclick="tA('a${i}',this)">Ver respuesta (20 seg)</button><div id="a${i}" class="qa">${q.a}</div></div>`).join("");}
function fQ(c,b){b.parentElement.querySelectorAll(".btn").forEach(x=>x.classList.remove("bp"));b.classList.add("bp");rQ(c);}
function tA(id,b){const o=document.getElementById(id).classList.toggle("op");b.textContent=o?"Ocultar":"Ver respuesta (20 seg)";}
function spin(){const nm=["Mauricio Vargas","Oliver Muñoz","Josué Jofré"],o=document.getElementById("ro");let k=0,si=setInterval(()=>{o.textContent="🎲 "+nm[k%3]+"...";if(++k>12){clearInterval(si);o.textContent="🎤 PRESENTA: "+nm[Math.floor(Math.random()*3)].toUpperCase()+" (10:00)";}},70);}
function rq(){const q=QA[Math.floor(Math.random()*QA.length)];document.getElementById("rqs").innerHTML=`<div class="qc" style="border-left-color:var(--amb);background:var(--al)"><span class="qt">${q.cat}</span><div class="qq">${q.q}</div><button class="btn ba" onclick="tA('ar',this)">Revelar respuesta</button><div id="ar" class="qa">${q.a}</div></div>`;}
function rF(){document.getElementById("fc").innerHTML=FC.map((f,i)=>`<div class="fc" onclick="this.classList.toggle('fl')"><div class="ff">${i+1}. ${f[0]}</div><div class="fb"><b>Respuesta exacta:</b><br>${f[1]}</div><div class="fh">Toca para voltear ↻</div></div>`).join("");}
function oT(id,b){document.querySelectorAll(".pan").forEach(p=>p.classList.remove("on"));document.querySelectorAll(".tab").forEach(x=>x.classList.remove("on"));document.getElementById(id).classList.add("on");b.classList.add("on");}
function beep(f=880){try{const c=new(window.AudioContext||window.webkitAudioContext)(),o=c.createOscillator();o.frequency.value=f;o.connect(c.destination);o.start();setTimeout(()=>{o.stop();c.close();},300);}catch(e){}}
function pTm(){const el=document.getElementById("tmr");el.textContent=`${String(Math.floor(sec/60)).padStart(2,"0")}:${String(sec%60).padStart(2,"0")}`;el.className="tmr-num"+(sec<=60?" d":sec<=120?" w":"");}
function sT(){if(iv)return;iv=setInterval(()=>{if(sec>0){sec--;pTm();if(sec===120)beep(660);if(sec===0){beep(980);pT();}}},1000);}
function pT(){clearInterval(iv);iv=null;}function rT(){pT();sec=600;pTm();}
renderStage();renderList();rQ();rF();pTm();
</script></body></html>"""

    html = html.replace("__SL_JSON__", sl_json).replace("__QA_JSON__", qa_json).replace("__FC_JSON__", fc_json)
    open(HTML_OUT, "w", encoding="utf-8").write(html)
    print(f"[OK] Entrenador visual generado: {HTML_OUT} ({os.path.getsize(HTML_OUT)/1024:.1f} KB)")

    env_p = os.path.expanduser("~/.env")
    if os.path.exists(env_p):
        try:
            import dropbox
            env = dict(
                l.strip().replace('"', "").split("=", 1)
                for l in open(env_p, encoding="utf-8")
                if "=" in l and not l.strip().startswith("#")
            )
            dbx = dropbox.Dropbox(
                app_key=env["DROPBOX_APP_KEY"],
                app_secret=env["DROPBOX_APP_SECRET"],
                oauth2_refresh_token=env["DROPBOX_REFRESH_TOKEN"],
                timeout=60,
            )
            dest = "/ESTUDIO_DEFENSA_PROYECTOS_2026/Defensa_10min_CartonVivo_Osorno.html"
            dbx.files_upload(open(HTML_OUT, "rb").read(), dest, mode=dropbox.files.WriteMode.overwrite)
            print(f"[DROPBOX OK] {dest}")
        except Exception as e:
            print(f"[AVISO DROPBOX] {e}")


if __name__ == "__main__":
    main()
