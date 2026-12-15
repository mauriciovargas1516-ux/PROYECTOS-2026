# -*- coding: utf-8 -*-
"""
motor_naturalizador_estilo.py — REVISOR DE ESTILO NATURAL PARA WORD, PDF Y PPTX
Transforma bloques narrativos rigidos (enumeraciones comprimidas, rayas largas,
etiquetas repetitivas y parrafos extensos) en prosa academica fluida de Ingenieria
Comercial, conservando intactas todas las cifras vivas, tablas y normativa SNI 2026.
"""

import re
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def _fmt_clp(v):
    v = float(v)
    if v < 0:
        return f"-${abs(int(round(v))):,}".replace(",", ".")
    return f"${int(round(v)):,}".replace(",", ".")


def _fmt_dec(v, d=2):
    return f"{float(v):,.{d}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _set_arial(run, size_pt=10.5, bold=False, italic=False):
    run.font.name = "Arial"
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("ascii", "hAnsi", "cs"):
        rFonts.set(qn(f"w:{attr}"), "Arial")
    if rPr.find(qn("w:noProof")) is None:
        rPr.append(OxmlElement("w:noProof"))


def _reemplazar_por_parrafos(doc, p_orig, lista_textos):
    if not lista_textos:
        return
    p_orig.text = ""
    p_orig.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_orig.paragraph_format.space_before = Pt(0)
    p_orig.paragraph_format.space_after = Pt(5.5)
    p_orig.paragraph_format.line_spacing = 1.15
    _set_arial(p_orig.add_run(lista_textos[0]), size_pt=10.5)

    anchor = p_orig._p
    for extra in lista_textos[1:]:
        p_new = doc.add_paragraph()
        p_new.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_new.paragraph_format.space_before = Pt(0)
        p_new.paragraph_format.space_after = Pt(5.5)
        p_new.paragraph_format.line_spacing = 1.15
        _set_arial(p_new.add_run(extra), size_pt=10.5)
        anchor.addnext(p_new._p)
        anchor = p_new._p


def _limpiar_signos(texto):
    t = texto.replace(" — ", ", ").replace("—", ", ")
    t = re.sub(r",\s*,", ",", t)
    t = re.sub(r" {2,}", " ", t).strip()
    return t


