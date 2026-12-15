# -*- coding: utf-8 -*-
"""
motor_pauta_final_ra2.py — PAUTA FINAL CORREGIDA (TABLAS FIJAS CON BORDES Y SEPARADORES)
Corrige desbordes y fusion de tablas en Word/LibreOffice aplicando tblW + tblLayout=fixed + tblGrid + tcW + tcBorders
y parrafo separador obligatorio entre cada tabla.
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ACTIVIDADES_OLIVER = [
    "A1 Retiro y transp.",
    "A2 Recep. y clasif.",
    "A3 Corte y troq.",
    "A4 Impr. y barniz",
    "A5 Residuo (REP)",
]

MATRIZ_OLIVER_DATA = [
    ("Emisiones de GEI (CO2e)",                     [(2, +1), (0, 0),  (0, 0),  (0, 0),  (1, +1)], (2, -1)),
    ("Calidad del aire local (MP, COV, olores)",    [(1, -1), (1, -1), (1, -1), (1, -1), (0, 0)],  (0, 0)),
    ("Ruido",                                       [(1, -1), (1, -1), (2, -1), (0, 0),  (0, 0)],  (0, 0)),
    ("Suelo y vida útil del Vertedero de Curaco",   [(3, +1), (0, 0),  (2, +1), (0, 0),  (2, +1)], (3, -1)),
    ("Agua (consumo y limpieza de equipos)",        [(0, 0),  (0, 0),  (0, 0),  (1, -1), (0, 0)],  (0, 0)),
    ("Generación y valorización de residuos",       [(3, +1), (2, +1), (1, -1), (1, -1), (3, +1)], (3, -1)),
    ("Empleo local",                                [(1, +1), (2, +1), (2, +1), (2, +1), (1, +1)], (0, 0)),
    ("Economía local y encadenamientos",            [(1, +1), (0, 0),  (2, +1), (2, +1), (1, +1)], (1, -1)),
    ("Salud y seguridad laboral",                   [(1, -1), (2, -1), (2, -1), (2, -1), (1, -1)], (0, 0)),
    ("Tránsito y vialidad urbana",                  [(1, -1), (0, 0),  (0, 0),  (0, 0),  (1, -1)], (0, 0)),
    ("Educación, bienestar y cultura ambiental",    [(2, +1), (1, +1), (2, +1), (2, +1), (1, +1)], (1, -1)),
]


def _fmt_clp(v):
    v = float(v)
    if v < 0:
        return f"-${abs(int(round(v))):,}".replace(",", ".")
    return f"${int(round(v)):,}".replace(",", ".")


def construir_df_matriz_impacto():
    filas = []
    tot_cols = [0] * len(ACTIVIDADES_OLIVER)
    gran_tot, tot_sin = 0, 0
    for factor, pares, (ms, isin) in MATRIZ_OLIVER_DATA:
        fila = {"Factor ambiental / social": factor}
        tot_f = 0
        for idx, (mag, inc) in enumerate(pares):
            val = inc * mag
            tot_f += val
            tot_cols[idx] += val
            fila[ACTIVIDADES_OLIVER[idx]] = "0" if inc == 0 else f"{mag} / {inc:+d}"
        fila["TOTAL FILA"] = f"{tot_f:+d}"
        vs = isin * ms
        tot_sin += vs
        fila["SIN PROY."] = "0" if isin == 0 else f"{ms} / {isin:+d}"
        gran_tot += tot_f
        filas.append(fila)

    fila_tot = {"Factor ambiental / social": "TOTAL COLUMNA Σ(I×M)"}
    for idx, act in enumerate(ACTIVIDADES_OLIVER):
        fila_tot[act] = f"{tot_cols[idx]:+d}"
    fila_tot["TOTAL FILA"] = f"{gran_tot:+d}"
    fila_tot["SIN PROY."] = f"{tot_sin:+d}"
    filas.append(fila_tot)
    return pd.DataFrame(filas), tot_cols, gran_tot, tot_sin


def construir_df_escala_impacto():
    return pd.DataFrame([
        ["1", "Bajo", "Efecto puntual (dentro del taller o de la ruta de retiro), de corta duración y reversible o mitigable con medidas simples."],
        ["2", "Medio", "Efecto en el área de influencia (eje E. Ramírez - Ovejería), mientras dure la operación, mitigable con gestión específica."],
        ["3", "Alto", "Efecto de alcance comunal (Osorno y Vertedero de Curaco) o persistente en el tiempo, de importancia estructural para el problema."],
    ], columns=["Puntaje M", "Nivel", "Atributo asignado (alcance espacial y reversibilidad)"])


def construir_df_oferta_demanda_residuo():
    return pd.DataFrame([
        ["Oferta de cartón del eje E. Ramírez (t/año)", "15,00", "15,00", "15,91", "16,88", "17,91", "19,57"],
        ["Demanda del taller por el residuo (t/año)", "15,00", "15,00", "15,91", "16,88", "17,91", "19,57"],
        ["  de la cual: fibra incorporada, 70% (t/año)", "10,50", "10,50", "11,14", "11,82", "12,54", "13,70"],
        ["  de la cual: fracción residual a gestor REP, 30% (t/año)", "4,50", "4,50", "4,77", "5,06", "5,37", "5,87"],
        ["Equivalente diario (kg/día hábil, 300 días)", "50", "50", "53", "56", "60", "65"],
        ["Comercios generadores equivalentes (8,3 kg/día c/u)", "6", "6", "7", "7", "8", "8"],
    ], columns=["Concepto", "Actual", "Año 1", "Año 3", "Año 5", "Año 7", "Año 10"])


def construir_df_georreferenciacion():
    return pd.DataFrame([
        ["Eje generador", "Calle Eleuterio Ramírez, tramo comercial céntrico (6 locales catastrados)", "-40,5745", "-73,1360", "Centro urbano de Osorno (tramo 446 al 1024)"],
        ["Taller (microlocalización)", "Galpón de 140 m² en Sector Industrial de Ovejería", "-40,5948", "-73,1398", "3,2 km / 10 min en furgón desde el eje generador (Figura 5)"],
        ["Gestor autorizado Ley REP", "Reciclador / centro de acopio (ref. Rahue Bajo Calle Chillán)", "-40,5740", "-73,1545", "Recepción certificada del 30% de fracción residual (4,50 t/año)"],
    ], columns=["Punto", "Descripción", "Latitud (S)", "Longitud (O)", "Referencia"])


def construir_df_superficies():
    return pd.DataFrame([
        ["Recepción, clasificación y acopio seco", "35", "7 × 5 m", "25,0%", "Mesón de selección, balanza, estantes de acopio seco"],
        ["Corte, troquelado y matrices", "40", "8 × 5 m", "28,6%", "Troqueladora de rodillos 1200 mm, guillotina, rack de matrices"],
        ["Impresión EN-71, barniz y secado", "25", "5 × 5 m", "17,9%", "Equipo serigráfico al agua, estantes de secado"],
        ["Armado y control de calidad", "20", "10 × 2 m", "14,3%", "Mesones de armado y puesto de inspección"],
        ["Producto terminado y despacho", "10", "5 × 2 m", "7,1%", "Estantería y zona de carga/descarga"],
        ["Oficina, servicios y segregación del 30%", "10", "5 × 2 m", "7,1%", "Oficina, baño, compactación de retazos para gestor REP"],
        ["TOTAL GALPÓN ARRENDADO", "140", "20 × 7 m", "100%", "Coincide con los 140 m² del arriendo ($450.000/mes)"],
    ], columns=["Zona", "m²", "Dimensión", "% total", "Equipamiento principal"])


def construir_df_flujo_tiempos():
    return pd.DataFrame([
        ["1. Retiro selectivo", "50 kg de cartón de 6 locales", "50 kg en galpón", "05:30–06:15 (0,75 h)", "Furgón contratado (3,2 km)"],
        ["2. Recepción y descarte", "50 kg", "44 kg (descarte 6 kg = 12%)", "1,0 h", "2 operarios MONC"],
        ["3. Diseño y matrices actualizadas", "Matrices vigentes", "Matrices renovadas (anual)", "Servicio mensual continuo", "Diseñador externo y Jefe de Planta"],
        ["4. Corte y troquelado", "44 kg", "35 kg en piezas (retazo 9 kg = 18%)", "2,5 h", "2 operadores MOSC"],
        ["5. Impresión EN-71 y barnizado", "35 kg de piezas", "15 productos en proceso", "2,0 h (+ secado 4 h paralelo)", "2 operadores MOSC"],
        ["6. Armado y control de calidad", "15 productos", "10 sets + 5 kits (rechazo < 3%)", "1,5 h", "Jefe de Planta"],
        ["7. Empaque y despacho multicanal", "10 sets + 5 kits", "15 productos despachados", "0,75 h", "2 operarios MONC"],
        ["Fracción residual (30%)", "6 kg + 9 kg", "15 kg/día (4,50 t/año) a gestor REP", "Retiro periódico", "2 operarios MONC"],
    ], columns=["Etapa", "Entrada diaria", "Salida diaria", "Tiempo estimado", "Responsable"])


def construir_df_competencias():
    return pd.DataFrame([
        ["Jefe de Planta, Control de Calidad y Gestión Comercial", "Técnico o ingeniero en administración, industrial o afín; 3 años en producción y ventas B2B", "Control de calidad EN-71 / D.S. 114, costeo, licitaciones en Mercado Público, gestión de convenios", "Liderazgo, orden, negociación, trabajo con educadoras y terapeutas", "Curso de prevención de riesgos y conocimiento de Ley REP"],
        ["Operador Técnico de Corte, Troquelado y Terminación", "Enseñanza media técnica; 2 años operando maquinaria gráfica o de corte", "Operación de troqueladora y guillotina, cambio de matrices, serigrafía al agua", "Precisión, disciplina de seguridad, trabajo en equipo", "Capacitación en seguridad de maquinaria (Ley 16.744)"],
        ["Operario de Recolección, Selección y Armado", "Enseñanza media; no requiere experiencia previa", "Manejo de cargas, selección de cartón seco, armado y embalaje", "Puntualidad (inicio 05:30), responsabilidad y trato con comercios", "Inducción de riesgos y uso de elementos de protección personal"],
    ], columns=["Puesto", "Formación y experiencia", "Competencias técnicas", "Competencias conductuales", "Requisitos legales y capacitación"])


def construir_df_bienes_importados():
    return pd.DataFrame([
        ["Máquina troqueladora de rodillos (Año 0)", "Importado", "$7.142.857", "$6.738.544", "Se descuenta arancel de 6%; divisa 1,00"],
        ["Equipo de impresión/serigrafía (Año 0)", "Importado", "$1.848.739", "$1.744.093", "Se descuenta arancel de 6%; divisa 1,00"],
        ["Reinversión equipo de impresión (Año 5)", "Importado", "$1.848.739", "$1.744.093", "Se descuenta arancel de 6%; divisa 1,00"],
        ["Guillotina, mesones y matrices (Años 0 y 5)", "Nacional", "$3.193.277 c/u", "$3.193.277", "Factor 1,00 (neto de IVA)"],
        ["Acondicionamiento del galpón (Año 0)", "Nacional", "$1.680.672", "$1.680.672", "Factor 1,00 (neto de IVA)"],
        ["TOTAL INVERSIÓN AÑO 0", "-", "$13.865.545", "$13.356.587", "Ahorro social por arancel: $508.958"],
        ["TOTAL REINVERSIÓN AÑO 5", "-", "$5.042.016", "$4.937.371", "Ahorro social por arancel: $104.646"],
    ], columns=["Ítem de inversión", "Origen", "Valor privado neto", "Valor social", "Ajuste aplicado"])


def construir_df_vet_cognitivo():
    return pd.DataFrame([
        ["Uso directo", "Estimulación cognitiva y motricidad fina de las personas mayores que usan el kit (ELEAM, clubes, hogares)", "Valoración contingente (DAP anual por kit o programa)"],
        ["Uso indirecto", "Menor carga y estrés de cuidadores; apoyo a sesiones de terapia ocupacional", "Costo evitado (horas de terapia y cuidado informal valoradas a precio social)"],
        ["Valor de opción", "Disponer a futuro de material accesible y de bajo costo si la persona o su familia lo necesitan", "Valoración contingente (DAP por mantener la opción disponible)"],
        ["Legado", "Dejar a las próximas generaciones una comuna con programas de envejecimiento activo y economía circular", "Valoración contingente (DAP de la población general)"],
        ["Existencia", "Valor que asignan personas no usuarias a que existan estos programas en Osorno", "Valoración contingente (DAP de no usuarios)"],
    ], columns=["Componente del VET", "Qué se valora en este proyecto", "Método de valoración propuesto"])


def generar_grafico_matriz_impacto(ruta_png):
    mat_vals = np.array([[i * m for m, i in pares] for _, pares, _ in MATRIZ_OLIVER_DATA], dtype=float)
    factores_cortos = [
        "Emisiones GEI", "Aire local", "Ruido", "Suelo / Curaco", "Agua", "Residuos",
        "Empleo local", "Economía local", "Salud laboral", "Tránsito", "Educ. y cultura",
    ]
    acts_cortas = ["A1 Retiro", "A2 Recep.", "A3 Corte", "A4 Impr.", "A5 REP"]
    row_tots = mat_vals.sum(axis=1)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.9), dpi=220, gridspec_kw={"width_ratios": [1.45, 1.0]})
    ax1.imshow(mat_vals, cmap="RdYlGn", vmin=-3, vmax=3, aspect="auto")
    ax1.set_xticks(range(len(acts_cortas)))
    ax1.set_xticklabels(acts_cortas, fontsize=8.0, fontweight="bold")
    ax1.set_yticks(range(len(factores_cortos)))
    ax1.set_yticklabels(factores_cortos, fontsize=7.8, fontweight="bold")
    ax1.set_title("Matriz de Impactos del Residuo (M / I)", fontsize=10.2, fontweight="bold", color="#0F294A")

    for r in range(mat_vals.shape[0]):
        for c in range(mat_vals.shape[1]):
            mag, inc = MATRIZ_OLIVER_DATA[r][1][c]
            v = inc * mag
            txt = "0" if inc == 0 else f"{mag} / {inc:+d}"
            ax1.text(c, r, txt, ha="center", va="center", fontsize=7.5,
                     fontweight="bold", color="white" if abs(v) >= 3 else "#0F172A")

    colors_bar = ["#059669" if v >= 0 else "#DC2626" for v in row_tots[::-1]]
    y_pos = np.arange(len(factores_cortos))
    ax2.barh(y_pos, row_tots[::-1], color=colors_bar, edgecolor="#0F172A", lw=0.5)
    ax2.axvline(0, color="#0F172A", lw=1.0)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(factores_cortos[::-1], fontsize=7.8)
    ax2.set_xlabel("Puntaje Neto por Factor Σ(I×M)", fontsize=8.4, fontweight="bold")
    ax2.set_title(f"Balance Neto (+{int(row_tots.sum())} vs. -10 Sin Proyecto)", fontsize=10.0, fontweight="bold", color="#0F294A")
    ax2.set_xlim(-10.5, 10.5)
    ax2.grid(axis="x", ls=":", alpha=0.5)
    for i_b, val_b in enumerate(row_tots[::-1]):
        ax2.text(val_b + (0.35 if val_b >= 0 else -0.35), i_b, f"{int(val_b):+d}",
                 va="center", ha="left" if val_b >= 0 else "right", fontsize=7.8, fontweight="bold")

    fig.tight_layout()
    fig.savefig(ruta_png, dpi=220)
    plt.close(fig)
    return ruta_png


def agregar_vac_cae_excel1(ruta_excel_1, resultados):
    if not os.path.exists(ruta_excel_1):
        return
    wb = openpyxl.load_workbook(ruta_excel_1)
    ws = wb["1. Resumen Rentabilidad"]
    horizonte = int(resultados["cfg"]["HORIZONTE_ANIOS"])
    ult_let = get_column_letter(horizonte + 2)

    f_hdr = Font(name="Calibri", size=10, bold=True, color="000000")
    f_bld = Font(name="Calibri", size=10, bold=True, color="000000")
    f_reg = Font(name="Calibri", size=10, color="000000")
    fill_h = PatternFill("solid", fgColor="D9E1F2")
    fill_ok = PatternFill("solid", fgColor="E2EFDA")
    b_s = Side(style="thin", color="808080")
    borde = Border(left=b_s, right=b_s, top=b_s, bottom=b_s)

    for ci, h in enumerate(["Indicadores Anualizados (VAE y CAE — Punto 8.c)", "Tasa", "Valor ($ CLP)", "Fórmula / Criterio Metodológico"], start=1):
        c = ws.cell(9, ci, h)
        c.fill, c.font, c.border = fill_h, f_hdr, borde

    f_vac = (
        f"=ROUND(-('3. Flujo Social SNI 2026'!B9+'3. Flujo Social SNI 2026'!B10)"
        f"-NPV(B6,'3. Flujo Social SNI 2026'!C8:{ult_let}8)"
        f"-NPV(B6,'3. Flujo Social SNI 2026'!C9:{ult_let}9)"
        f"-NPV(B6,'3. Flujo Social SNI 2026'!C10:{ult_let}10)"
        f"-NPV(B6,'3. Flujo Social SNI 2026'!C11:{ult_let}11)"
        f"-NPV(B6,'3. Flujo Social SNI 2026'!C6:{ult_let}6),0)"
    )
    ton_prom_rec = float(np.mean(resultados["df_cantidades"].loc["Residuo de Cartón Recolectado (Toneladas)"].values))

    filas_ce = [
        (10, "VAE / Beneficio Neto Anual Equivalente Privado", "=B5", f"=ROUND(-PMT(B5,{horizonte},C5),0)", "VAN Privado × FRC (12,0%, 10 años)"),
        (11, "VAE / Beneficio Neto Anual Equivalente Social", "=B6", f"=ROUND(-PMT(B6,{horizonte},C6),0)", "VANS Social × FRC (5,5%, 10 años)"),
        (12, "VAC Social SNI 2026 (Valor Actual de Costos)", "=B6", f_vac, "Costos sociales netos descontados a TSD 5,5%"),
        (13, "CAE Social Anual sobre Costos (GIRS)", "=B6", f"=ROUND(-PMT(B6,{horizonte},C12),0)", f"VAC × FRC (equiv. $/t sobre {ton_prom_rec:.2f} t/año)"),
    ]
    for r, lbl, ft, fv, desc in filas_ce:
        ws.row_dimensions[r].height = 22
        c1 = ws.cell(r, 1, lbl); c1.font, c1.border = f_bld, borde
        c2 = ws.cell(r, 2, ft); c2.font, c2.border, c2.number_format = f_reg, borde, "0.00%"
        c3 = ws.cell(r, 3, fv); c3.font, c3.border, c3.number_format, c3.fill = f_bld, borde, '$#,##0;-$#,##0;"$0"', fill_ok
        c4 = ws.cell(r, 4, desc); c4.font, c4.border = f_reg, borde
        c2.alignment = c3.alignment = Alignment(horizontal="right", vertical="center")
    wb.save(ruta_excel_1)


def agregar_hoja_matriz_excel2(ruta_excel_2):
    if not os.path.exists(ruta_excel_2):
        return
    wb = openpyxl.load_workbook(ruta_excel_2)
    sh_name = "6. Matriz Impacto (I x M)"
    if sh_name in wb.sheetnames:
        del wb[sh_name]
    ws = wb.create_sheet(sh_name)
    ws.views.sheetView[0].showGridLines = True

    f_tit = Font(name="Calibri", size=12, bold=True, color="000000")
    f_sub = Font(name="Calibri", size=10, italic=True, color="334155")
    f_hdr = Font(name="Calibri", size=10, bold=True, color="000000")
    f_bld = Font(name="Calibri", size=10, bold=True, color="000000")
    f_reg = Font(name="Calibri", size=10, color="000000")
    fill_h = PatternFill("solid", fgColor="D9E1F2")
    fill_t = PatternFill("solid", fgColor="E2EFDA")
    fill_neg = PatternFill("solid", fgColor="FCE4D6")
    fill_pos = PatternFill("solid", fgColor="E2EFDA")
    b_s = Side(style="thin", color="808080")
    borde = Border(left=b_s, right=b_s, top=b_s, bottom=b_s)

    ws.merge_cells("A1:H1")
    ws["A1"] = "Proyecto Cartón Vivo Osorno - Matriz de Impactos del Residuo (Leopold simplificada: Σ I × M)"
    ws["A1"].font = f_tit
    ws.merge_cells("A2:H2")
    ws["A2"] = "Incidencia I in {+1, 0, -1} | Magnitud M in {1: Bajo, 2: Medio, 3: Alto} | Mejora neta: +19 con proyecto vs. -10 sin proyecto (+29 pts)"
    ws["A2"].font = f_sub

    hdrs = ["Factor ambiental / social"] + ACTIVIDADES_OLIVER + ["TOTAL FILA", "SIN PROYECTO"]
    for ci, h in enumerate(hdrs, start=1):
        c = ws.cell(4, ci, h)
        c.fill, c.font, c.border = fill_h, f_hdr, borde
        c.alignment = Alignment(horizontal="left" if ci == 1 else "center", vertical="center", wrap_text=True)
    ws.row_dimensions[4].height = 28

    for r_off, (fac, pares, (ms, isin)) in enumerate(MATRIZ_OLIVER_DATA):
        r = 5 + r_off
        ws.row_dimensions[r].height = 22
        c_f = ws.cell(r, 1, fac); c_f.font, c_f.border = f_bld, borde
        for c_off, (mag, inc) in enumerate(pares):
            v = inc * mag
            cel = ws.cell(r, 2 + c_off, v)
            cel.font, cel.border = f_reg, borde
            cel.alignment = Alignment(horizontal="center", vertical="center")
            cel.number_format = "+0;-0;0"
            if v > 0: cel.fill = fill_pos
            elif v < 0: cel.fill = fill_neg
        ct = ws.cell(r, 7, f"=SUM(B{r}:F{r})")
        ct.font, ct.border, ct.fill = f_bld, borde, fill_t
        ct.alignment = Alignment(horizontal="right", vertical="center")
        ct.number_format = "+0;-0;0"
        cs = ws.cell(r, 8, isin * ms)
        cs.font, cs.border = f_reg, borde
        cs.alignment = Alignment(horizontal="center", vertical="center")
        cs.number_format = "+0;-0;0"
        if isin * ms < 0: cs.fill = fill_neg

    r_tot = 5 + len(MATRIZ_OLIVER_DATA)
    ws.cell(r_tot, 1, "TOTAL COLUMNA Σ(I×M)").font = f_bld
    ws.cell(r_tot, 1).fill, ws.cell(r_tot, 1).border = fill_t, borde
    for ci in range(2, 9):
        cl = get_column_letter(ci)
        c = ws.cell(r_tot, ci, f"=SUM({cl}5:{cl}{r_tot-1})")
        c.font, c.border, c.fill = f_bld, borde, fill_t
        c.alignment = Alignment(horizontal="right" if ci in (7, 8) else "center", vertical="center")
        c.number_format = "+0;-0;0"

    ws.column_dimensions["A"].width = 42
    for ci in range(2, 7): ws.column_dimensions[get_column_letter(ci)].width = 18
    ws.column_dimensions["G"].width = 14
    ws.column_dimensions["H"].width = 15
    wb.save(ruta_excel_2)


def _estilizar_run(run, size_pt=10.5, bold=False, italic=False):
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


def _crear_p(doc, texto, size_pt=10.5, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, sb=2, sa=5, outline_lvl=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(sb)
    p.paragraph_format.space_after = Pt(sa)
    p.paragraph_format.line_spacing = 1.15
    if bold:
        p.paragraph_format.keep_with_next = True
    _estilizar_run(p.add_run(texto), size_pt=size_pt, bold=bold, italic=italic)
    if outline_lvl is not None:
        ol = OxmlElement("w:outlineLvl")
        ol.set(qn("w:val"), str(outline_lvl))
        p._p.get_or_add_pPr().append(ol)
    return p


def _set_cell_borders(cel, header=False):
    tcPr = cel._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcBorders"))
    if old is not None:
        tcPr.remove(old)
    tcB = OxmlElement("w:tcBorders")
    for side in ("top", "bottom", "left", "right"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), "6" if (header and side in ("top", "bottom")) else "4")
        b.set(qn("w:space"), "0")
        b.set(qn("w:color"), "1E3A8A" if (header and side in ("top", "bottom")) else "64748B")
        tcB.append(b)
    tcPr.append(tcB)


def _set_cell_margins(cel, top=40, bottom=40, left=55, right=55):
    tcPr = cel._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcMar"))
    if old is not None:
        tcPr.remove(old)
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        m = OxmlElement(f"w:{side}")
        m.set(qn("w:w"), str(val))
        m.set(qn("w:type"), "dxa")
        tcMar.append(m)
    tcPr.append(tcMar)


def _crear_tbl(doc, df, anchos, fuente_pt=7.2, colorear_impacto=False):
    total_dxa = int(round(sum(anchos) * 1440))
    col_dxas = [int(round(w * 1440)) for w in anchos]

    t = doc.add_table(rows=len(df) + 1, cols=len(df.columns))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False

    tblPr = t._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:tblInd"):
        el = tblPr.find(qn(tag))
        if el is not None:
            tblPr.remove(el)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    tblLay = OxmlElement("w:tblLayout")
    tblLay.set(qn("w:type"), "fixed")
    tblPr.append(tblLay)

    tblGrid = t._tbl.find(qn("w:tblGrid"))
    if tblGrid is not None:
        for gc in list(tblGrid.findall(qn("w:gridCol"))):
            tblGrid.remove(gc)
        for dxa in col_dxas:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), str(dxa))
            tblGrid.append(gc)

    trPr0 = t.rows[0]._tr.get_or_add_trPr()
    trPr0.append(OxmlElement("w:tblHeader"))
    trPr0.append(OxmlElement("w:cantSplit"))

    for ci, h in enumerate(df.columns):
        cel = t.rows[0].cells[ci]
        tcPr = cel._tc.get_or_add_tcPr()
        old_w = tcPr.find(qn("w:tcW"))
        if old_w is not None:
            tcPr.remove(old_w)
        tcW = OxmlElement("w:tcW")
        tcW.set(qn("w:w"), str(col_dxas[ci]))
        tcW.set(qn("w:type"), "dxa")
        tcPr.append(tcW)
        shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), "D9E2F3")
        tcPr.append(shd)
        _set_cell_borders(cel, header=True)
        _set_cell_margins(cel, top=50, bottom=50, left=50, right=50)
        cel.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cel.paragraphs[0]
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
        _estilizar_run(p.add_run(str(h)), size_pt=fuente_pt, bold=True)

    for ri in range(len(df)):
        row = t.rows[ri + 1]
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        es_tot = "TOTAL" in str(df.iloc[ri, 0]).upper()
        for ci in range(len(df.columns)):
            cel = row.cells[ci]
            tcPr = cel._tc.get_or_add_tcPr()
            old_w = tcPr.find(qn("w:tcW"))
            if old_w is not None:
                tcPr.remove(old_w)
            tcW = OxmlElement("w:tcW")
            tcW.set(qn("w:w"), str(col_dxas[ci]))
            tcW.set(qn("w:type"), "dxa")
            tcPr.append(tcW)
            val_str = str(df.iloc[ri, ci])
            if es_tot:
                fill_hex = "E2EFDA"
            elif colorear_impacto and "/ +1" in val_str:
                fill_hex = "E8F5E9"
            elif colorear_impacto and "/ -1" in val_str:
                fill_hex = "FDECEA"
            else:
                fill_hex = "FFFFFF"
            shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), fill_hex)
            tcPr.append(shd)
            _set_cell_borders(cel, header=False)
            _set_cell_margins(cel, top=38, bottom=38, left=48, right=48)
            cel.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cel.paragraphs[0]
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if (ci == 0 or len(val_str) > 20) else WD_ALIGN_PARAGRAPH.CENTER
            _estilizar_run(p.add_run(val_str), size_pt=fuente_pt, bold=(ci == 0 or es_tot))
    return t


def inyectar_pauta_final_en_word(ruta_word, carpeta_tmp, resultados):
    """Inyecta en el Word oficial los aportes de Oliver + pauta final sin fusionar tablas ni desbordar margenes."""
    doc = Document(ruta_word)
    m = resultados["metricas"]

    def _es_toc(p):
        return len(p._p.findall(qn("w:hyperlink"))) > 0 or len(p._p.findall(qn("w:fldSimple"))) > 0

    txt_all = "\n".join(p.text for p in doc.paragraphs if not _es_toc(p))
    if "1.4 MATRIZ DE IMPACTOS DEL RESIDUO" in txt_all.upper():
        return

    p_sec2 = p_sec4 = p_sec5 = p_sec81 = p_sec10 = None
    for p in doc.paragraphs:
        if _es_toc(p):
            continue
        tu = p.text.strip().upper()
        if tu.startswith("2. ESTUDIO DE MERCADO"): p_sec2 = p
        elif tu.startswith("4. DOTACIÓN DE PERSONAL"): p_sec4 = p
        elif tu.startswith("5. TABLAS DE PRODUCCIÓN"): p_sec5 = p
        elif tu.startswith("8.1 RESUMEN COMPARATIVO"): p_sec81 = p
        elif tu.startswith("10. MODELO DE GESTIÓN ESTRATÉGICA"): p_sec10 = p

    # 1) Tabla 1.2 (Oferta y Demanda) + 1.4 Matriz de Impactos (tablas estrictamente separadas por parrafos)
    if p_sec2 is not None:
        ruta_img_mat = os.path.join(carpeta_tmp, "fig_matriz_impacto_oliver.png")
        generar_grafico_matriz_impacto(ruta_img_mat)
        df_od = construir_df_oferta_demanda_residuo()
        df_esc = construir_df_escala_impacto()
        df_mat, _, gran_tot, tot_sin = construir_df_matriz_impacto()

        els = [
            _crear_p(doc, "Tabla 1.2. Oferta y demanda actual y proyectada del residuo (Años 1 a 10): el crecimiento de 3,0% anual equivale a sumar solo unos 2 comercios vecinos en 10 años, manteniéndose plenamente cubierto por el excedente urbano estimado (~640 t/año hacia Curaco):", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=5, sa=3)._p,
            _crear_tbl(doc, df_od, [2.75, 0.70, 0.65, 0.65, 0.65, 0.65, 0.65], fuente_pt=7.2)._tbl,
            _crear_p(doc, "1.4 Matriz de Impactos del Residuo (Incidencia I y Magnitud M)", size_pt=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=9, sa=4, outline_lvl=1)._p,
            _crear_p(
                doc,
                f"Se construyó una matriz de doble entrada tipo Leopold simplificada que cruza 11 factores del medio físico y socioeconómico con las 5 actividades de manejo del residuo. Cada celda muestra la magnitud (M) y la incidencia (I) en formato M / I: incidencia I en {{+1, 0, -1}} y magnitud M de 3 puntos según alcance espacial y reversibilidad. De las 55 interacciones con proyecto, 22 son positivas, 17 negativas y 16 neutras, logrando un balance neto de {gran_tot:+d} puntos frente a {tot_sin:+d} de la situación sin proyecto (mejora neta de {gran_tot - tot_sin:+d} puntos). Los impactos negativos acotados —salud laboral (-8), calidad del aire local (-4) y ruido (-4)— se mitigan con protecciones de maquinaria y EPP (Ley 16.744), aspiración localizada de polvo, tintas al agua EN-71 y retiro en franja matutina 05:30–06:15 AM."
            )._p,
            _crear_p(doc, "Tabla 1.3. Escala de magnitud (M) asignada a la matriz de impactos:", size_pt=9.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=4, sa=2)._p,
            _crear_tbl(doc, df_esc, [0.85, 0.90, 4.95], fuente_pt=7.3)._tbl,
            _crear_p(doc, "Tabla 1.4. Matriz de impactos del residuo (M / I) y balance neto Σ(I×M) frente a situación sin proyecto:", size_pt=9.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=7, sa=2)._p,
            _crear_tbl(doc, df_mat, [1.80, 0.72, 0.76, 0.72, 0.72, 0.72, 0.63, 0.63], fuente_pt=6.8, colorear_impacto=True)._tbl,
        ]
        p_im = doc.add_paragraph()
        p_im.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_im.paragraph_format.space_before = Pt(6)
        p_im.paragraph_format.space_after = Pt(2)
        p_im.add_run().add_picture(ruta_img_mat, width=Inches(6.3))
        p_ley = _crear_p(doc, "Figura 3b. Matriz de impactos del residuo (M / I) y balance neto por factor (+19 con proyecto vs. -10 sin proyecto). Fuente: Elaboración propia.", size_pt=8.5, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, sb=1, sa=6)
        els.extend([p_im._p, p_ley._p])
        for el in els:
            p_sec2._p.addprevious(el)
        if os.path.exists(ruta_img_mat):
            try: os.remove(ruta_img_mat)
            except Exception: pass

    # 2) Georreferenciacion, Superficies y Flujo con tiempos (con parrafo separador entre cada tabla)
    if p_sec4 is not None:
        els_3 = [
            _crear_p(doc, "Tabla 3.2. Georreferenciación de los puntos de la cadena logística del residuo (WGS84):", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=2)._p,
            _crear_tbl(doc, construir_df_georreferenciacion(), [1.20, 2.00, 0.75, 0.75, 2.00], fuente_pt=7.2)._tbl,
            _crear_p(doc, "Tabla 3.3. Cuadro de superficies del recinto arrendado (suma exacta = 140 m² = 20 m × 7 m):", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=2)._p,
            _crear_tbl(doc, construir_df_superficies(), [1.80, 0.50, 0.80, 0.65, 2.95], fuente_pt=7.2)._tbl,
            _crear_p(doc, "Tabla 3.4. Proceso de producción detallado con cantidades físicas diarias y tiempos por etapa (Año 1):", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=2)._p,
            _crear_tbl(doc, construir_df_flujo_tiempos(), [1.35, 1.25, 1.45, 1.20, 1.45], fuente_pt=7.1)._tbl,
        ]
        for el in els_3:
            p_sec4._p.addprevious(el)

    # 3) Competencias requeridas por puesto
    if p_sec5 is not None:
        els_4 = [
            _crear_p(doc, "Tabla 4.2. Competencias requeridas por puesto de trabajo y requisitos legales:", size_pt=9.5, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=2)._p,
            _crear_tbl(doc, construir_df_competencias(), [1.35, 1.35, 1.45, 1.25, 1.30], fuente_pt=7.1)._tbl,
        ]
        for el in els_4:
            p_sec5._p.addprevious(el)

    # 4) Seccion 8 (LANDSCAPE 9.60"): Bienes importados, Externalidad GEI SNI 2026 y VAE/CAE (separadas por parrafos)
    if p_sec81 is not None:
        df_imp = construir_df_bienes_importados()
        df_gei_sens = pd.DataFrame([
            ["0,25 tCO2e/t (Ultra conservador)", "$188.478", "$1.607.691", "50,49%"],
            ["0,50 tCO2e/t (Caso Base adoptado)", "$376.955", "$3.215.382", "51,25%"],
            ["1,00 tCO2e/t (Referencia IPCC)", "$753.910", "$6.430.765", "52,76%"],
        ], columns=["Factor de emisión evitado", "Valor social Año 1", "Aporte al VANS (5,5%)", "TIRS resultante"])

        vae_p = round(float(m["van_privado"]) * (0.12 / (1.0 - 1.12 ** -10)))
        vae_s = round(float(m["van_social"]) * (0.055 / (1.0 - 1.055 ** -10)))
        df_anual = pd.DataFrame([
            ["Evaluación privada (12,0%)", _fmt_clp(m["van_privado"]), "0,1770", _fmt_clp(vae_p), "No aplica (privado)"],
            ["Evaluación social SNI 2026 (5,5%)", _fmt_clp(m["van_social"]), "0,1327", _fmt_clp(vae_s), f"{_fmt_clp(m.get('cae_social', 66026475))}/año (VAC {_fmt_clp(m.get('vac_social', 497682861))})"],
        ], columns=["Tipo de evaluación", "VAN / VANS", "FRC (10 años)", "VAE / BNAE Anual", "CAE Costo-Eficiencia (GIRS)"])

        els_8 = [
            _crear_p(doc, "Precios Sociales de Bienes Importados y Externalidad Positiva GEI (SNI 2026):", size_pt=10.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=3)._p,
            _crear_p(
                doc,
                "En bienes importados (troqueladora y equipo de serigrafía), se retira el arancel de 6% (transferencia al fisco) y se aplica el factor de divisa SNI 2026 (1,00), reduciendo la inversión social en $508.958 en Año 0 y $104.646 en Año 5 (como prueba de robustez, incluso con divisa 1,04 el VANS apenas varía en -$374.862). Adicionalmente, se incorpora la externalidad positiva por reducción de GEI al evitar descomposición anaeróbica del cartón en Curaco: aplicando el factor conservador de 0,5 tCO2e/t sobre las toneladas efectivamente incorporadas (60,19 tCO2e evitadas en 10 años) valorado al Precio Social del Carbono oficial MDSF/SNI 2026 de $71.801/tCO2e, la externalidad aporta $376.955 en Año 1 y $3.215.382 en valor presente al 5,5%."
            )._p,
            _crear_p(doc, "Tabla 8.2. Inversiones y reinversiones a precios sociales (bienes importados y nacionales):", size_pt=9.2, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=4, sa=2)._p,
            _crear_tbl(doc, df_imp, [2.75, 0.95, 1.45, 1.45, 3.00], fuente_pt=7.4)._tbl,
            _crear_p(doc, "Tabla 8.3. Sensibilidad de la externalidad positiva GEI ($71.801/tCO2e) frente al factor de emisión:", size_pt=9.2, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=5, sa=2)._p,
            _crear_tbl(doc, df_gei_sens, [3.00, 2.20, 2.40, 2.00], fuente_pt=7.4)._tbl,
            _crear_p(doc, "Tabla 8.4. Indicadores anualizados — VAE (Beneficio Neto Anual Equivalente = VAN × FRC) y CAE Social sobre costos (VAC × FRC):", size_pt=9.2, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=5, sa=2)._p,
            _crear_tbl(doc, df_anual, [2.25, 1.55, 1.05, 1.85, 2.90], fuente_pt=7.4)._tbl,
        ]
        for el in els_8:
            p_sec81._p.addprevious(el)

    # 5) Propuesta Metodologica VET Cognitivo + Recomendaciones Actor Publico (R1-R4) y Privado (R5-R8)
    if p_sec10 is not None:
        df_vet = construir_df_vet_cognitivo()
        els_vet = [
            _crear_p(doc, "9.2 Propuesta Metodológica: Valor Económico Total (VET) del Beneficio Cognitivo de las Personas Mayores", size_pt=11.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=9, sa=4, outline_lvl=1)._p,
            _crear_p(
                doc,
                "Beneficio identificado: la evaluación social cuantifica ventas, ahorro municipal en Curaco y GEI evitados, pero no valora el beneficio en salud cognitiva y autonomía que obtienen las personas mayores con el Kit Cognitivo 'Memoria Activa' (1.500 kits/año). Como este beneficio carece de precio de mercado, se propone estimarlo bajo el marco del Valor Económico Total (VET = Uso Directo + Uso Indirecto + Valor de Opción + Legado + Existencia):"
            )._p,
            _crear_tbl(doc, df_vet, [1.35, 2.95, 2.40], fuente_pt=7.5)._tbl,
            _crear_p(
                doc,
                "Procedimiento metodológico propuesto (Valoración Contingente Referéndum de doble límite y Costo Evitado): (1) Definir población objetivo (personas de 60 años o más usuarias de ELEAM, clubes y programas comunales de Osorno, cuidadores y muestra de población general para valores de no uso con base Censo 2024/INE); (2) Diseñar cuestionario MVC en formato referéndum de doble límite con escenario claro del kit y vehículo de pago (compra anual o aporte comunal); (3) Piloto de 30 encuestas para calibrar el vector de precios ($5.000 a $25.000/año); (4) Muestreo estratificado con 95% de confianza, 7% de error y p = 0,5 (n = 1,96² × 0,25 / 0,07² ≈ 196 encuestas); (5) Estimación Logit de la DAP media (-α/β) controlando por ingreso, edad y vínculo con personas mayores, más costo evitado de horas de terapia ocupacional y cuidado informal a precio social para el uso indirecto; y (6) Test de alcance y control de sesgos hipotético y estratégico mediante recordatorio presupuestario y 'cheap talk'. Por prudencia, el VET no se suma aún al VANS actual, quedando el VANS reportado como un piso conservador."
            )._p,
            _crear_p(doc, "9.3 Recomendaciones Diferenciadas para Actores Públicos y Privados", size_pt=11.0, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=9, sa=4, outline_lvl=1)._p,
            _crear_p(
                doc,
                "Recomendaciones para el Actor Público: R1. Municipalidad de Osorno y Dirección de Medio Ambiente: facilitar la segregación en origen en el eje Eleuterio Ramírez (ventana horaria 05:30–06:15 AM compatible con el camión recolector) y reconocer el ahorro de disposición en Curaco como incentivo a la valorización. R2. DAEM, SLEP y compradores públicos: incorporar criterios de economía circular y producción local en Compra Ágil y licitaciones SEP con plazos de pago acordes a pymes. R3. CORFO, Sercotec y Gobierno Regional de Los Lagos: cofinanciar maquinaria y capital de trabajo (la inversión inicial de $16.500.000 c/IVA es acotada frente al alto VANS social). R4. SEREMI de Salud y Medio Ambiente: acompañar la certificación D.S. 114 / EN-71 y la trazabilidad Ley REP."
            )._p,
            _crear_p(
                doc,
                "Recomendaciones para el Actor Privado: R5. Operador del taller (SpA de triple impacto o fundación): formalizar convenios de retiro con los 6 comercios, proteger el margen defendiendo calidad y diseño ($250.000/mes) en lugar de bajar precios (-15% es el riesgo crítico) y mantener dependencia <= 35% por comprador. R6. Comercios generadores: suscribir convenios gratuitos de entrega de cartón seco en bodega antes del paso municipal. R7. Universidad de Los Lagos y especialistas (kinesiólogos/terapeutas): codiseñar nuevos prototipos desde el Año 4 y levantar el estudio VET propuesto para postular a fondos públicos. R8. Gestor autorizado Ley REP: emitir certificados mensuales de recepción del 30% de fracción residual (4,50 t/año)."
            )._p,
        ]
        for el in els_vet:
            p_sec10._p.addprevious(el)

    doc.save(ruta_word)
    try:
        import motor_naturalizador_estilo as _mne
        _mne.naturalizar_informe_word(ruta_word, resultados)
    except Exception:
        pass
