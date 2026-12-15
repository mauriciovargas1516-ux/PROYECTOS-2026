#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
motor_presentacion_cartonvivo.py — GENERADOR DE PRESENTACION PPTX ULAGOS (SIN APUNTES EN EL ZIP)
Nivelado con DESARROLLO-Y-GESTION-TERRITORIAL-2026:
  - Detecta plantilla oficial ULagos (.pptx) en local o en Dropbox (/ULAGOS), con respaldo 16:9 limpio.
  - Compila 12 laminas con explicaciones conceptuales fluidas, cifras concretas y notas de orador.
  - Jamas guarda ni empaqueta archivos .txt de apuntes de defensa dentro de la carpeta o ZIP de entrega.
"""

import os
import sys
import copy
import shutil
import zipfile
import tempfile
import subprocess
import importlib.util

from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TPL_DIR = os.path.join(BASE_DIR, "ulagos_tpl")
AUTORES_STR = "Mauricio Vargas, Oliver Muñoz y Josué Jofré"

NAVY = RGBColor(15, 41, 74)
BLUE_ULA = RGBColor(0, 84, 159)
TEAL = RGBColor(15, 118, 110)
SLATE_DK = RGBColor(15, 23, 42)
SLATE_MD = RGBColor(51, 65, 85)
ICE_BG = RGBColor(241, 245, 249)
GREEN_BG = RGBColor(240, 253, 244)
BORDER_GR = RGBColor(203, 213, 225)
WHITE = RGBColor(255, 255, 255)
AMBER = RGBColor(217, 119, 6)


def _fmt_clp(val):
    v = float(val)
    if v < 0:
        return f"-${abs(int(round(v))):,}".replace(",", ".")
    return f"${int(round(v)):,}".replace(",", ".")


def _fmt_dec(val, dec=2):
    return f"{float(val):,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _cargar_mod(nombre, archivo):
    ruta = os.path.join(BASE_DIR, archivo)
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[nombre] = mod
    spec.loader.exec_module(mod)
    return mod


def _conectar_dbx():
    env_p = os.path.expanduser("~/.env")
    if not os.path.exists(env_p):
        return None
    try:
        import dropbox
        env = dict(
            l.strip().replace('"', "").split("=", 1)
            for l in open(env_p, encoding="utf-8")
            if "=" in l and not l.strip().startswith("#")
        )
        return dropbox.Dropbox(
            app_key=env["DROPBOX_APP_KEY"],
            app_secret=env["DROPBOX_APP_SECRET"],
            oauth2_refresh_token=env["DROPBOX_REFRESH_TOKEN"],
            timeout=90,
        )
    except Exception:
        return None


def detectar_plantilla_ppt_ulagos(sin_dbx=False):
    os.makedirs(TPL_DIR, exist_ok=True)
    if not sin_dbx:
        dbx = _conectar_dbx()
        if dbx is not None:
            try:
                res = dbx.files_list_folder("/ULAGOS")
                for e in res.entries:
                    if e.name.lower().endswith(".pptx"):
                        dst = os.path.join(TPL_DIR, e.name)
                        _, resp = dbx.files_download(e.path_lower)
                        open(dst, "wb").write(resp.content)
            except Exception:
                pass

    for carpeta in (BASE_DIR, TPL_DIR):
        if not os.path.isdir(carpeta):
            continue
        cands = [
            f for f in sorted(os.listdir(carpeta))
            if f.lower().endswith(".pptx")
            and ("plantilla" in f.lower() or "blanco" in f.lower() or "ulagos" in f.lower())
        ]
        if cands:
            return os.path.join(carpeta, cands[0])
    return None


def _limpiar_metadatos(prs, titulo):
    cp = prs.core_properties
    cp.author = AUTORES_STR
    cp.last_modified_by = AUTORES_STR
    cp.title = titulo
    cp.subject = "Evaluación Integrada de Proyectos - Ingeniería Comercial ULagos"
    cp.comments = ""
    cp.category = ""
    cp.keywords = ""


def _remove_slide(prs, idx):
    sldIdLst = prs.slides._sldIdLst
    sldId = sldIdLst[idx]
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)


def _limpiar_placeholders(slide):
    for sh in list(slide.shapes):
        sh._element.getparent().remove(sh._element)


def _add_rect(slide, x, y, w, h, fill_rgb, line_rgb=None, line_pt=1.0, rounded=False):
    sh = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Cm(x), Cm(y), Cm(w), Cm(h),
    )
    if rounded:
        try:
            sh.adjustments[0] = 0.04
        except Exception:
            pass
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if line_rgb is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line_rgb
        sh.line.width = Pt(line_pt)
    return sh


def _add_textbox(slide, x, y, w, h, lines, font_size=11, bold=False, color=SLATE_DK, align=PP_ALIGN.LEFT, bullet=False, space_after=3):
    tb = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Cm(0.18)
    tf.margin_top = tf.margin_bottom = Cm(0.06)
    for idx, txt in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        run = p.add_run()
        run.text = (f"• {txt}" if bullet else str(txt))
        run.font.name = "Calibri"
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb


def _set_notes(slide, texto):
    try:
        slide.notes_slide.notes_text_frame.text = texto
    except Exception:
        pass


def construir_presentacion_cartonvivo(resultados, carpeta_destino, escenarios_sens=None, sin_dbx=True):
    cfg = resultados["cfg"]
    m = resultados["metricas"]
    tp = float(cfg["TASA_DESCUENTO_PRIVADA"]) * 100.0
    ts = float(cfg["TASA_DESCUENTO_SOCIAL"]) * 100.0
    crec = float(cfg["TASA_CRECIMIENTO"]) * 100.0
    dias_ct = int(cfg["DIAS_DESFASE_CT"])
    ton_a1 = float(cfg["RESIDUO_TON_ANIO_1"])
    ton_u1 = float(resultados["df_cantidades"].loc["Cartón Efectivamente Incorporado (Toneladas)", "Año 1"])
    ton_r1 = max(0.0, ton_a1 - ton_u1)
    u1, u2 = int(cfg["P1_UNIDADES"]), int(cfg["P2_UNIDADES"])
    brecha_mm = (float(m["van_social"]) - float(m["van_privado"])) / 1e6

    mod3 = _cargar_mod("script3_josue_ppt", "3_integrador_arboles_y_pauta_josue.py")
    if escenarios_sens is None:
        escenarios_sens = [
            {"van_p": -23316792, "tir_p": -2.03, "van_s": 9495844, "tir_s": 9.66},
            {"van_p": 734918, "tir_p": 12.42, "van_s": 50527962, "tir_s": 26.28},
            {"van_p": m["van_privado"], "tir_p": m["tir_privada"], "van_s": m["van_social"], "tir_s": m["tir_social"]},
            {"van_p": 1337363, "tir_p": 13.24, "van_s": 39602727, "tir_s": 33.14},
        ]

    tmp_img_dir = tempfile.mkdtemp(prefix="ppt_imgs_cv_")
    rutas_img = mod3.generar_diagramas_josue(tmp_img_dir, resultados_vivos=resultados, escenarios_sens=escenarios_sens)
    import motor_pauta_final_ra2 as _mpf
    rutas_img["matriz_impacto"] = _mpf.generar_grafico_matriz_impacto(os.path.join(tmp_img_dir, "fig_matriz_impacto.png"))

    ppt_tpl = detectar_plantilla_ppt_ulagos(sin_dbx=sin_dbx)
    usa_tpl = bool(ppt_tpl and os.path.exists(ppt_tpl))
    if usa_tpl:
        prs = Presentation(ppt_tpl)
        while len(prs.slides) > 1:
            _remove_slide(prs, len(prs.slides) - 1)
        s1 = prs.slides[0]
        _limpiar_placeholders(s1)
        lay_blank = prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[-1]
    else:
        prs = Presentation()
        prs.slide_width = Cm(25.4)
        prs.slide_height = Cm(14.287)
        s1 = prs.slides.add_slide(prs.slide_layouts[6])
        lay_blank = prs.slide_layouts[6]

    _limpiar_metadatos(prs, f"Evaluación Privada y Social: {cfg['NOMBRE_PROYECTO']}")
    W, H = prs.slide_width.cm, prs.slide_height.cm
    if not usa_tpl:
        _add_rect(s1, 0, 0, W, H, WHITE)
        _add_rect(s1, 0, 0, 1.1, H, BLUE_ULA)

    # LAMINA 1: PORTADA
    _add_rect(s1, 4.2, 1.6, 19.6, 0.12, BLUE_ULA)
    _add_textbox(s1, 4.2, 1.9, 19.6, 0.75, ["Ingeniería Comercial  |  Evaluación Integrada de Proyectos (FDIC26)"], font_size=12, bold=True, color=BLUE_ULA, space_after=0)
    _add_textbox(s1, 4.2, 2.8, 19.6, 3.2, [f"{cfg['NOMBRE_PROYECTO']}: Valorización de Cartón Comercial del Eje Eleuterio Ramírez"], font_size=24, bold=True, color=NAVY, space_after=4)
    _add_textbox(s1, 4.2, 6.2, 19.6, 1.6, ["Manufactura local de material didáctico infantil y kits cognitivos para personas mayores en Osorno — Evaluación Privada y Social SNI 2026"], font_size=13, color=SLATE_MD, space_after=4)
    _add_rect(s1, 4.2, 8.5, 19.6, 2.6, ICE_BG, line_rgb=BORDER_GR, line_pt=0.9, rounded=True)
    _add_textbox(s1, 4.6, 8.8, 18.8, 2.1, [f"Integrantes: {AUTORES_STR}", f"Docente guía: {cfg['DOCENTE']}   |   Universidad de Los Lagos, Campus Osorno   |   Diciembre de 2026"], font_size=12, bold=True, color=SLATE_DK, space_after=6)
    _set_notes(s1, "Lámina 1 (20 seg). Presentar Cartón Vivo Osorno, el equipo y el objetivo de la evaluación privada y social SNI 2026.")

    def _nueva(sub_sup, titulo, nota=""):
        sl = prs.slides.add_slide(lay_blank)
        _limpiar_placeholders(sl)
        if not usa_tpl:
            _add_rect(sl, 0, 0, W, H, WHITE)
            _add_rect(sl, 0, 0, 0.75, H, BLUE_ULA)
        _add_textbox(sl, 1.5, 0.26, 19.4, 0.45, [sub_sup], font_size=10, bold=True, color=BLUE_ULA, space_after=0)
        _sz_tit = 12.4 if len(str(titulo)) > 72 else (13.4 if len(str(titulo)) > 58 else 14.5)
        _add_textbox(sl, 1.5, 0.72, 19.4, 1.06, [titulo], font_size=_sz_tit, bold=True, color=NAVY, space_after=0)
        _add_rect(sl, 1.5, 1.88, 22.8, 0.07, AMBER)
        if nota:
            _set_notes(sl, nota)
        return sl

    def _lamina_img(sub_sup, titulo, img_key, bullets, nota):
        sl = _nueva(sub_sup, titulo, nota)
        _add_rect(sl, 1.5, 2.02, 22.8, 8.15, WHITE, line_rgb=BORDER_GR, line_pt=0.8)
        sl.shapes.add_picture(rutas_img[img_key], Cm(1.8), Cm(2.12), width=Cm(22.2), height=Cm(7.95))
        _add_rect(sl, 1.5, 10.35, 22.8, 3.45, ICE_BG, line_rgb=BLUE_ULA, line_pt=0.8, rounded=True)
        _add_textbox(sl, 1.8, 10.45, 22.2, 3.25, bullets, font_size=9.2, color=SLATE_DK, bullet=True, space_after=2.5)
        return sl

    _lamina_img(
        "1. Diagnóstico del Problema (Enfoque Residuo)",
        "Alto descarte de cartón corrugado comercial hacia el Vertedero Provincial de Curaco",
        "arbol_problemas",
        [
            "El problema se formula estrictamente desde el residuo (CEPAL N° 39): cada mañana el comercio del eje Eleuterio Ramírez descarta cartón limpio a la vereda y, entre las 06:00 y 07:00 AM, el camión municipal lo mezcla con basura domiciliaria rumbo al Vertedero de Curaco.",
            f"Solo en 6 locales catastrados se pierden 50 kg diarios (1.250 kg al mes o {_fmt_dec(ton_a1,2)} toneladas al año), un volumen de fibra limpia que hoy acorta la vida útil del relleno sanitario y le cuesta al municipio $48.000 c/IVA por cada tonelada enterrada.",
            "La brecha no es falta de material, sino ausencia de recolección selectiva temprana, capacidad local de transformación industrial y trazabilidad formal bajo la Ley REP.",
        ],
        "Lámina 2 (50 seg). Enfatizar que el Árbol de Problemas se centra en el residuo y no en la ausencia de un producto.",
    )

    _lamina_img(
        "2. Árbol de Objetivos y Selección de Alternativa",
        "Espejo positivo de medios-fines y elección de Manufactura Local Integrada (Alt. C)",
        "arbol_objetivos",
        [
            "Al invertir el diagnóstico en un árbol de objetivos surgen tres medios complementarios: retiro matutino antes del camión municipal (M1), manufactura local con estándar industrial y diseño continuo (M2) y canales diversificados con trazabilidad REP (M3).",
            "Frente al acopio simple de bajo margen (Alt. A), los talleres manuales sin estandarización (Alt. B) o una planta de pulpa sobredimensionada (Alt. D), la Alternativa C captura el mayor valor agregado y empleo formal dentro de Osorno.",
            f"El horizonte de {cfg['HORIZONTE_ANIOS']} años evita apostar a ciegas por tendencias lejanas: los años 1 a 3 operan como fase piloto con cartera base estable y, desde el año 4, se abre una línea a pedido junto a especialistas y la Universidad de Los Lagos.",
        ],
        "Lámina 3 (50 seg). Explicar cómo la Alternativa C integra los tres medios directos.",
    )

    _lamina_img(
        "3. Diagnóstico del Residuo y Balance de Masa (70% / 30%)",
        f"Oferta recuperable ({_fmt_dec(ton_a1,2)} t/año) frente a fibra útil ({_fmt_dec(ton_u1,2)} t) y fracción residual REP ({_fmt_dec(ton_r1,2)} t)",
        "balance_carton",
        [
            f"No todo el cartón recogido sirve para fabricar juegos: de las {_fmt_dec(ton_a1,2)} toneladas del Año 1, un 12% se descarta al ingreso por humedad matutina o grapas (1,80 t) y un 18% corresponde al borde sobrante del troquelado (2,70 t), logrando {_fmt_dec(ton_u1,2)} toneladas de fibra útil (70%).",
            f"Ese 30% restante ({_fmt_dec(ton_r1,2)} t/año) jamás vuelve a la basura: se compacta en planta y se entrega con certificado de recepción a un reciclador autorizado, asegurando circularidad completa y trazabilidad bajo la Ley REP N° 20.920.",
            f"La proyección crece a un ritmo prudente de {_fmt_dec(crec,1)}% anual —equivalente a sumar apenas 1 o 2 comercios vecinos por año— y además se somete a prueba frente a un escenario completamente estancado (0%) en el análisis de sensibilidad.",
        ],
        "Lámina 4 (45 seg). Explicar el balance de masa real (70%/30%) y la trazabilidad Ley REP.",
    )

    _lamina_img(
        "4. Matriz de Impactos del Residuo (Leopold M / I)",
        "Balance neto de +19 puntos (vs. -10 sin proyecto: mejora de +29 pts) en 11 factores × 5 actividades",
        "matriz_impacto",
        [
            "Matriz Leopold simplificada de 11 factores físicos/socioeconómicos × 5 actividades (55 interacciones: 22 positivas, 17 negativas y 16 neutras) con Incidencia I (+1/0/-1) y Magnitud M (1 a 3 por alcance y reversibilidad).",
            "Los factores más beneficiados son empleo local (+8), educación y cultura ambiental (+8) y vida útil del Vertedero de Curaco (+7), impulsados por retiro selectivo (+8) y gestión REP (+7).",
            "Los impactos negativos —salud laboral (-8), aire local (-4) y ruido (-4)— se mitigan con protecciones de maquinaria/EPP (Ley 16.744), aspiración de polvo, tintas al agua EN-71 y retiro matutino 05:30–06:15.",
        ],
        "Lámina Matriz de Impactos (50 seg). Explicar +19 vs -10, qué gana más y las medidas de mitigación.",
    )

    _lamina_img(
        "5. Estudio de Mercado, Productos y Diversificación de Canales",
        f"Dos líneas concretas ({u1+u2:,} unidades Año 1) con canales diversificados sin riesgo estatal único".replace(",", "."),
        "prototipos_productos",
        [
            f"Las {_fmt_dec(ton_u1,2)} toneladas útiles se transforman en {u1+u2:,} productos al año (unos 15 diarios): {u1:,} Sets Escolares 'Armando Osorno' (2,5 kg a {_fmt_clp(cfg['P1_PRECIO_BRUTO'])} c/IVA) y {u2:,} Kits Adulto Mayor 'Memoria Activa' (2,0 kg a {_fmt_clp(cfg['P2_PRECIO_BRUTO'])} c/IVA), entre 20% y 30% más accesibles y livianos que la madera.".replace(",", "."),
            "Para no quedar atados al riesgo de una sola licitación estatal, la línea escolar se reparte en colegios y jardines privados o subvencionados (45%), Mercado Público y Compra Ágil (30%) y retail local o familias (25%); en adulto mayor, 55% instituciones y 45% venta directa.",
            "Cada pieza cumple el D.S. N° 114/2005 del MINSAL con tintas al agua certificadas EN-71 y barniz lavable, respaldado con una línea base exploratoria conservadora (78% interés de compra; DAP $17.800 escolar y $20.900 adulto mayor) y parámetros locales de Osorno.",
        ],
        "Lámina 5 (55 seg). Resaltar la diversificación comercial para no depender de una sola licitación.",
    )

    _lamina_img(
        "6. Localización y Logística Matutina en Osorno",
        "Galpón industrial de 140 m2 en Ovejería a 3,2 km (10 min) del eje Eleuterio Ramírez",
        "mapa_localizacion",
        [
            "El taller se emplaza en un galpón de 140 m2 en el Sector Industrial de Ovejería, ubicado a solo 3,2 km (10 minutos en furgón) de los seis locales generadores de calle Eleuterio Ramírez, manteniendo un flete acotado de $30.000 c/IVA por tonelada.",
            "Frente al centro urbano de Osorno, Ovejería ahorra más de la mitad en arriendo ($450.000/mes exento frente a más de $950.000 céntricos), ofrece uso de suelo industrial compatible con el PRC y cuenta con energía trifásica Saesa para la troqueladora.",
            "Esta ubicación elimina la congestión céntrica en carga y descarga, facilita la obtención de patente industrial y resolución sanitaria SEREMI, y conecta directamente con la Ruta 5 Sur para despachos provinciales.",
        ],
        "Lámina 6 (45 seg). Mostrar la ventaja de costo y operación de Ovejería frente al centro.",
    )

    _lamina_img(
        "7. Operación, Aseguramiento de Calidad y Dotación",
        "Flujo industrial de 7 etapas, diseño continuo ($250k/mes) y 5 trabajadores con leyes sociales",
        "flujo_proceso",
        [
            f"El modelo arranca con una inversión modular de {_fmt_clp(m['inv_inicial_bruta'])} c/IVA ({_fmt_clp(m['inv_inicial_priv'])} netos) al arrendar galpón y externalizar el flete, concentrando el capital en troqueladora de rodillos de 1200 mm, guillotina, matrices, serigrafía al agua y habilitación SEC/SEREMI.",
            "Para desmarcarse de la manufactura artesanal y evitar que los juegos pierdan atractivo, el presupuesto financia $250.000 mensuales c/IVA en diseño gráfico y pedagógico externo más renovación de matrices, junto con reposición de equipos en el Año 5.",
            f"La planta opera con 5 trabajadores formales respetando el sueldo mínimo legal ($553.553) y sumando 6,5% de leyes sociales del empleador: {_fmt_clp(m['personal_anual_priv'])} anuales de costo empresa que bajan a {_fmt_clp(m['personal_anual_soc'])} a precios sociales SNI 2026 (MOC 0,97; MOSC 0,95; MONC 0,91).",
        ],
        "Lámina 7 (55 seg). Destacar cumplimiento laboral íntegro y presupuesto permanente de diseño.",
    )

    _lamina_img(
        "8. Evaluación Financiera Privada (12,0%) vs. Social SNI 2026 (5,5%)",
        f"VAN Privado {_fmt_clp(m['van_privado'])} (TIR {_fmt_dec(m['tir_privada'],2)}%) vs. VANS {_fmt_clp(m['van_social'])} (TIRS {_fmt_dec(m['tir_social'],2)}%)",
        "flujos_comparados",
        [
            f"El capital de trabajo inicial de {_fmt_clp(m['ct_inicial'])} ({dias_ct} días de desfase) financia el ciclo real de cobros entre licitaciones públicas (45–60 días), sostenedores privados (30 días) y venta directa (contado–15 días), recuperándose íntegro al cierre del Año 10.",
            f"A tasa privada de {_fmt_dec(tp,1)}% e impuesto Pro Pyme de 25%, el proyecto entrega un VAN de {_fmt_clp(m['van_privado'])}, una TIR de {_fmt_dec(m['tir_privada'],2)}% y recupera la inversión en {_fmt_dec(m['payback_privado'],2)} años ({_fmt_dec(m.get('payback_privado_descontado', 5.31),2)} descontados), demostrando solvencia real.",
            f"Bajo normativa SNI 2026 (TSD {_fmt_dec(ts,1)}%), el VANS salta a {_fmt_clp(m['van_social'])} (TIRS {_fmt_dec(m['tir_social'],2)}%): una brecha positiva de ${_fmt_dec(brecha_mm,1)} MM explicada por eliminar transferencias tributarias, corregir salarios por factores sombra y sumar el ahorro en Curaco ($40.336/t netos) y la externalidad positiva GEI (0,50 tCO2e/t a $71.801/t = +$3,22 MM VP) solo sobre el 70% útil, logrando VAE de $13,56 MM/año y CAE de costos de $66,03 MM/año.",
        ],
        "Lámina 8 (65 seg). Explicar las razones técnicas de la brecha positiva entre VANS y VAN Privado.",
    )

    _lamina_img(
        "9. Análisis de Sensibilidad y Gestión del Riesgo",
        "El proyecto resiste alza de costos (+10%) y estancamiento (0%), siendo el precio la variable crítica",
        "sensibilidad",
        [
            "Incluso si la empresa no creciera nada en 10 años (0% anual fijo) o enfrentara un alza general de costos y sueldos de +10%, el negocio mantiene VAN privado positivo (+$1,34 MM y +$0,73 MM) y una rentabilidad social robusta (+$42,4 MM y +$53,7 MM).",
            "La verdadera variable crítica es el precio de venta: una caída de -15% en ingresos vuelve negativo el VAN privado (-$23,3 MM), aunque el proyecto sigue generando bienestar neto para la comuna con un VANS positivo de +$12,7 MM (TIRS 11,06%).",
            "Este hallazgo confirma que la clave financiera no está en abaratar precios, sino en defender el margen mediante calidad industrial EN-71, renovación continua de diseños y diversificación comercial.",
        ],
        "Lámina 9 (45 seg). Indicar que el precio y la diferenciación por calidad son la variable más sensible.",
    )

    s10 = _nueva(
        "10. Modelo de Gestión Estratégica — Business Model Canvas",
        "Operador óptimo: SpA local de triple impacto (Empresa B) o fundación de economía circular",
        "Lámina 10 (45 seg). Explicar quién se apropia del negocio y sus 4 ejes críticos de gestión.",
    )
    bloques_c = [
        ("Socios y Actividades Clave", [
            "Articula 6 comercios de calle Eleuterio Ramírez, un gestor Ley REP para el 30% de recortes, asesoría externa de diseño y una alianza con la ULagos desde el Año 4.",
            "Combina retiro selectivo matutino, control de humedad, troquelado industrial, impresión segura EN-71 y renovación anual de matrices.",
        ]),
        ("Propuesta de Valor y Canales", [
            "Ofrece material didáctico escolar y kits cognitivos livianos, lavables y seguros (D.S. 114 / EN-71), entre 20% y 30% más accesibles que alternativas importadas de madera.",
            "Diversifica ventas entre colegios privados o subvencionados (45%), Mercado Público (30%), retail y familias (25%) junto con convenios en ELEAM y fundaciones.",
        ]),
        ("Estructura Económica y Gestión", [
            f"Proyecta {_fmt_clp(m['ingresos_anio_1'])} netos de ingresos y {_fmt_clp(m['costos_anio_1'])} en costos operativos en Año 1, cubriendo planilla legal completa y diseño continuo.",
            "El operador asume cuatro tareas clave: convenios matutinos y trazabilidad REP, codiseño ULagos, fondos CORFO/Sercotec y control de liquidez multicanal.",
        ]),
    ]
    for i_c, (tit_c, pts_c) in enumerate(bloques_c):
        xx = 1.5 + i_c * 7.7
        _add_rect(s10, xx, 2.2, 7.35, 11.2, WHITE, line_rgb=BORDER_GR, line_pt=1.0, rounded=True)
        _add_rect(s10, xx, 2.2, 7.35, 1.15, BLUE_ULA)
        _add_textbox(s10, xx + 0.2, 2.38, 6.95, 0.85, [tit_c], font_size=12, bold=True, color=WHITE)
        _add_textbox(s10, xx + 0.25, 3.6, 6.85, 9.5, pts_c, font_size=10.6, color=SLATE_DK, bullet=True, space_after=8)

    s11 = _nueva(
        "11. Modelo de Seguimiento — Matriz de Marco Lógico (CEPAL N° 39)",
        "Derivada del Árbol de Objetivos siguiendo estrictamente las reglas de cátedra",
        "Lámina 11 (45 seg). Destacar reglas de Fin (sin indicadores/supuestos) y Actividades (presupuesto, sin supuestos).",
    )
    niveles_mml = [
        ("FIN", "Contribuir a reducir la presión sobre el Vertedero Provincial de Curaco, retener valor económico y ambiental y fortalecer la economía circular en Osorno. Conforme a la pauta de cátedra, en nivel Fin no se definen indicadores, medios de verificación ni supuestos."),
        ("PROPÓSITO (Único)", f"Aumentar el aprovechamiento local y reducir la disposición en vertedero del cartón recuperable del eje céntrico. Metas Año 1: al menos {_fmt_dec(ton_a1,2)} toneladas recuperadas (70% en 4.500 juegos y 30% reciclado con trazabilidad), tasa de rechazo menor al 3% y satisfacción de usuarios desde 90%."),
        ("COMPONENTES (C1–C4)", "C1 Retiro matutino con 6 acuerdos activos; C2 Galpón de 140 m2 operativo con catálogo renovado cada año bajo protocolo D.S. 114/EN-71; C3 Al menos 3 canales comerciales con dependencia máxima de 35% por comprador; C4 100% de retazos (4,50 t/año) certificados bajo Ley REP."),
        ("ACTIVIDADES (Presupuesto)", f"Presupuesto neto sin IVA: desembolso Año 0 de {_fmt_clp(m['inv_inicial_priv'] + m['ct_inicial'])} (Maquinaria y matrices $12.184.873, habilitación galpón $1.680.672 y capital de trabajo {_fmt_clp(m['ct_inicial'])}) más operación Año 1 por {_fmt_clp(m['costos_anio_1'])}. Sin supuestos a nivel de actividades."),
    ]
    for i_m, (nv, desc) in enumerate(niveles_mml):
        yy = 2.25 + i_m * 2.8
        _add_rect(s11, 1.5, yy, 5.2, 2.5, NAVY if i_m in (0, 1) else TEAL, rounded=True)
        _add_textbox(s11, 1.7, yy + 0.65, 4.8, 1.4, [nv], font_size=11.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        _add_rect(s11, 6.9, yy, 17.4, 2.5, ICE_BG if i_m % 2 == 0 else WHITE, line_rgb=BORDER_GR, line_pt=0.9, rounded=True)
        _add_textbox(s11, 7.15, yy + 0.20, 16.9, 2.15, [desc], font_size=10.0, color=SLATE_DK)

    s_vet = _nueva(
        "12. Propuesta Metodológica de Valoración Económica Total (VET)",
        "MVC Referéndum doble límite: beneficio cognitivo de personas mayores",
        "Lámina VET (50 seg). Explicar los 5 componentes del VET y por qué se propone MVC referéndum doble límite (n=196).",
    )
    bloques_v = [
        ("Beneficio y Descomposición VET", [
            "Beneficio no valorado en el flujo: salud cognitiva y autonomía de personas mayores con el Kit 'Memoria Activa' (1.500 kits/año).",
            "Valor de Uso: Directo (estimulación cognitiva), Indirecto (costo evitado de terapia ocupacional y cuidado informal) y Valor de Opción (disponibilidad futura).",
            "Valor de No Uso: Legado intergeneracional y Existencia de programas de envejecimiento activo y economía circular en Osorno.",
        ]),
        ("Método Propuesto (MVC Referéndum)", [
            "Se propone MVC en formato Referéndum de doble límite con piloto de 30 casos (vector $5.000–$25.000/año), test de alcance y 'cheap talk' contra sesgo hipotético.",
            "Muestreo estratificado (95% confianza, 7% error, p = 0,5): n = 196 encuestas repartidas entre usuarios (60+ años), cuidadores y no usuarios.",
        ]),
        ("Estimación Logit e Integración", [
            "Estimación Logit de DAP media (-α/β) controlando por ingreso, edad y vínculo con personas mayores; uso indirecto vía costo evitado a precio social.",
            "Integración futura: B(t) = DAP media × N(t) × π descontado a 5,5%; por prudencia el VET no se suma aún, dejando el VANS actual como piso conservador.",
        ]),
    ]
    for i_v, (tit_v, pts_v) in enumerate(bloques_v):
        xx = 1.5 + i_v * 7.7
        _add_rect(s_vet, xx, 2.2, 7.35, 11.2, WHITE, line_rgb=BORDER_GR, line_pt=1.0, rounded=True)
        _add_rect(s_vet, xx, 2.2, 7.35, 1.15, TEAL if i_v == 1 else BLUE_ULA)
        _add_textbox(s_vet, xx + 0.2, 2.38, 6.95, 0.85, [tit_v], font_size=11.5, bold=True, color=WHITE)
        _add_textbox(s_vet, xx + 0.25, 3.6, 6.85, 9.5, pts_v, font_size=10.3, color=SLATE_DK, bullet=True, space_after=7)

    s_rec = _nueva(
        "13. Recomendaciones Diferenciadas: Actor Público y Actor Privado",
        "Hoja de ruta coordinada (R1–R4 Público y R5–R8 Privado) para escalar en Osorno",
        "Lámina Recomendaciones (45 seg). Separar con claridad las acciones del Estado frente al comercio y operador privado.",
    )
    _add_rect(s_rec, 1.5, 2.25, 11.1, 11.1, ICE_BG, line_rgb=BLUE_ULA, line_pt=1.1, rounded=True)
    _add_rect(s_rec, 1.5, 2.25, 11.1, 1.15, BLUE_ULA)
    _add_textbox(s_rec, 1.8, 2.42, 10.5, 0.85, ["Recomendaciones para el Actor Público (R1–R4)"], font_size=12.0, bold=True, color=WHITE)
    _add_textbox(s_rec, 1.8, 3.65, 10.5, 9.4, [
        "R1 Municipalidad Osorno: facilitar segregación en origen en E. Ramírez (05:30–06:15 AM) y reconocer ahorro en Curaco.",
        "R2 DAEM / SLEP: incluir criterios de economía circular y producción local en Compra Ágil y licitaciones SEP.",
        "R3–R4 CORFO / GORE / SEREMI: cofinanciar maquinaria/CT ($16,5M c/IVA) y acompañar certificación D.S. 114 / EN-71 y Ley REP.",
    ], font_size=10.6, color=SLATE_DK, bullet=True, space_after=8)

    _add_rect(s_rec, 13.2, 2.25, 11.1, 11.1, GREEN_BG, line_rgb=TEAL, line_pt=1.1, rounded=True)
    _add_rect(s_rec, 13.2, 2.25, 11.1, 1.15, TEAL)
    _add_textbox(s_rec, 13.5, 2.42, 10.5, 0.85, ["Recomendaciones para el Actor Privado (R5–R8)"], font_size=12.0, bold=True, color=WHITE)
    _add_textbox(s_rec, 13.5, 3.65, 10.5, 9.4, [
        "R5 Operador SpA / Empresa B: proteger margen con diseño ($250k/mes) y tope <= 35% por comprador.",
        "R6 Comercios generadores: suscribir convenios gratuitos de cartón seco previo al camión municipal.",
        "R7–R8 ULagos y Gestor REP: codiseñar prototipos, levantar el estudio VET (n=196) y emitir certificados del 30% de retazo.",
    ], font_size=10.6, color=SLATE_DK, bullet=True, space_after=8)

    s12 = _nueva(
        "14. Conclusiones y Próximos Pasos",
        "Proyecto técnica, financiera y socialmente viable para Osorno bajo estándar SNI 2026",
        "Lámina 12 (35 seg). Cerrar con los 3 pilares de viabilidad y el compromiso de completar el trabajo de campo.",
    )
    _add_rect(s12, 1.5, 2.3, 22.8, 11.1, GREEN_BG, line_rgb=TEAL, line_pt=1.2, rounded=True)
    _add_textbox(
        s12, 2.0, 2.70, 21.8, 10.3,
        [
            f"1. Consistencia territorial y circularidad real: recuperar {_fmt_dec(ton_a1,2)} toneladas anuales del eje Eleuterio Ramírez permite incorporar {_fmt_dec(ton_u1,2)} toneladas (70%) en 4.500 juegos con estándar industrial y certificar el 30% restante (4,50 t) bajo la Ley REP.",
            f"2. Rentabilidad privada realista y defendible: absorbiendo sueldo mínimo ($553.553) más 6,5% de leyes sociales, diseño continuo ($250k/mes) y 50 días de capital de trabajo, alcanza un VAN de {_fmt_clp(m['van_privado'])}, TIR de {_fmt_dec(m['tir_privada'],2)}% y payback de {_fmt_dec(m['payback_privado'],2)} años.",
            f"3. Alto impacto social SNI 2026 (TSD {_fmt_dec(ts,1)}%): bajo criterio conservador sin beneficios inflados, el VANS asciende a {_fmt_clp(m['van_social'])} y la TIRS a {_fmt_dec(m['tir_social'],2)}%, superando en ${_fmt_dec(brecha_mm,1)} MM la mirada puramente privada.",
            "4. Respaldo territorial conservador: ante la falta de contacto presencial con el acopio de Rahue Bajo, la estimación normal (~180 t/año locales y ~640 t/año de excedente a Curaco) confirma que el proyecto usa solo el 2,34% del excedente y sus 4,50 t/año de retazo son absorbidas sin fricción bajo Ley REP.",
        ],
        font_size=12.0, color=SLATE_DK, bullet=False, space_after=11,
    )

    os.makedirs(carpeta_destino, exist_ok=True)
    ruta_pptx = os.path.join(carpeta_destino, "Presentacion Carton Vivo Osorno - Vargas, Munoz y Jofre.pptx")
    prs.save(ruta_pptx)
    try:
        import motor_naturalizador_estilo as _mne
        _mne.naturalizar_pptx(ruta_pptx)
    except Exception:
        pass
    shutil.rmtree(tmp_img_dir, ignore_errors=True)
    return ruta_pptx


def generar_presentacion_y_guia_cartonvivo(resultados, carpeta_destino, escenarios_sens=None, sin_dbx=True):
    """Mantiene firma compatible con consola_web.py pero devuelve (ruta_pptx, None) sin generar .txt en entrega."""
    ruta_pptx = construir_presentacion_cartonvivo(
        resultados, carpeta_destino, escenarios_sens=escenarios_sens, sin_dbx=sin_dbx
    )
    return ruta_pptx, None


def subir_pack_a_dropbox(carpeta_entrega, ruta_zip):
    dbx = _conectar_dbx()
    if dbx is None:
        return
    import dropbox
    destino_dir = "/ENTREGA_PROYECTOS_2026"
    # Limpiar cualquier apunte .txt previo en Dropbox
    try:
        dbx.files_delete_v2(f"{destino_dir}/Apunte Defensa Oral - Carton Vivo Osorno.txt")
    except Exception:
        pass
    for fn in sorted(os.listdir(carpeta_entrega)):
        if fn.lower().endswith(".txt"):
            continue
        fp = os.path.join(carpeta_entrega, fn)
        if os.path.isfile(fp):
            raw = open(fp, "rb").read()
            dbx.files_upload(raw, f"{destino_dir}/{fn}", mode=dropbox.files.WriteMode.overwrite)
            print(f"  [DROPBOX OK] {destino_dir}/{fn} ({len(raw)/1024:.1f} KB)")
    if ruta_zip and os.path.isfile(ruta_zip):
        raw_z = open(ruta_zip, "rb").read()
        dbx.files_upload(raw_z, f"{destino_dir}/{os.path.basename(ruta_zip)}", mode=dropbox.files.WriteMode.overwrite)
        print(f"  [DROPBOX OK] {destino_dir}/{os.path.basename(ruta_zip)} ({len(raw_z)/1024:.1f} KB)")


def compilar_pack_completo_cli(sin_dbx=False):
    from datetime import datetime, timedelta, timezone
    try:
        from zoneinfo import ZoneInfo
        tz_cl = ZoneInfo("America/Santiago")
    except Exception:
        tz_cl = timezone(timedelta(hours=-3))
    fecha_cl = datetime.now(tz_cl).strftime("%d-%m-%Y")

    mod2 = _cargar_mod("script2_cli", "2_corrector_formato_y_excels.py")
    mod3 = _cargar_mod("script3_cli", "3_integrador_arboles_y_pauta_josue.py")

    cfg = copy.deepcopy(mod2.DEFAULTS)
    cfg["INVERSIONES_LISTA"] = copy.deepcopy(mod2.INVERSIONES_DEFAULT)
    cfg["COSTOS_VAR_LISTA"] = copy.deepcopy(mod2.COSTOS_VAR_DEFAULT)
    cfg["COSTOS_FIJOS_LISTA"] = copy.deepcopy(mod2.COSTOS_FIJOS_DEFAULT)
    cfg["PERSONAL_LISTA"] = copy.deepcopy(mod2.PERSONAL_DEFAULT)
    cfg["ENTREVISTAS_LISTA"] = copy.deepcopy(mod2.ENTREVISTAS_DEFAULT)
    cfg["ENCUESTA_RESUMEN"] = copy.deepcopy(mod2.ENCUESTA_DEFAULT)

    res = mod2.ejecutar_motor_financiero(cfg)

    def _calc_esc(f_ing=1.0, f_cos=1.0, crec_ov=None):
        ce = copy.deepcopy(cfg)
        if crec_ov is not None:
            ce["TASA_CRECIMIENTO"] = float(crec_ov)
        ce["P1_PRECIO_BRUTO"] = float(cfg["P1_PRECIO_BRUTO"]) * f_ing
        ce["P2_PRECIO_BRUTO"] = float(cfg["P2_PRECIO_BRUTO"]) * f_ing
        for cv in ce["COSTOS_VAR_LISTA"]:
            cv["costo"] = float(cv["costo"]) * f_cos
        for cf in ce["COSTOS_FIJOS_LISTA"]:
            cf["mensual"] = float(cf["mensual"]) * f_cos
        for p in ce["PERSONAL_LISTA"]:
            p["sueldo_bruto_mensual"] = float(p["sueldo_bruto_mensual"]) * f_cos
        rm = mod2.ejecutar_motor_financiero(ce)["metricas"]
        return {"van_p": rm["van_privado"], "tir_p": rm["tir_privada"], "van_s": rm["van_social"], "tir_s": rm["tir_social"]}

    escenarios = [_calc_esc(0.85, 1.0), _calc_esc(1.0, 1.10), _calc_esc(1.0, 1.0), _calc_esc(1.0, 1.0, 0.0)]

    apellidos = f"{cfg.get('APELLIDOS_ENTREGA', 'Vargas,Muñoz,Jofre').strip()} al {fecha_cl}"
    out_root = os.path.join(BASE_DIR, "entrega_proyectos_2026")
    carpeta_entrega = os.path.join(out_root, apellidos)
    if os.path.exists(carpeta_entrega):
        shutil.rmtree(carpeta_entrega, ignore_errors=True)
    os.makedirs(carpeta_entrega, exist_ok=True)

    r_exc1, r_exc2, r_exc3 = mod2.exportar_tres_excels_limpios(res, carpeta_entrega, usar_pro_pyme_escalonado=False)
    ruta_word = os.path.join(carpeta_entrega, f"{apellidos}.docx")
    mod2.generar_informe_word_limpio(res, ruta_word, generar_pdf=False)
    mod3.integrar_trabajo_josue_en_word(ruta_word, carpeta_entrega, resultados_vivos=res, escenarios_sens=escenarios)
    import motor_pauta_final_ra2 as _mpf
    _mpf.inyectar_pauta_final_en_word(ruta_word, carpeta_entrega, res)
    _mpf.agregar_vac_cae_excel1(r_exc1, res)
    _mpf.agregar_hoja_matriz_excel2(r_exc2)
    ruta_pptx = construir_presentacion_cartonvivo(res, carpeta_entrega, escenarios_sens=escenarios, sin_dbx=sin_dbx)

    ruta_pdf, _, pdf_ok = mod3.actualizar_pdf_y_zip_final(ruta_word)
    if not pdf_ok:
        lo_bin = shutil.which("libreoffice") or shutil.which("soffice")
        if lo_bin:
            with tempfile.TemporaryDirectory() as lo_prof:
                env_lo = os.environ.copy()
                env_lo["HOME"] = lo_prof
                try:
                    subprocess.run(
                        [lo_bin, "--headless", "--nologo", "--nofirststartwizard",
                         f"-env:UserInstallation=file://{lo_prof}",
                         "--convert-to", "pdf", "--outdir", carpeta_entrega, ruta_word],
                        check=True, timeout=90, env=env_lo,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    )
                    pdf_ok = os.path.exists(ruta_pdf) and os.path.getsize(ruta_pdf) > 0
                except Exception:
                    pdf_ok = False

    # Solo entregables oficiales en el ZIP (sin .txt de defensa)
    archivos_pack = [
        ruta_word,
        ruta_pdf if (pdf_ok and os.path.exists(ruta_pdf)) else None,
        r_exc1, r_exc2, r_exc3,
        ruta_pptx,
    ]
    ruta_zip_out = os.path.join(out_root, f"{apellidos}.zip")
    with zipfile.ZipFile(ruta_zip_out, "w", zipfile.ZIP_DEFLATED) as zf:
        for rf in archivos_pack:
            if rf and os.path.isfile(rf):
                zf.write(rf, arcname=os.path.join(apellidos, os.path.basename(rf)))

    zip_raiz = os.path.join(BASE_DIR, "Vargas,Muñoz,Jofre.zip")
    shutil.copy2(ruta_zip_out, zip_raiz)

    nombres_ok = [os.path.basename(rf) for rf in archivos_pack if rf and os.path.isfile(rf)]
    print(f"[OK] Carpeta entrega: {carpeta_entrega}")
    print(f"[OK] ZIP oficial limpio: {zip_raiz} ({os.path.getsize(zip_raiz)/1024:.1f} KB)")
    print(f"[OK] Archivos ({len(nombres_ok)}): {', '.join(nombres_ok)}")
    if not sin_dbx:
        subir_pack_a_dropbox(carpeta_entrega, ruta_zip_out)


if __name__ == "__main__":
    compilar_pack_completo_cli(sin_dbx="--sin-dropbox" in sys.argv)
