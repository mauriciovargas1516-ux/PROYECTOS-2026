# -*- coding: utf-8 -*-
"""
motor_guia_prueba_03dic.py
Solucionario interactivo de la Guia de Evaluacion Integrada de Proyectos (Prueba 03-12-2026):
  1. Aeropuerto (Externalidad negativa, impuesto, elasticidad, licitacion)
  2. Puente vs. Barcaza (IVA, arancel, divisa, MO, embarcaciones liberadas)
  3. Economia Abierta 5 anos (FCSD y variantes consumo interno)
  4. Muebles Zona del Carbon (Subsidio madera + Enfoque Eficiencia vs. Agencia exacto)
  5. Artesanos Exportadores 5 anos (Flujo dinamico + Externalidad MIDEPLAN)
  6. Teoria: VET, Valor de Opcion, Reciclaje/Turismo y nota cuaderno
"""

import os
import pandas as pd
import streamlit as st


def _fmt_clp(v: float, dec: int = 0) -> str:
    s = f"{v:,.{dec}f}"
    return "$" + s.replace(",", "_").replace(".", ",").replace("_", ".")


def _fmt_usd(v: float, dec: int = 2) -> str:
    s = f"{v:,.{dec}f}"
    return "US$" + s.replace(",", "_").replace(".", ",").replace("_", ".")


def _fa(r: float, n: int) -> float:
    if r <= 0:
        return float(n)
    return (1.0 - (1.0 + r) ** (-n)) / r