def naturalizar_informe_word(ruta_word, resultados=None):
    doc = Document(ruta_word)

    if resultados:
        cfg = resultados["cfg"]
        m = resultados["metricas"]
        van_p = _fmt_clp(m["van_privado"])
        tir_p = _fmt_dec(m["tir_privada"], 2)
        pb_p = _fmt_dec(m["payback_privado"], 2)
        van_s = _fmt_clp(m["van_social"])
        tir_s = _fmt_dec(m["tir_social"], 2)
        inv_b = _fmt_clp(m["inv_inicial_bruta"])
        inv_n = _fmt_clp(m["inv_inicial_priv"])
        ct_n = _fmt_clp(m["ct_inicial"])
        dias_ct = int(cfg["DIAS_DESFASE_CT"])
        pers_p = _fmt_clp(m["personal_anual_priv"])
        pers_s = _fmt_clp(m["personal_anual_soc"])
        vp_gei = _fmt_clp(m.get("vp_ext_gei", 3215382))
        gei_a1 = _fmt_clp(m.get("ben_ext_gei_a1", 376955))
        cae_s = _fmt_clp(m.get("cae_social", 66026475))
        ton_a1 = _fmt_dec(cfg["RESIDUO_TON_ANIO_1"], 2)
        ton_u1 = _fmt_dec(resultados["df_cantidades"].loc["Cartón Efectivamente Incorporado (Toneladas)", "Año 1"], 2)
        ton_r1 = _fmt_dec(
            max(0.0, float(cfg["RESIDUO_TON_ANIO_1"]) - float(resultados["df_cantidades"].loc["Cartón Efectivamente Incorporado (Toneladas)", "Año 1"])),
            2,
        )
        u1, u2 = int(cfg["P1_UNIDADES"]), int(cfg["P2_UNIDADES"])
    else:
        van_p, tir_p, pb_p = "$30.394.720", "30,84", "3,75"
        van_s, tir_s = "$102.213.351", "51,25"
        inv_b, inv_n, ct_n, dias_ct = "$16.500.000", "$13.865.545", "$8.895.221", 50
        pers_p, pers_s = "$43.287.216", "$40.807.391"
        vp_gei, gei_a1, cae_s = "$3.215.382", "$376.955", "$66.026.475"
        ton_a1, ton_u1, ton_r1 = "15,00", "10,50", "4,50"
        u1, u2 = 3000, 1500

    u_tot = f"{u1 + u2:,}".replace(",", ".")
    u2_s = f"{u2:,}".replace(",", ".")

    def _es_toc(p):
        return len(p._p.findall(qn("w:hyperlink"))) > 0 or len(p._p.findall(qn("w:fldSimple"))) > 0

    reemplazos = [
        (
            lambda t: t.startswith('El proyecto "Cartón Vivo Osorno" aborda el bajo aprovechamiento'),
            [
                "Cartón Vivo Osorno nace para hacerse cargo de un problema cotidiano del centro de la ciudad: las cajas de cartón corrugado limpio que el comercio deja en la vereda cada mañana y que terminan mezcladas con la basura domiciliaria camino al vertedero. El proyecto se evalúa a 10 años y plantea instalar un taller de 140 m2 en el Sector Industrial de Ovejería para retirar ese material antes de que pase el camión municipal (entre las 06:00 y 07:00 AM) y convertirlo en juegos didácticos infantiles y kits cognitivos para personas mayores.",
            ],
        ),
        (
            lambda t: t.startswith("El suministro inicial proviene de 6 locales comerciales"),
            [
                f"En terreno se levantaron 6 locales de calle Eleuterio Ramírez que entregan 50 kg diarios, equivalentes a 1.250 kg al mes y {ton_a1} toneladas durante el primer año. Al pasar por planta, un 70% ({ton_u1} t) entra a los productos y el 30% restante ({ton_r1} t entre descarte de recepción y retazos de corte) se compacta y entrega con certificado de trazabilidad a un reciclador autorizado bajo la Ley REP. Para los 10 años se proyectó un crecimiento moderado de 3,0% anual, contrastado también con un escenario estancado (0%).",
            ],
        ),
        (
            lambda t: t.startswith("Para mitigar el riesgo de licitaciones públicas, la estrategia comercial"),
            [
                "Para no depender de ganar una sola licitación estatal, la línea escolar reparte sus ventas entre colegios y jardines privados o subvencionados (45%), Mercado Público y Compra Ágil (30%) y venta directa en librerías locales y familias (25%), sumando convenios con hogares y familias en el segmento de personas mayores. En los costos se consideró el sueldo mínimo vigente ($553.553) con 6,5% de leyes sociales del empleador en toda la planilla, junto con $250.000 mensuales con IVA para diseño y renovación anual de matrices.",
            ],
        ),
        (
            lambda t: t.startswith("Bajo un criterio metodológico unificado SNI 2026, con inversión inicial"),
            [
                f"Con una inversión inicial de {inv_b} con IVA ({inv_n} netos) y un capital de trabajo de {ct_n} estimado para {dias_ct} días de desfase, la evaluación privada al 12,0% arroja un VAN de {van_p}, una TIR de {tir_p}% y un plazo de recuperación de {pb_p} años.",
                f"En la evaluación social bajo normativa SNI 2026 (tasa social de 5,5%, factores de mano de obra 0,97, 0,95 y 0,91, ahorro municipal en Curaco y externalidad positiva por emisiones GEI evitadas a $71.801 por tonelada de CO2e sobre el 70% útil), el VANS sube a {van_s}, la TIRS llega a {tir_s}% y el CAE de costos se sitúa en {cae_s} al año.",
            ],
        ),
        (
            lambda t: t.startswith("Este apartado delimita exclusivamente el diagnóstico del residuo"),
            [
                "En este punto se analiza únicamente el residuo, es decir, el cartón corrugado comercial seco y limpio (la demanda de los juegos se revisa aparte en la Sección 2). La tasa proyectada de 3,0% anual acompaña de forma prudente el ritmo del comercio regional en Los Lagos y equivale a sumar unos dos comercios vecinos a lo largo de los diez años, quedando contrastada frente a un escenario sin crecimiento (0%) en la sensibilidad:",
            ],
        ),
        (
            lambda t: t.startswith("Se construyó una matriz de doble entrada tipo Leopold simplificada"),
            [
                "Para evaluar los efectos ambientales y sociales del manejo del cartón se armó una matriz tipo Leopold simplificada que cruza 11 factores del medio físico y socioeconómico con las 5 actividades principales del proyecto. Cada celda registra la magnitud (M, de 1 a 3 según alcance y reversibilidad) junto a la incidencia (I, con +1 si es favorable, 0 si no aplica y -1 si es desfavorable).",
                "De las 55 interacciones revisadas, 22 resultan positivas, 17 negativas y 16 neutras, logrando un balance neto de +19 puntos frente a -10 en la situación sin proyecto (una mejora de 29 puntos). Los efectos negativos se concentran en salud y seguridad laboral (-8), calidad del aire local (-4) y ruido (-4), todos acotados y mitigables con protecciones de maquinaria, EPP bajo Ley 16.744, aspiración de polvo en corte, tintas al agua EN-71 y retiro temprano entre las 05:30 y 06:15 AM.",
            ],
        ),
        (
            lambda t: t.startswith("Estrategia Evolutiva de Cartera (Horizonte 10 años"),
            [
                "Como en un plazo de 10 años cambian los intereses y diseños de los materiales didácticos, la cartera se organiza en dos etapas. Durante la fase piloto (Años 1 a 3) se trabaja con una línea base fija de sets escolares alineados al currículum y kits cognitivos estándar, lo que ordena la producción, amortiza los troqueles y consolida los primeros ingresos.",
                "Desde el Año 4 se abre una línea a pedido asesorada por kinesiólogos, fonoaudiólogos, terapeutas ocupacionales y geriatras, apoyada en un convenio con la Universidad de Los Lagos para renovar prototipos sin perder la línea base.",
            ],
        ),
        (
            lambda t: t.startswith("Proyección de demanda de juegos (Años 1 al"),
            [
                f"Usando una expansión comercial conservadora de 3,0% anual, acorde al movimiento del comercio regional y la entrada gradual de nuevos clientes en la provincia, las ventas proyectadas pasan de {u_tot} unidades en el Año 1 a 5.871 unidades en el Año 10. El detalle anual aparece en la Sección 5.a y el escenario sin crecimiento (0%) se evalúa en la Sección 8.3.",
            ],
        ),
        (
            lambda t: t.startswith("Con el fin de respaldar empíricamente la disposición a pagar"),
            [
                "Para respaldar la disposición a pagar, los juegos más valorados y las condiciones de compra de cada canal se preparó una encuesta a demandantes y una pauta de entrevistas para actores locales.",
                "Las Tablas 2.3 y 2.4 reúnen el levantamiento presencial en los seis locales de Eleuterio Ramírez, las consultas exploratorias a jardines y centros de adulto mayor, y la estimación conservadora adoptada para el Centro de Acopio de Rahue Bajo (Calle Chillán), donde tras varios llamados y una visita sin atención no fue posible ubicar al encargado, por lo que se usaron referencias comunales normales basadas en SINADER (la pauta completa está en el Anexo 1):",
            ],
        ),
        (
            lambda t: t.startswith("Memoria Técnica del Balance de Masa (70% útil"),
            [
                "La Tabla 3.1 muestra paso a paso cómo se llega al 70% de fibra útil a partir de las mermas que ocurren en la selección inicial y durante el troquelado:",
            ],
        ),
        (
            lambda t: t.startswith("Aseguramiento de Calidad Visual, Funcional y Renovación de Diseños:"),
            [
                "Un riesgo frecuente en productos hechos con material reciclado es que queden con aspecto artesanal o pierdan vigencia con el tiempo. Para evitarlo, el presupuesto destina $250.000 mensuales con IVA (Nota 4) a diseño gráfico y pedagógico externo junto con renovación anual de matrices, cuidando las terminaciones y la ergonomía de cada línea.",
            ],
        ),
        (
            lambda t: t.startswith("Macrolocalización: comuna de Osorno"),
            [
                "El proyecto se localiza en la comuna de Osorno, centro comercial y educacional con salida directa a la Ruta 5 Sur y cercano al eje donde se recoge el cartón. En la microlocalización se optó por arrendar un galpón industrial de 140 m2 en el Sector Industrial de Ovejería, ubicado a 3,2 km (unos 10 minutos en furgón) de calle Eleuterio Ramírez.",
                "Frente a ubicarse en el centro urbano, Ovejería ofrece uso de suelo industrial compatible con el plan regulador, conexión trifásica Saesa para la troqueladora, carga y descarga sin congestión y un arriendo mucho más conveniente ($450.000 mensuales exentos frente a más de $950.000 en el centro).",
            ],
        ),
        (
            lambda t: t.startswith("Marco Legal y Normativo:"),
            [
                "En el plano legal y sanitario, la empresa se constituirá como SpA con inicio de actividades en el SII bajo Régimen Pro Pyme General (Circular N° 53/2025) y patente industrial en la Municipalidad de Osorno. Para comercializar material infantil, los productos deben cumplir el D.S. N° 114/2005 del MINSAL sobre seguridad de juguetes y emplear tintas al agua certificadas EN-71.",
                "En materia ambiental y laboral, el 30% de recortes sobrantes se entrega con certificado de recepción a un gestor autorizado conforme a la Ley REP (Ley N° 20.920). Los contratos del personal se rigen por el Código del Trabajo respetando el sueldo mínimo legal ($553.553) y pagando todas las leyes sociales de cargo del empleador (cesantía, SIS, mutualidad Ley 16.744 y aporte previsional).",
            ],
        ),
        (
            lambda t: t.startswith("La empresa operará como Sociedad por Acciones (SpA)"),
            [
                "La operación funcionará como Sociedad por Acciones (SpA) en Régimen Pro Pyme General (25% de impuesto a la renta). El equipo está compuesto por 5 trabajadores (Nota 6) con sueldos que parten desde el mínimo legal vigente ($553.553 bruto para operarios) y suman un 6,5% de leyes sociales de cargo del empleador (cesantía 2,40%, SIS 1,54%, mutualidad Ley 16.744 0,93% y aporte previsional 1,63%), con gratificación legal sujeta a utilidades líquidas según el Art. 47 del Código del Trabajo.",
                f"Al llevar esta planilla a precios sociales con los factores oficiales SNI 2026 (MOC 0,97, MOSC 0,95 y MONC 0,91), el costo anual pasa de {pers_p} en la evaluación privada a {pers_s} en la evaluación social (Tabla 4.1):",
            ],
        ),
        (
            lambda t: t.startswith("Justificación de la escala de inversión inicial:"),
            [
                f"La inversión inicial de {inv_b} con IVA ({inv_n} netos) se mantiene acotada porque el taller parte de forma modular: se arrienda el galpón y se externaliza el flete matutino, evitando comprar inmueble o vehículo propio. A esto se suma una reinversión programada en el Año 5 por $5.042.016 netos para renovar guillotina, matrices y equipo de impresión.",
            ],
        ),
        (
            lambda t: t.startswith("En bienes importados (troqueladora y equipo de serigrafía)"),
            [
                "Como la troqueladora y el equipo de serigrafía son importados, al pasar a precios sociales se descuenta el arancel del 6% (transferencia al fisco) y se aplica el factor de divisa SNI 2026 de 1,00. Esto rebaja la inversión social en $508.958 en el Año 0 y en $104.646 en el Año 5; incluso probando una divisa de 1,04, el VANS solo bajaría $374.862 sin alterar la decisión.",
                f"Además se valoró una externalidad ambiental positiva: al desviar cartón de Curaco se evita su descomposición anaeróbica y la emisión de metano. Aplicando un factor conservador de 0,5 tCO2e por tonelada solo sobre el 70% incorporado (60,19 tCO2e en 10 años) y el Precio Social del Carbono oficial MDSF/SNI 2026 de $71.801 por tonelada, esta externalidad aporta {gei_a1} en el Año 1 y {vp_gei} en valor presente al 5,5%.",
            ],
        ),
        (
            lambda t: t.startswith("3. Alto impacto social bajo normativa SNI 2026:"),
            [
                f"3. Alto impacto social bajo SNI 2026: descontado a la Tasa Social de Descuento de 5,5%, el VANS alcanza {van_s} y la TIRS llega a {tir_s}%, respaldando la conveniencia económica, social y ambiental de la iniciativa para Osorno.",
                "La estimación conservadora adoptada al no lograr contacto presencial con el acopio de Rahue Bajo (aprox. 180 t/año locales y aprox. 640 t/año de excedente comunal hacia Curaco) confirma que el taller necesita solo el 2,34% del excedente urbano y que su 30% de retazos (4,50 t/año) puede ser absorbido sin fricción por gestores Ley REP.",
            ],
        ),
        (
            lambda t: t.startswith("Beneficio identificado: la evaluación social cuantifica ventas"),
            [
                f"La evaluación social ya considera las ventas, el ahorro municipal en Curaco y las emisiones GEI evitadas, pero deja fuera un beneficio importante sin precio de mercado: el aporte a la salud cognitiva y autonomía de las personas mayores que usan el Kit 'Memoria Activa' ({u2_s} kits al año). Para estimarlo se propone el marco del Valor Económico Total (VET), que reúne valores de uso directo, uso indirecto, opción, legado y existencia:",
            ],
        ),
        (
            lambda t: t.startswith("Procedimiento metodológico propuesto (Valoración Contingente"),
            [
                "La propuesta combina Valoración Contingente en formato referéndum de doble límite con costo evitado para el uso indirecto. Primero se delimita la población objetivo en Osorno con base en el Censo 2024 del INE, integrando personas de 60 años o más que participan en ELEAM y clubes, sus cuidadores y una muestra de población general para los valores de no uso.",
                "Luego se arma el cuestionario con un escenario claro del kit y un vehículo de pago realista (compra anual o aporte comunal), calibrando los montos con un piloto de 30 encuestas entre $5.000 y $25.000 anuales. Para el estudio definitivo se plantea un muestreo estratificado con 95% de confianza, 7% de margen de error y p = 0,5, lo que exige al menos 196 encuestas.",
                "Con esos datos se calcula la disposición a pagar (DAP) media mediante un modelo Logit (-α/β) controlando por ingreso, edad y cercanía con personas mayores, mientras que el uso indirecto se estima con el costo evitado de horas de terapia ocupacional y cuidado informal a precio social. También se incluye un test de alcance, recordatorio presupuestario y 'cheap talk' para acotar el sesgo hipotético. Por prudencia, este VET todavía no se suma al flujo, dejando el VANS actual como un piso conservador.",
            ],
        ),
        (
            lambda t: t.startswith("Recomendaciones para el Actor Público: R1."),
            [
                "Desde el sector público existen cuatro medidas concretas que facilitarían la puesta en marcha y el crecimiento del proyecto en Osorno:",
                "R1. Municipalidad de Osorno y Dirección de Medio Ambiente: facilitar una ventana simple de segregación en origen en calle Eleuterio Ramírez entre 05:30 y 06:15 AM, coordinada con el paso del camión recolector, reconociendo el ahorro que genera desviar cartón de Curaco.",
                "R2. DAEM, SLEP y compradores públicos: sumar criterios de economía circular y producción local en Compra Ágil y licitaciones SEP de material didáctico, con plazos de pago acordes a una pyme.",
                "R3. CORFO, Sercotec y Gobierno Regional de Los Lagos: apoyar con cofinanciamiento la maquinaria y el capital de trabajo inicial, dado que la inversión de $16.500.000 con IVA es baja frente al retorno social obtenido.",
                "R4. SEREMI de Salud y Medio Ambiente: acompañar el cumplimiento del D.S. N° 114 / EN-71 y la trazabilidad formal bajo Ley REP.",
            ],
        ),
        (
            lambda t: t.startswith("Recomendaciones para el Actor Privado: R5."),
            [
                "Por el lado privado, la continuidad del taller se sostiene en cuatro tareas operativas:",
                "R5. Operador del taller (SpA de triple impacto o fundación): cerrar los convenios de retiro con los 6 comercios, sostener la partida de $250.000 mensuales en diseño y calidad para no competir bajando precios (una baja de 15% vuelve negativo el VAN privado) y mantener un tope máximo de 35% de ventas por comprador.",
                "R6. Comercios generadores del centro: suscribir acuerdos gratuitos de acopio seco en bodega antes del paso municipal, ordenando el manejo diario de sus embalajes.",
                "R7. Universidad de Los Lagos y especialistas (kinesiólogos y terapeutas): colaborar en el rediseño de prototipos desde el Año 4 y apoyar el levantamiento en terreno del estudio VET propuesto.",
                "R8. Gestor autorizado Ley REP: asegurar el retiro periódico y la emisión de certificados mensuales por el 30% de fracción residual (4,50 t/año en el Año 1).",
            ],
        ),
        (
            lambda t: t.startswith("Perfil del Operador Óptimo"),
            [
                "Como el proyecto es rentable en lo privado y genera un impacto social alto, calza bien con una SpA local de triple impacto (tipo Empresa B) o una fundación de economía circular vinculada a la Universidad de Los Lagos.",
                "Quien asuma la operación debe enfocarse en cuatro frentes: formalizar los convenios matutinos y la entrega de recortes al gestor Ley REP; coordinar con especialistas y la ULagos la renovación de juegos desde el Año 4; postular a fondos como CORFO o Sercotec junto con licitaciones de Mercado Público; y resguardar la liquidez manteniendo la venta directa a colegios privados y retail local.",
            ],
        ),
        (
            lambda t: t.startswith("La Matriz de Marco Lógico (Tabla 11.1) se deriva directamente"),
            [
                "La Matriz de Marco Lógico (Tabla 11.1) se construye directamente desde el Árbol de Objetivos de la Figura 2. Siguiendo las reglas del curso, en el nivel de Fin no se colocan indicadores, medios de verificación ni supuestos, y en el nivel de Actividades se anota solo el presupuesto desglosado del proyecto sin supuestos:",
            ],
        ),
        (
            lambda t: t.startswith("Pauta de entrevista semiestructurada (15 minutos):"),
            [
                "La entrevista semiestructurada dura alrededor de 15 minutos y cubre seis preguntas guía según el actor consultado: volumen semanal de cajas limpias y horario de descarte en el caso de los comercios; tipo de material didáctico o terapéutico que renuevan cada año; atributos clave de durabilidad, diseño y seguridad; rango de precio aceptable frente a juegos de madera o plástico; mecanismo habitual de compra y plazo de pago; y disposición a evaluar un prototipo piloto.",
            ],
        ),
    ]

    cambios = 0
    for p in list(doc.paragraphs):
        if _es_toc(p):
            continue
        t = p.text.strip()
        if not t:
            continue
        matched = False
        for pred, nuevos in reemplazos:
            if pred(t):
                _reemplazar_por_parrafos(doc, p, nuevos)
                cambios += 1
                matched = True
                break
        if not matched and ("—" in t):
            _reemplazar_por_parrafos(doc, p, [_limpiar_signos(t)])
            cambios += 1

    doc.save(ruta_word)
    return cambios


def naturalizar_pptx(ruta_pptx):
    from pptx import Presentation
    prs = Presentation(ruta_pptx)
    reemplazos_txt = [
        (" — ", ", "),
        ("—", ", "),
        ("respaldado con una línea base exploratoria conservadora", "con base en consultas exploratorias locales"),
        ("Este hallazgo confirma que la clave financiera no está en abaratar precios", "Esto muestra que la clave no está en bajar precios"),
    ]
    tocados = 0
    for slide in prs.slides:
        for shape in slide.shapes:
            if not shape.has_text_frame:
                continue
            for p in shape.text_frame.paragraphs:
                for run in p.runs:
                    orig = run.text
                    nuevo = orig
                    for old, new in reemplazos_txt:
                        if old in nuevo:
                            nuevo = nuevo.replace(old, new)
                    if nuevo != orig:
                        run.text = nuevo
                        tocados += 1
    prs.save(ruta_pptx)
    return tocados
