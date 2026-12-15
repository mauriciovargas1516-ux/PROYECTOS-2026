#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
motor_presentacion_cartonvivo.py — GENERADOR OFICIAL DE PRESENTACION PPTX ULAGOS Y APUNTE DE DEFENSA
Nivelado con la arquitectura documental de DESARROLLO-Y-GESTION-TERRITORIAL-2026.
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


def _add_textbox(slide, x, y, w, h, lines, font_size=11, bold=False, color=SLATE_DK, align=PP_ALIGN.LEFT, bullet=False, space_after=4):
    tb = slide.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Cm(0.18)
    tf.margin_top = tf.margin_bottom = Cm(0.08)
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


def construir_slides_y_guion(resultados, carpeta_destino, escenarios_sens=None, sin_dbx=True):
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
        _add_textbox(sl, 1.5, 0.30, 22.5, 0.50, [sub_sup], font_size=10, bold=True, color=BLUE_ULA, space_after=0)
        _add_textbox(sl, 1.5, 0.82, 22.8, 0.95, [titulo], font_size=15.0, bold=True, color=NAVY, space_after=0)
        _add_rect(sl, 1.5, 1.85, 22.8, 0.08, AMBER)
        if nota:
            _set_notes(sl, nota)
        return sl

    def _lamina_img(sub_sup, titulo, img_key, bullets, nota):
        sl = _nueva(sub_sup, titulo, nota)
        _add_rect(sl, 1.5, 2.1, 22.8, 8.3, WHITE, line_rgb=BORDER_GR, line_pt=0.8)
        sl.shapes.add_picture(rutas_img[img_key], Cm(1.8), Cm(2.2), width=Cm(22.2), height=Cm(8.1))
        _add_rect(sl, 1.5, 10.6, 22.8, 3.1, ICE_BG, line_rgb=BLUE_ULA, line_pt=0.8, rounded=True)
        _add_textbox(sl, 1.8, 10.72, 22.2, 2.9, bullets, font_size=10.0, color=SLATE_DK, bullet=True, space_after=2)
        return sl

    _lamina_img(
        "1. Diagnóstico del Problema (Enfoque Residuo)",
        "Alto descarte de cartón corrugado comercial hacia el Vertedero Provincial de Curaco",
        "arbol_problemas",
        [
            "Problema central (CEPAL N° 39): bajo aprovechamiento local y alta disposición en vertedero del cartón corrugado comercial recuperable del eje céntrico de Osorno.",
            f"Catastro inicial en 6 locales de calle Eleuterio Ramírez (retiro 05:35–06:00 AM previo al camión municipal): 50 kg/día = 1.250 kg/mes = {_fmt_dec(ton_a1,2)} t/año.",
            "Cada tonelada enterrada presiona la vida útil de Curaco e implica un gasto municipal de $48.000 c/IVA en recolección y disposición.",
        ],
        "Lámina 2 (50 seg). Enfatizar que el Árbol de Problemas se centra en el residuo y no en la ausencia de un producto.",
    )

    _lamina_img(
        "2. Árbol de Objetivos y Selección de Alternativa",
        "Espejo positivo de medios-fines y elección de Manufactura Local Integrada (Alt. C)",
        "arbol_objetivos",
        [
            "Tres medios directos: M1 retiro selectivo matutino; M2 valorización industrial con diseño y calidad; M3 canales diversificados y trazabilidad Ley REP.",
            "Alternativa C seleccionada frente a acopio simple (Alt. A), talleres manuales (Alt. B) y planta de pulpa (Alt. D): maximiza valor agregado y empleo en Osorno.",
            f"Horizonte de {cfg['HORIZONTE_ANIOS']} años: Fase Piloto (Años 1–3) con cartera fija y Expansión (Años 4–10) con línea personalizada y alianza ULagos.",
        ],
        "Lámina 3 (50 seg). Explicar cómo Alt. C combina M1 + M2 + M3.",
    )

    _lamina_img(
        "3. Diagnóstico del Residuo y Balance de Masa (70% / 30%)",
        f"Oferta recuperable ({_fmt_dec(ton_a1,2)} t/año) vs. fibra útil ({_fmt_dec(ton_u1,2)} t) y fracción residual REP ({_fmt_dec(ton_r1,2)} t)",
        "balance_carton",
        [
            f"Año 1: {_fmt_dec(ton_a1,2)} t recolectadas -> -12% descarte recepción/humedad (-1,80 t) y -18% retazo geométrico troquelado (-2,70 t) = {_fmt_dec(ton_u1,2)} t útiles (70%).",
            f"El 30% de fracción residual ({_fmt_dec(ton_r1,2)} t/año) se compacta y entrega con trazabilidad a un gestor autorizado bajo Ley REP N° 20.920.",
            f"Crecimiento conservador de {_fmt_dec(crec,1)}% anual (1–2 comercios vecinos/año) contrastado con escenario 0% crecimiento en sensibilidad.",
        ],
        "Lámina 4 (45 seg). Detallar la trazabilidad del 30% de fracción residual bajo Ley REP.",
    )

    _lamina_img(
        "4. Estudio de Mercado, Productos y Diversificación de Canales",
        f"Dos líneas concretas ({u1+u2:,} unidades Año 1) con canales diversificados sin riesgo estatal único".replace(",", "."),
        "prototipos_productos",
        [
            f"Línea 1 — Set Didáctico Escolar ({u1:,} u, 2,5 kg, {_fmt_clp(cfg['P1_PRECIO_BRUTO'])} c/IVA): 45% privados/subv., 30% Mercado Público/Compra Ágil, 25% retail/familias.".replace(",", "."),
            f"Línea 2 — Kit Cognitivo Adulto Mayor ({u2:,} u, 2,0 kg, {_fmt_clp(cfg['P2_PRECIO_BRUTO'])} c/IVA): 55% ELEAM/fundaciones/clubes, 45% familias y terapeutas.".replace(",", "."),
            "Estándar industrial D.S. 114/2005 MINSAL y tintas EN-71 lavables (20%–30% más económico que madera) + validación empírica en terreno (Anexo 1).",
        ],
        "Lámina 5 (55 seg). Resaltar la diversificación comercial para no depender de una sola licitación.",
    )

    _lamina_img(
        "5. Localización y Logística Matutina en Osorno",
        "Galpón industrial de 140 m2 en Ovejería a 3,2 km (10 min) del eje Eleuterio Ramírez",
        "mapa_localizacion",
        [
            "Retiro en furgón contratado ($30.000 c/IVA por tonelada) de lunes a sábado entre 05:30 y 06:15 AM antes del camión recolector municipal.",
            "Sector Industrial Ovejería seleccionado por uso de suelo PRC, energía trifásica Saesa y canon competitivo ($450.000/mes exento vs. >$950.000 en centro).",
            "Conectividad directa con colegios, librerías locales y Ruta 5 Sur para expansión provincial.",
        ],
        "Lámina 6 (45 seg). Justificar la microlocalización en Ovejería.",
    )

    _lamina_img(
        "6. Operación, Aseguramiento de Calidad y Dotación",
        "Flujo industrial de 7 etapas, diseño continuo ($250k/mes) y 5 trabajadores con leyes sociales",
        "flujo_proceso",
        [
            "Inversión inicial modular: $16.500.000 c/IVA ($13.865.545 netos) en troqueladora 1200 mm, guillotina/matrices, serigrafía al agua y habilitación SEC/SEREMI (+ reinversión Año 5).",
            "Presupuesto permanente de diseño gráfico/pedagógico y renovación de matrices ($250.000/mes c/IVA) evitando terminaciones artesanales.",
            f"Dotación de 5 personas con sueldo mínimo legal ($553.553) + 6,5% leyes sociales empleador: {_fmt_clp(m['personal_anual_priv'])}/año privado vs. {_fmt_clp(m['personal_anual_soc'])}/año social (MOC 0,97 / MOSC 0,95 / MONC 0,91).",
        ],
        "Lámina 7 (55 seg). Destacar cumplimiento laboral íntegro y presupuesto de diseño.",
    )

    _lamina_img(
        "7. Evaluación Financiera Privada (12,0%) vs. Social SNI 2026 (5,5%)",
        f"VAN Privado {_fmt_clp(m['van_privado'])} (TIR {_fmt_dec(m['tir_privada'],2)}%) vs. VANS {_fmt_clp(m['van_social'])} (TIRS {_fmt_dec(m['tir_social'],2)}%)",
        "flujos_comparados",
        [
            f"Capital de trabajo inicial: {_fmt_clp(m['ct_inicial'])} ({dias_ct} días de desfase ponderado entre licitaciones 45–60d, privados 30d y retail contado–15d), recuperado en Año 10.",
            f"Evaluación Privada ({_fmt_dec(tp,1)}%, 25% Renta Pro Pyme): VAN = {_fmt_clp(m['van_privado'])}, TIR = {_fmt_dec(m['tir_privada'],2)}%, Payback = {_fmt_dec(m['payback_privado'],2)} años ({_fmt_dec(m.get('payback_privado_descontado', 5.31),2)} desc.).",
            f"Evaluación Social SNI 2026 (TSD {_fmt_dec(ts,1)}%): sin impuestos (transferencias), precios sombra MO y ahorro Curaco ($40.336/t netos) solo sobre el 70% útil -> VANS = {_fmt_clp(m['van_social'])}, TIRS = {_fmt_dec(m['tir_social'],2)}%.",
        ],
        "Lámina 8 (65 seg). Explicar las razones técnicas de la brecha positiva entre VANS y VAN Privado.",
    )

    _lamina_img(
        "8. Análisis de Sensibilidad y Gestión del Riesgo",
        "El proyecto resiste alza de costos (+10%) y estancamiento (0%), siendo sensible a caída fuerte de precios (-15%)",
        "sensibilidad",
        [
            "Caso base (+3,0% anual): VAN Privado +$30,4 MM | VANS Social +$99,0 MM (TIRS 49,73%).",
            "Sin crecimiento (0% fijo) y Alza de costos (+10%): mantiene rentabilidad privada positiva (+$1,3 MM y +$0,7 MM) y alta conveniencia social (+$39,6 MM y +$50,5 MM).",
            "Escenario pesimista (-15% precios/ingresos): VAN privado negativo (-$23,3 MM), pero VANS social sigue positivo (+$9,5 MM), reforzando el valor del diseño y diferenciación.",
        ],
        "Lámina 9 (45 seg). Indicar que el precio/posicionamiento es la variable crítica.",
    )

    s10 = _nueva(
        "9. Modelo de Gestión Estratégica — Business Model Canvas",
        "Operador óptimo: SpA local de triple impacto (Empresa B) o fundación de economía circular",
        "Lámina 10 (45 seg). Explicar quién se apropia del negocio y sus 4 ejes críticos de gestión.",
    )
    bloques_c = [
        ("Socios y Actividades Clave", [
            "6 comercios de E. Ramírez + gestor Ley REP (30% recortes) + diseñador externo + alianza ULagos.",
            "Retiro matutino, control de humedad, troquelado industrial, impresión EN-71 y renovación anual de matrices.",
        ]),
        ("Propuesta de Valor y Canales", [
            "Juegos didácticos y cognitivos lavables, seguros (D.S. 114 / EN-71) y 20%–30% más accesibles que madera.",
            "Canales diversificados: privados/subv. (45%), Mercado Público (30%), retail/familias (25%) y ELEAM.",
        ]),
        ("Estructura Económica y Gestión", [
            f"Ingresos Año 1: {_fmt_clp(m['ingresos_anio_1'])} netos; Costos Año 1: {_fmt_clp(m['costos_anio_1'])} (incl. planilla legal y diseño).",
            "Cuatro tareas críticas: convenios matutinos/REP, codiseño ULagos desde Año 4, CORFO/Sercotec y liquidez multicanal.",
        ]),
    ]
    for i_c, (tit_c, pts_c) in enumerate(bloques_c):
        xx = 1.5 + i_c * 7.7
        _add_rect(s10, xx, 2.2, 7.35, 11.2, WHITE, line_rgb=BORDER_GR, line_pt=1.0, rounded=True)
        _add_rect(s10, xx, 2.2, 7.35, 1.15, BLUE_ULA)
        _add_textbox(s10, xx + 0.2, 2.38, 6.95, 0.85, [tit_c], font_size=12, bold=True, color=WHITE)
        _add_textbox(s10, xx + 0.25, 3.6, 6.85, 9.5, pts_c, font_size=11.0, color=SLATE_DK, bullet=True, space_after=8)

    s11 = _nueva(
        "10. Modelo de Seguimiento — Matriz de Marco Lógico (CEPAL N° 39)",
        "Derivada del Árbol de Objetivos siguiendo estrictamente las reglas de cátedra",
        "Lámina 11 (45 seg). Destacar reglas de Fin (sin indicadores/supuestos) y Actividades (presupuesto, sin supuestos).",
    )
    niveles_mml = [
        ("FIN", "Contribuir a reducir presión sobre Curaco, retener valor económico/ambiental y fortalecer la economía circular en Osorno. (En nivel Fin no se definen indicadores, MV ni supuestos)."),
        ("PROPÓSITO (Único)", f"Aumentar el aprovechamiento local y reducir disposición en vertedero del cartón recuperable del eje céntrico. Meta: >= {_fmt_dec(ton_a1,2)} t/año (70% en 4.500 juegos, 30% REP), rechazo < 3%, satisfacción >= 90%."),
        ("COMPONENTES (C1–C4)", "C1 Retiro matutino (6 convenios); C2 Taller 140 m2 y catálogo renovado/año; C3 >= 3 canales con dependencia <= 35%; C4 100% retazos (4,50 t/año) certificados REP."),
        ("ACTIVIDADES (Presupuesto)", f"Desembolso Año 0: {_fmt_clp(m['inv_inicial_priv'] + m['ct_inicial'])} netos (Maquinaria $12,18M + Galpón $1,68M + CT {_fmt_clp(m['ct_inicial'])}) | Operación Año 1: {_fmt_clp(m['costos_anio_1'])}. (Sin supuestos en Actividades)."),
    ]
    for i_m, (nv, desc) in enumerate(niveles_mml):
        yy = 2.25 + i_m * 2.8
        _add_rect(s11, 1.5, yy, 5.2, 2.5, NAVY if i_m in (0, 1) else TEAL, rounded=True)
        _add_textbox(s11, 1.7, yy + 0.65, 4.8, 1.4, [nv], font_size=11.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        _add_rect(s11, 6.9, yy, 17.4, 2.5, ICE_BG if i_m % 2 == 0 else WHITE, line_rgb=BORDER_GR, line_pt=0.9, rounded=True)
        _add_textbox(s11, 7.15, yy + 0.25, 16.9, 2.05, [desc], font_size=10.5, color=SLATE_DK)

    s12 = _nueva(
        "11. Conclusiones y Próximos Pasos",
        "Proyecto técnica, financiera y socialmente viable para Osorno bajo estándar SNI 2026",
        "Lámina 12 (35 seg). Cerrar con los 3 pilares de viabilidad y el cierre de validación empírica.",
    )
    _add_rect(s12, 1.5, 2.3, 22.8, 11.1, GREEN_BG, line_rgb=TEAL, line_pt=1.2, rounded=True)
    _add_textbox(
        s12, 2.0, 2.75, 21.8, 10.2,
        [
            f"1. Consistencia territorial y circularidad: valoriza {_fmt_dec(ton_a1,2)} t/año del eje Eleuterio Ramírez incorporando {_fmt_dec(ton_u1,2)} t (70%) en 4.500 juegos y trazando 4,50 t (30%) bajo Ley REP.",
            f"2. Rentabilidad privada realista: absorbiendo sueldo mínimo ($553.553) + 6,5% leyes sociales, diseño continuo ($250k/mes) y 50 días de capital de trabajo, logra VAN = {_fmt_clp(m['van_privado'])}, TIR = {_fmt_dec(m['tir_privada'],2)}% y payback de {_fmt_dec(m['payback_privado'],2)} años.",
            f"3. Alto impacto social SNI 2026 (TSD {_fmt_dec(ts,1)}%): VANS = {_fmt_clp(m['van_social'])} y TIRS = {_fmt_dec(m['tir_social'],2)}%, bajo criterio conservador sin beneficios inflados.",
            "4. Paso previo a factibilidad definitiva: completar la validación empírica en terreno de la encuesta a demandantes (n >= 45) y las 6 entrevistas registradas en el Anexo 1.",
        ],
        font_size=12.5, color=SLATE_DK, bullet=False, space_after=12,
    )

    os.makedirs(carpeta_destino, exist_ok=True)
    ruta_pptx = os.path.join(carpeta_destino, "Presentacion Carton Vivo Osorno - Vargas, Munoz y Jofre.pptx")
    prs.save(ruta_pptx)
    shutil.rmtree(tmp_img_dir, ignore_errors=True)

    lineas_guion = [
        "APUNTE DE ESTUDIO PARA DEFENSA ORAL - CARTON VIVO OSORNO (SNI 2026)",
        f"Integrantes: {AUTORES_STR}",
        f"Asignatura: Evaluacion Integrada de Proyectos ({cfg['DOCENTE']})",
        "",
        "1. CIFRAS CLAVE PARA MEMORIZAR",
        f"  - Suministro inicial: 6 locales Eleuterio Ramirez = 50 kg/dia = 15,00 t/ano (70% util = {_fmt_dec(ton_u1,2)} t; 30% retazo Ley REP = {_fmt_dec(ton_r1,2)} t).",
        f"  - Produccion Ano 1: {u1} Sets Escolares ($17.500 c/IVA) + {u2} Kits Adulto Mayor ($20.500 c/IVA) = {u1+u2} juegos; crecimiento conservador {_fmt_dec(crec,1)}%/ano.",
        f"  - Inversion Ano 0: {_fmt_clp(m['inv_inicial_bruta'])} c/IVA ({_fmt_clp(m['inv_inicial_priv'])} netos) + Capital de Trabajo {_fmt_clp(m['ct_inicial'])} ({dias_ct} dias).",
        f"  - Planilla legal (5 trabajadores, sueldo min $553.553 + 6,5% leyes soc.): {_fmt_clp(m['personal_anual_priv'])} privado | {_fmt_clp(m['personal_anual_soc'])} social.",
        f"  - Evaluacion Privada ({_fmt_dec(tp,1)}%): VAN = {_fmt_clp(m['van_privado'])} | TIR = {_fmt_dec(m['tir_privada'],2)}% | Payback = {_fmt_dec(m['payback_privado'],2)} anos ({_fmt_dec(m.get('payback_privado_descontado', 5.31),2)} descontado).",
        f"  - Evaluacion Social SNI 2026 (TSD {_fmt_dec(ts,1)}%): VANS = {_fmt_clp(m['van_social'])} | TIRS = {_fmt_dec(m['tir_social'],2)}% | Payback = {_fmt_dec(m['payback_social'],2)} anos ({_fmt_dec(m.get('payback_social_descontado', 2.58),2)} descontado).",
        "",
        "2. PREGUNTAS FRECUENTES DE LA COMISION EVALUADORA",
        "  1) Por que el VANS ($99,0 MM) es mucho mayor que el VAN Privado ($30,4 MM)?",
        "     Por ajustes oficiales SNI 2026: tasa social 5,5% vs 12%, eliminacion de impuestos (transferencias internas), factores sombra de mano de obra (0,97/0,95/0,91) y ahorro municipal en Curaco solo sobre el 70% incorporado ($40.336 netos/t).",
        "  2) Por que fijaron 50 dias de desfase en Capital de Trabajo?",
        "     Refleja el promedio ponderado entre licitaciones Mercado Publico (45-60 dias), colegios privados (30 dias) y venta directa/retail (contado-15 dias), recuperandose integro en el Ano 10.",
        "  3) Como evitan depender de una sola licitacion publica?",
        "     Diversificando canales: 45% privados/subvencionados, 30% Mercado Publico/Compra Agil y 25% retail/familias en linea escolar; 55% ELEAM/fundaciones y 45% familias/terapeutas en adulto mayor.",
        "  4) Como garantizan calidad visual y durabilidad frente a madera?",
        "     Troquelado industrial (no artesanal), tintas al agua EN-71, barniz lavable (D.S. 114/2005 MINSAL), presupuesto permanente de $250.000/mes c/IVA en diseno/matrices y alianza ULagos desde Ano 4.",
        "  5) Que hacen con el 30% de carton que no entra a los juegos?",
        "     12% descarte por humedad/grapas en recepcion y 18% retazo geometrico de troquelado; ambos (4,50 t/ano) se compactan y entregan con trazabilidad a un gestor autorizado Ley REP N 20.920.",
        "  6) Que pasa si las ventas se estancan (0%) o suben los costos (+10%)?",
        "     Mantiene VAN privado positivo (+$1,34 MM y +$0,73 MM) y VANS muy alto (+$39,6 MM y +$50,5 MM). La variable critica es una caida de precios de -15%.",
    ]
    ruta_apunte = os.path.join(carpeta_destino, "Apunte Defensa Oral - Carton Vivo Osorno.txt")
    open(ruta_apunte, "w", encoding="utf-8").write("\n".join(lineas_guion) + "\n")
    return ruta_pptx, ruta_apunte


def generar_presentacion_y_guia_cartonvivo(resultados, carpeta_destino, escenarios_sens=None, sin_dbx=True):
    return construir_slides_y_guion(resultados, carpeta_destino, escenarios_sens=escenarios_sens, sin_dbx=sin_dbx)


def subir_pack_a_dropbox(carpeta_entrega, ruta_zip):
    dbx = _conectar_dbx()
    if dbx is None:
        return
    import dropbox
    destino_dir = "/ENTREGA_PROYECTOS_2026"
    for fn in sorted(os.listdir(carpeta_entrega)):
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
    ruta_pptx, ruta_apunte = construir_slides_y_guion(res, carpeta_entrega, escenarios_sens=escenarios, sin_dbx=sin_dbx)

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

    archivos_pack = [
        ruta_word,
        ruta_pdf if (pdf_ok and os.path.exists(ruta_pdf)) else None,
        r_exc1, r_exc2, r_exc3,
        ruta_pptx, ruta_apunte,
    ]
    ruta_zip_out = os.path.join(out_root, f"{apellidos}.zip")
    with zipfile.ZipFile(ruta_zip_out, "w", zipfile.ZIP_DEFLATED) as zf:
        for rf in archivos_pack:
            if rf and os.path.isfile(rf):
                zf.write(rf, arcname=os.path.join(apellidos, os.path.basename(rf)))

    zip_raiz = os.path.join(BASE_DIR, "Vargas,Muñoz,Jofre.zip")
    shutil.copy2(ruta_zip_out, zip_raiz)

    nombres_ok = [os.path.basename(rf) for rf in archivos_pack if rf and os.path.isfile(rf)]
    print(f"[OK] Carpeta pack: {carpeta_entrega}")
    print(f"[OK] ZIP actualizado en raiz: {zip_raiz} ({os.path.getsize(zip_raiz)/1024:.1f} KB)")
    print(f"[OK] Entregables ({len(nombres_ok)}): {', '.join(nombres_ok)}")
    if not sin_dbx:
        subir_pack_a_dropbox(carpeta_entrega, ruta_zip_out)


if __name__ == "__main__":
    compilar_pack_completo_cli(sin_dbx="--sin-dropbox" in sys.argv)