def render_guia_prueba_proyectos() -> None:
    with st.expander(
        "Guia Resuelta Prueba Manana (03-12-2026) — 5 Ejercicios, Calculadoras en Vivo y VET",
        expanded=False,
    ):
        st.caption(
            "Desarrollo verificado de los 5 ejercicios de 'Guia ejercicios proyectos.pdf' "
            "(Externalidades, Mercado Internacional, Distorsiones, Eficiencia vs. Agencia y VET)."
        )

        ruta_md = os.path.join("apuntes_moodle", "GUIA_REPASO_PRUEBA_PROYECTOS_03DIC.md")
        if os.path.exists(ruta_md):
            try:
                md_bytes = open(ruta_md, "rb").read()
                st.download_button(
                    "Descargar Solucionario Completo (.md)",
                    data=md_bytes,
                    file_name="GUIA_REPASO_PRUEBA_PROYECTOS_03DIC.md",
                    mime="text/markdown",
                    key="dl_guia_03dic_md",
                )
            except Exception:
                pass

        tabs = st.tabs([
            "1. Aeropuerto",
            "2. Puente vs. Barcaza",
            "3. Economia Abierta",
            "2-bis. Muebles (Carbon)",
            "4. Artesanos (5 anos)",
            "Teoria: VET y Turismo",
        ])

        with tabs[0]:
            st.markdown("#### Ejercicio 1 — Ampliacion de Aeropuerto (Externalidad -$200, Impuesto $500, Perpetuidad)")
            c1, c2, c3 = st.columns(3)
            modo_q1 = c1.radio(
                "Flujo Q1 (con eps = -1,43):",
                ["Exacto (100.030 pax)", "Redondeado clase (100.000 pax)"],
                horizontal=True,
                key="g03_ej1_q1",
            )
            r_soc1 = c2.number_input("Tasa social (%)", value=12.0, min_value=1.0, max_value=30.0, step=0.5, key="g03_ej1_rs") / 100.0
            r_lic1 = c3.number_input("Tasa licitacion privado (%)", value=16.0, min_value=1.0, max_value=35.0, step=0.5, key="g03_ej1_rl") / 100.0

            Q0, Pc0, Pp0, imp = 70_000, 5_000, 4_500, 500
            CmgP0, ext, CmgS0, CF0 = 1_500, 200, 1_700, 60_000_000
            InvP, InvS = 1_000_000_000, 800_000_000
            Pc1, Pp1, CmgP1, CmgS1, dCF = 3_500, 3_000, 500, 700, 20_000_000
            CF1 = CF0 + dCF
            Q1 = 100_030 if "100.030" in modo_q1 else 100_000
            dQ = Q1 - Q0

            BN0 = Q0 * (Pp0 - CmgP0) - CF0
            BN1 = Q1 * (Pp1 - CmgP1) - CF1
            dBN = BN1 - BN0
            VAN_p = -InvP + dBN / r_soc1

            AD = dQ * (Pc0 + Pc1) / 2.0
            ahorro_Q0 = Q0 * (CmgS0 - CmgS1)
            costo_dQ = dQ * CmgS1
            BNS = AD + ahorro_Q0 - costo_dQ - dCF
            VANS = -InvS + BNS / r_soc1

            dEC = (Pc0 - Pc1) * Q0 + 0.5 * (Pc0 - Pc1) * dQ
            dFisco = imp * dQ
            dExt = -ext * dQ

            fa10 = _fa(r_lic1, 10)
            VP_lic = BN1 * fa10
            max_pago = -InvP + VP_lic

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Q1 (Cap. max 120.000)", f"{Q1:,.0f} pax".replace(",", "."))
            m2.metric("VAN Privado (incremental)", _fmt_clp(VAN_p))
            m3.metric("VANS (Social perpetuo)", _fmt_clp(VANS))
            m4.metric("Licitacion 10a (VAN priv.)", _fmt_clp(max_pago))

            st.dataframe(
                pd.DataFrame([
                    {"Enfoque": "Eficiencia", "Componente": "Aumento Disponibilidad (AD)", "Anual": _fmt_clp(AD)},
                    {"Enfoque": "Eficiencia", "Componente": "Ahorro costos en Q0 (70.000 * $1.000)", "Anual": _fmt_clp(ahorro_Q0)},
                    {"Enfoque": "Eficiencia", "Componente": "Costo social nuevos viajes (dQ * $700)", "Anual": _fmt_clp(-costo_dQ)},
                    {"Enfoque": "Eficiencia", "Componente": "Aumento Costos Fijos", "Anual": _fmt_clp(-dCF)},
                    {"Enfoque": "Eficiencia", "Componente": "BENEFICIO NETO SOCIAL ANUAL (BNS)", "Anual": _fmt_clp(BNS)},
                    {"Enfoque": "Agencia (Check)", "Componente": "Consumidores (dEC) + Operador (dBN) + Fisco (dImp) + Vecinos (dExt)", "Anual": f"{_fmt_clp(dEC)} + {_fmt_clp(dBN)} + {_fmt_clp(dFisco)} + {_fmt_clp(dExt)} = {_fmt_clp(dEC + dBN + dFisco + dExt)}"},
                ]),
                use_container_width=True,
                hide_index=True,
            )
            st.info(
                f"**Respuesta (c) Licitacion (10 anos al {r_lic1*100:.1f}%):** FA = {fa10:.4f}, "
                f"VP(BN1) = {_fmt_clp(VP_lic)} < Inversion $1.000.000.000. El privado **no pagaria nada ($0)** "
                f"y exigiria un subsidio minimo de **{_fmt_clp(abs(max_pago))}**."
            )

        with tabs[1]:
            st.markdown("#### Ejercicio 2 — Puente vs. Barcaza (IVA 19%, Arancel 11%, FCSD 1,06, MO)")
            c1, c2, c3, c4 = st.columns(4)
            r2 = c1.number_input("Tasa social (%)", value=12.0, min_value=1.0, max_value=25.0, step=0.5, key="g03_ej2_r") / 100.0
            n2 = c2.selectbox("Horizonte (anos)", [50, 30], index=0, key="g03_ej2_n")
            modo_100 = c3.radio("Tratamiento $100/pax:", ["Costo real cruce", "Peaje (transferencia)"], key="g03_ej2_100")
            inc_emb = c4.checkbox("Incluir rescate barcazas (+$50M)", value=True, key="g03_ej2_emb")

            inv_s2 = 2_000_000_000 * (
                0.07 * 1.0 + 0.09 * 0.8 + 0.17 * 0.7
                + (0.05 + 0.20) * (1.06 / (1.19 * 1.11))
                + (0.15 + 0.12) / 1.19
            )
            cmg_s2 = 1_000.0 * (
                0.08 * 1.0 + 0.10 * 0.8 + 0.05 * 0.7
                + (0.35 + 0.12) * (1.06 / (1.19 * 1.11))
                + (0.15 + 0.07) / 1.19
            )
            emb_s2 = 50_000_000.0 if inc_emb else 0.0
            LR2 = 100_000 * cmg_s2
            AD2 = 150_000 * (2_000 + 100) / 2.0
            VSP2 = LR2 + AD2
            CS_puente = 250_000 * 100.0 if "Costo" in modo_100 else 0.0
            BNS2 = VSP2 - CS_puente
            fa2 = _fa(r2, n2)
            VANS2 = -inv_s2 + emb_s2 + BNS2 * fa2

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Inversion Social Puente", _fmt_clp(inv_s2))
            m2.metric("Cmg Social Barcaza", _fmt_clp(cmg_s2, 2))
            m3.metric("BNS Anual", _fmt_clp(BNS2))
            m4.metric(f"VANS ({n2}a, {r2*100:.0f}%)", _fmt_clp(VANS2))

            st.caption(
                f"LR = {_fmt_clp(LR2)} | AD = {_fmt_clp(AD2)} | VSP = {_fmt_clp(VSP2)} | "
                f"FA({r2*100:.0f}%, {n2}a) = {fa2:.4f} | Embarcaciones liberadas = {_fmt_clp(emb_s2)} "
                "(Depreciacion e intereses = $0 en evaluacion social)."
            )

        with tabs[2]:
            st.markdown("#### Ejercicio 3 — Economia Abierta (5 anos, r = 6%, TC = $500 vs. TC social = $550)")
            c1, c2, c3 = st.columns(3)
            tc_p3 = c1.number_input("TC Privado ($/US$)", value=500.0, step=10.0, key="g03_ej3_tcp")
            tc_s3 = c2.number_input("TC Social ($/US$)", value=550.0, step=10.0, key="g03_ej3_tcs")
            r3 = c3.number_input("Tasa descuento (%)", value=6.0, step=0.5, key="g03_ej3_r") / 100.0

            fcsd3 = tc_s3 / tc_p3
            fa3 = _fa(r3, 5)
            inv_p3 = 20_000_000 + 100_000 * tc_p3
            bn_p3 = 150_000_000 - 100_000_000
            van_p3 = -inv_p3 + bn_p3 * fa3

            inv_s3 = 20_000_000 + 100_000 * tc_s3
            cos_s3 = 50_000_000 * fcsd3 + 50_000_000
            exp_sust_s3 = 100_000_000 * fcsd3
            q_cons3 = 50_000_000 / (8.0 * tc_p3)

            cons_A = 50_000_000
            cons_B = q_cons3 * 9.0 * tc_p3
            cons_C = q_cons3 * 9.0 * tc_s3

            st.dataframe(
                pd.DataFrame([
                    {"Escenario": "Evaluacion Privada", "Inversion": _fmt_clp(inv_p3), "Ingresos Anuales": _fmt_clp(150_000_000), "Costos Anuales": _fmt_clp(100_000_000), "BN Anual": _fmt_clp(bn_p3), "VAN / VANS (5a)": _fmt_clp(van_p3)},
                    {"Escenario": "Social A (Consumo sin ajuste = $50M)", "Inversion": _fmt_clp(inv_s3), "Ingresos Anuales": _fmt_clp(exp_sust_s3 + cons_A), "Costos Anuales": _fmt_clp(cos_s3), "BN Anual": _fmt_clp(exp_sust_s3 + cons_A - cos_s3), "VAN / VANS (5a)": _fmt_clp(-inv_s3 + (exp_sust_s3 + cons_A - cos_s3) * fa3)},
                    {"Escenario": "Social B (Consumo Pprom US$9 * TC priv)", "Inversion": _fmt_clp(inv_s3), "Ingresos Anuales": _fmt_clp(exp_sust_s3 + cons_B), "Costos Anuales": _fmt_clp(cos_s3), "BN Anual": _fmt_clp(exp_sust_s3 + cons_B - cos_s3), "VAN / VANS (5a)": _fmt_clp(-inv_s3 + (exp_sust_s3 + cons_B - cos_s3) * fa3)},
                    {"Escenario": "Social C (Consumo Pprom US$9 * TC soc)", "Inversion": _fmt_clp(inv_s3), "Ingresos Anuales": _fmt_clp(exp_sust_s3 + cons_C), "Costos Anuales": _fmt_clp(cos_s3), "BN Anual": _fmt_clp(exp_sust_s3 + cons_C - cos_s3), "VAN / VANS (5a)": _fmt_clp(-inv_s3 + (exp_sust_s3 + cons_C - cos_s3) * fa3)},
                ]),
                use_container_width=True,
                hide_index=True,
            )
            st.caption(f"FCSD = {fcsd3:.4f} | FA({r3*100:.1f}%, 5 anos) = {fa3:.6f} | Q consumo interno = {q_cons3:,.0f} unidades.")

        with tabs[3]:
            st.markdown("#### Ejercicio 2-bis — Exportadora de Muebles (Subsidio Madera US$30/m3 + Eficiencia vs. Agencia)")
            r_m = 0.12
            fa20 = _fa(r_m, 20)
            van_p_m = -1_180_000 + (392_700 / r_m) + (8_100 * fa20)
            inv_s_m = 100_000 + 300_000 + 100_000 + 80_000 + (500_000 / 1.10) * 1.06
            cs_mad = 3_000 * 185.0 + 1_800 * 155.0
            bns_m = 2_400_000 * 1.06 - (cs_mad + 100_000 + 364_000 + 200_000 + 200_000)
            vans_m = -inv_s_m + bns_m / r_m
            vp_trab = 100_000 + 256_000 / r_m
            vp_fisco = vans_m - van_p_m - vp_trab - (515_000 - 491_000) / r_m

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("VAN Privado (12%, inf)", _fmt_usd(van_p_m))
            m2.metric("Costo Social Madera", _fmt_usd(cs_mad, 0))
            m3.metric("BNS Anual", _fmt_usd(bns_m, 0))
            m4.metric("VANS (Eficiencia = Agencia)", _fmt_usd(vans_m))

            st.markdown("**Comprobacion exacta (c) — Ganadores y Perdedores (Valor Presente al 12%):**")
            st.dataframe(
                pd.DataFrame([
                    {"Actor": "Inversionista privado", "Detalle": "VAN Privado (con escudo fiscal dep. 20 anos)", "VP (US$)": _fmt_usd(van_p_m)},
                    {"Actor": "Trabajadores (MONC + MOSC)", "Detalle": "+100.000 en t=0 y +256.000/ano en operacion", "VP (US$)": _fmt_usd(vp_trab)},
                    {"Actor": "Productores de madera", "Detalle": "Excedente por alza Pp de 180 a 190 (+515.000/ano)", "VP (US$)": _fmt_usd(515_000 / r_m)},
                    {"Actor": "Otros consumidores madera", "Detalle": "Perdida excedente por alza Pc de 150 a 160 (-491.000/ano)", "VP (US$)": _fmt_usd(-491_000 / r_m)},
                    {"Actor": "Fisco y prima divisas", "Detalle": "Arancel +45.455, Divisa -27.273/+1.2M, Renta +516.998, Subsidio -750k, CF +416.667", "VP (US$)": _fmt_usd(vp_fisco)},
                    {"Actor": "SUMA TOTAL AGENCIA", "Detalle": "Igual al Enfoque de Eficiencia (VANS)", "VP (US$)": _fmt_usd(vans_m)},
                ]),
                use_container_width=True,
                hide_index=True,
            )

        with tabs[4]:
            st.markdown("#### Ejercicio 4 — Pequenos Artesanos Exportadores (5 anos, r social = 12%, Externalidad +$1M/ano)")
            c1, c2 = st.columns(2)
            p_mp4 = c1.radio(
                "Precio promedio MP Nacional (sin distorsion):",
                ["P0=$100 -> P1=$110 (Pprom=$105)", "P0=$90 -> P1=$100 (Pprom=$95)"],
                horizontal=True,
                key="g03_ej4_mp",
            )
            rec_ct4 = c2.checkbox("Recuperar Capital de Trabajo (+$2.000.000 en ano 5)", value=True, key="g03_ej4_ct")

            p_mp_val = 105.0 if "105" in p_mp4 else 95.0
            inv_s4 = 9_800_000.0
            ct_s4 = 1_620_000.0 + 120_000 * (224.0 + p_mp_val)
            filas4 = []
            vans4 = -inv_s4
            for t in range(1, 6):
                q_e = 80_000 + (t - 1) * 10_000
                q_n = 120_000 - q_e
                vsp_t = q_e * 638.0 + q_n * 590.0
                ct_rec = 2_000_000.0 if (t == 5 and rec_ct4) else 0.0
                fl_t = vsp_t + 1_000_000.0 - ct_s4 + ct_rec
                vp_t = fl_t / ((1.12) ** t)
                vans4 += vp_t
                filas4.append({
                    "Ano": t,
                    "Q Export": f"{q_e:,}".replace(",", "."),
                    "Q Nacional": f"{q_n:,}".replace(",", "."),
                    "VSP": _fmt_clp(vsp_t),
                    "Flujo Social (+Ext +RecCT)": _fmt_clp(fl_t),
                    "VP (12%)": _fmt_clp(vp_t),
                })

            m1, m2, m3 = st.columns(3)
            m1.metric("Inversion Social (t=0)", _fmt_clp(inv_s4))
            m2.metric("Costo Social Anual", _fmt_clp(ct_s4))
            m3.metric("VANS (12%, 5 anos)", _fmt_clp(vans4))
            st.dataframe(pd.DataFrame(filas4), use_container_width=True, hide_index=True)

        with tabs[5]:
            st.markdown("#### 1. Valor Economico Total (VET) y Valor de Opcion")
            st.dataframe(
                pd.DataFrame([
                    {"Rama VET": "Valor de Uso", "Categoria": "Uso Directo (VUD)", "Que mide": "Consumo o recreacion HOY (madera, agua, pesca, turismo)."},
                    {"Rama VET": "Valor de Uso", "Categoria": "Uso Indirecto (VUI)", "Que mide": "Funciones ecosistemicas HOY (captura CO2, regulacion hidrica, polinizacion)."},
                    {"Rama VET": "Valor de Uso", "Categoria": "Valor de Opcion (VO)", "Que mide": "Tercera categoria propia: pagar hoy para conservar uso potencial FUTURO (directo o indirecto)."},
                    {"Rama VET": "Valor de No Uso", "Categoria": "Valor de Existencia (VE)", "Que mide": "Valorar que el recurso/especie exista sin planear visitarlo nunca."},
                    {"Rama VET": "Valor de No Uso", "Categoria": "Valor de Legado (VL)", "Que mide": "Conservar el recurso para generaciones futuras."},
                ]),
                use_container_width=True,
                hide_index=True,
            )
            st.markdown("#### 2. Conexion Reciclaje / Basura <-> Aumento de Turistas")
            st.markdown(
                "- **Proyecto de reciclaje / limpieza:** reduce residuos y mejora el paisaje -> aumenta la demanda turistica "
                "(beneficio de uso directo recreativo medible por Costo de Viaje) + genera costos evitados de recoleccion/relleno.\n"
                "- **Proyecto de atraccion turistica:** mas visitantes implican mas basura -> externalidad negativa que resta en el VANS "
                "o exige incorporar el costo de mitigacion/reciclaje."
            )
            st.warning(
                "**Ojo con el Ejercicio 2 del cuaderno (40 anos al 5,5%):** el valor presente de los beneficios es "
                "$12.550.637, pero falta restar la inversion social (-$1.220.016) -> **VANS real = $11.330.621**."
            )
