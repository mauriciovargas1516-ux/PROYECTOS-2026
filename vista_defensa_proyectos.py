# -*- coding: utf-8 -*-
"""
vista_defensa_proyectos.py — VISTA DE PRESENTACION PPTX, CRONOMETRO Y DEFENSA ORAL
Nivelada con vista_poster_defensa.py de DESARROLLO-Y-GESTION-TERRITORIAL-2026.
"""

import os
import random
import tempfile
import streamlit as st
import streamlit.components.v1 as components

GUION_EXPOSICION_PROY = [
    ("1. Portada", "20 seg", "Presentar Cartón Vivo Osorno, equipo formulador y alcance SNI 2026."),
    ("2. Problema y Árbol", "50 seg", "Presión sobre Vertedero Curaco, 6 locales en Eleuterio Ramírez (50 kg/día = 15 t/año) y causas raíz."),
    ("3. Objetivos y Alternativas", "50 seg", "Medios M1–M3, elección de Alt. C (Manufactura integrada), Piloto 3 años y Expansión Años 4–10 con ULagos."),
    ("4. Balance de Masa", "45 seg", "15,00 t recolectadas -> 70% fibra útil (10,50 t) y 30% fracción residual trazada bajo Ley REP (4,50 t)."),
    ("5. Mercado y Canales", "55 seg", "3.000 Sets Escolares ($17.500) + 1.500 Kits Adulto Mayor ($20.500), canales diversificados (45/30/25%)."),
    ("6. Localización", "45 seg", "Galpón 140 m2 en Ovejería a 3,2 km (10 min), $450k exento, energía trifásica y flete matutino."),
    ("7. Proceso y Dotación", "55 seg", "CAPEX $16,5M c/IVA, diseño continuo $250k/mes, 5 trabajadores con sueldo mínimo $553.553 + 6,5% leyes soc."),
    ("8. Flujo Privado vs. Social", "65 seg", "CT $8,9M (50d), VAN Privado $30,4M (TIR 30,84%) vs. VANS SNI 2026 $99,0M (TIRS 49,73%)."),
    ("9. Sensibilidad", "45 seg", "Resiste 0% crecimiento y +10% costos; riesgo principal es caída de precios (-15%)."),
    ("10. Business Model Canvas", "45 seg", "Operador óptimo (SpA Empresa B / fundación circular) y 4 tareas críticas de gestión."),
    ("11. Marco Lógico (MML)", "45 seg", "Consistencia vertical Fin–Propósito–Componentes–Actividades (presupuesto sin supuestos en Actividades)."),
    ("12. Conclusiones", "35 seg", "Cierre técnico-financiero-social y compromiso de completar encuestas/entrevistas del Anexo 1."),
]

PREGUNTAS_DEFENSA_PROY = [
    ("1) ¿Por qué el VANS ($99,0 MM) triplica al VAN Privado ($30,4 MM)? ¿No están inflando beneficios?",
     "No hay beneficios inflados ($0 en otros beneficios). La brecha responde a ajustes oficiales SNI 2026: tasa social 5,5% vs 12%, exclusión de impuestos (transferencias internas), precios sombra de mano de obra (0,97/0,95/0,91) y ahorro municipal en Curaco ($40.336/t netos) solo sobre el 70% útil."),
    ("2) ¿Por qué usan 50 días de desfase en el Capital de Trabajo ($8,9 MM)?",
     "Porque promedia los plazos reales de cobro de los canales diversificados: 45–60 días en licitaciones/Compra Ágil pública (30%), 30 días en colegios privados (45%) y contado–15 días en retail/familias (25%). Se recupera íntegramente al final del Año 10."),
    ("3) ¿Cómo aseguran que el cartón no quede artesanal ni pierda atractivo comercial en 10 años?",
     "Se utiliza troqueladora industrial de 1200 mm, barniz lavable y tintas certificadas EN-71 (D.S. 114/2005 MINSAL), más un presupuesto fijo de $250.000/mes c/IVA para diseño gráfico/pedagógico y renovación de matrices, y alianza con ULagos desde el Año 4."),
    ("4) ¿Qué ocurre con el 30% del cartón recolectado que no se convierte en juegos?",
     "12% se descarta en recepción por humedad/corchetes y 18% corresponde a retazo geométrico de troquelado; ambos (4,50 t/año) se compactan y entregan a un gestor autorizado con certificado de trazabilidad bajo Ley REP N° 20.920."),
    ("5) ¿El modelo cumple el sueldo mínimo y las leyes sociales del empleador?",
     "Sí: ningún cargo está bajo $553.553 bruto y sobre toda la planilla se agrega 6,5% de aporte patronal (cesantía 2,40%, SIS 1,54%, mutualidad Ley 16.744 0,93% y aporte previsional 1,63%), totalizando $43.287.216/año privado y $40.807.391/año social."),
    ("6) ¿Qué pasa si las ventas se estancan (0% crecimiento) o suben los costos un 10%?",
     "En el análisis de sensibilidad el proyecto sigue siendo viable tanto privadamente (VAN +$1,34 MM con 0% crecimiento y +$0,73 MM con +10% costos) como socialmente (VANS +$39,6 MM y +$50,5 MM). La variable más sensible es una caída de precios de -15%."),
]


def renderizar_vista_defensa_proyectos(res_vivo, cfg):
    st.markdown("<div class='sec-header'>PRESENTACIÓN POWERPOINT ULAGOS (.PPTX), ENSAYO 10 MIN Y DEFENSA ORAL</div>", unsafe_allow_html=True)
    st.caption("Motor de entregables nivelado con Desarrollo y Gestión Territorial: compila PPTX 12 láminas + Apunte Oral con tus cifras vivas.")

    t1, t2, t3 = st.tabs([
        "1. Descargar Presentación (.pptx) y Apunte Oral",
        "2. Cronómetro y Guion de 10 Minutos",
        "3. Simulador de Preguntas de Comisión",
    ])

    with t1:
        if st.button("Generar Presentación PowerPoint (.pptx) y Apunte de Defensa (.txt)", type="primary", use_container_width=True, key="btn_gen_ppt_proy"):
            try:
                import motor_presentacion_cartonvivo as mppt
                with st.spinner("Generando 12 láminas ULagos con los gráficos de Cartón Vivo Osorno..."):
                    tmp_d = tempfile.mkdtemp()
                    r_ppt, r_txt = mppt.generar_presentacion_y_guia_cartonvivo(res_vivo, tmp_d, sin_dbx=True)
                    st.session_state["proy_pptx_bytes"] = open(r_ppt, "rb").read()
                    st.session_state["proy_pptx_name"] = os.path.basename(r_ppt)
                    st.session_state["proy_txt_bytes"] = open(r_txt, "rb").read()
                    st.session_state["proy_txt_name"] = os.path.basename(r_txt)
                st.success("Presentación PPTX (12 láminas con notas de orador) y Apunte Oral generados correctamente.")
            except Exception as exc:
                st.error(f"No se pudo generar la presentación: {exc}")

        if "proy_pptx_bytes" in st.session_state:
            c1, c2 = st.columns(2)
            c1.download_button(
                f"Descargar {st.session_state['proy_pptx_name']}",
                data=st.session_state["proy_pptx_bytes"],
                file_name=st.session_state["proy_pptx_name"],
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                use_container_width=True,
                key="dl_proy_pptx",
            )
            c2.download_button(
                f"Descargar {st.session_state['proy_txt_name']}",
                data=st.session_state["proy_txt_bytes"],
                file_name=st.session_state["proy_txt_name"],
                mime="text/plain",
                use_container_width=True,
                key="dl_proy_txt",
            )

    with t2:
        st.markdown("**Cronómetro de ensayo (10:00 con alarma sonora)**")
        components.html(
            """
            <div style="font-family:Arial,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
              <div>
                <div style="font-size:11px;font-weight:700;color:#475569;text-transform:uppercase;">Tiempo restante de defensa</div>
                <div id="tmr_p" style="font-size:32px;font-weight:800;color:#0F172A;font-family:Consolas,monospace;">10:00</div>
              </div>
              <div style="display:flex;gap:8px;">
                <button onclick="iniP()" style="background:#1D4ED8;color:#fff;border:none;padding:8px 14px;border-radius:6px;font-weight:700;cursor:pointer;">Iniciar</button>
                <button onclick="pauP()" style="background:#475569;color:#fff;border:none;padding:8px 14px;border-radius:6px;font-weight:700;cursor:pointer;">Pausar</button>
                <button onclick="reiP()" style="background:#E2E8F0;color:#0F172A;border:1px solid #CBD5E1;padding:8px 14px;border-radius:6px;font-weight:700;cursor:pointer;">Reiniciar</button>
              </div>
            </div>
            <script>
              let segP = 600, ivP = null;
              function beepP() {
                try {
                  const ctx = new (window.AudioContext || window.webkitAudioContext)();
                  const o = ctx.createOscillator();
                  o.type = "sine"; o.frequency.value = 880;
                  o.connect(ctx.destination); o.start();
                  setTimeout(() => { o.stop(); ctx.close(); }, 350);
                } catch(e) {}
              }
              function pinP() {
                const m = String(Math.floor(segP / 60)).padStart(2, "0");
                const s = String(segP % 60).padStart(2, "0");
                const el = document.getElementById("tmr_p");
                el.textContent = m + ":" + s;
                el.style.color = segP <= 60 ? "#DC2626" : (segP <= 150 ? "#D97706" : "#0F172A");
              }
              function iniP() {
                if (ivP) return;
                ivP = setInterval(() => {
                  if (segP > 0) { segP--; pinP(); if (segP === 0) { beepP(); pauP(); } }
                }, 1000);
              }
              function pauP() { if (ivP) { clearInterval(ivP); ivP = null; } }
              function reiP() { pauP(); segP = 600; pinP(); }
              pinP();
            </script>
            """,
            height=96,
        )
        st.dataframe(
            [{"Lámina": l, "Tiempo sugerido": t, "Qué decir": q} for l, t, q in GUION_EXPOSICION_PROY],
            use_container_width=True,
            hide_index=True,
        )

    with t3:
        if "idx_preg_proy" not in st.session_state:
            st.session_state.idx_preg_proy = 0
        c_b1, c_b2 = st.columns([1.0, 2.2])
        if c_b1.button("Sortear pregunta al azar", use_container_width=True, key="btn_sort_proy"):
            st.session_state.idx_preg_proy = random.randrange(len(PREGUNTAS_DEFENSA_PROY))
        idx_sel = c_b2.selectbox(
            "Elige una pregunta de comisión:",
            options=list(range(len(PREGUNTAS_DEFENSA_PROY))),
            index=st.session_state.idx_preg_proy,
            format_func=lambda i: PREGUNTAS_DEFENSA_PROY[i][0],
            key="sel_preg_proy",
        )
        st.session_state.idx_preg_proy = idx_sel
        st.info(PREGUNTAS_DEFENSA_PROY[idx_sel][0])
        with st.expander("Ver respuesta técnica sugerida"):
            st.write(PREGUNTAS_DEFENSA_PROY[idx_sel][1])
