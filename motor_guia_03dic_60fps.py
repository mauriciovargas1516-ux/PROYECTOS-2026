# -*- coding: utf-8 -*-
"""
motor_guia_03dic_60fps.py — HOJA DE CUADERNO ESTÉTICA (CORNELL + CUADRÍCULA) + 60 FPS (PRUEBA 03 DIC 2026)
Se inyecta nativamente dentro del laboratorio 60 FPS de PROYECTOS-2026 (Tab 13, Tema 12,
Cronograma FDIC26 y Reto 13).
Estructura limpia pensada para resolver con lápiz y papel:
  - Paso 0 ("Lo que anotas primero"): 3 fichas limpias (Actualidad | Proyecto | Factores y Trampas)
    + botón opcional para desplegar el enunciado literal completo sin abrir el PDF.
  - Hoja Cuadriculada Paso a Paso: stepper numerado (01, 02, 03...) con clic para tiquear ✓,
    barra de progreso, ecuaciones limpias y Modo Ciego interactivo.
  - Simuladores 60 FPS, gráficos vectoriales y tablas Eficiencia vs. Agencia en vivo.
"""

CSS_GUIA_03DIC_60FPS = r"""
<style id="css-guia-03dic-60fps">
  #panel-guia_03dic, #panel-guia_03dic * { box-sizing: border-box; }
  .g03-sub { display: none; }
  .g03-sub.active { display: block; }
  .tab-btn.active[data-tab-g03="1"] {
    background: #991B1B !important;
    color: #FFFFFF !important;
    border-color: #7F1D1D !important;
  }
  .g03-badge-prueba {
    font-size: 10.2px;
    font-weight: 800;
    color: #FFFFFF;
    background: #DC2626;
    padding: 2px 8px;
    border-radius: 10px;
  }

  /* === HOJA DE CUADERNO PREMIUM (CORNELL + CUADRÍCULA SUTIL) === */
  .nb-sheet {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    overflow: hidden;
    margin: 8px 0 12px 0;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.05);
  }
  .nb-topbar {
    background: linear-gradient(90deg, #0F172A 0%, #1E293B 100%);
    color: #FFFFFF;
    padding: 10px 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
  }
  .nb-top-l {
    display: flex;
    align-items: center;
    gap: 9px;
    flex-wrap: wrap;
  }
  .nb-tag {
    background: #2563EB;
    color: #FFFFFF;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    padding: 3px 8px;
    border-radius: 999px;
  }
  .nb-title {
    font-size: 13px;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: 0.1px;
  }
  .nb-top-r {
    display: flex;
    align-items: center;
    gap: 7px;
    flex-wrap: wrap;
  }
  .nb-prog {
    font-family: Consolas, monospace;
    font-size: 10.8px;
    font-weight: 700;
    background: rgba(255,255,255,0.12);
    color: #E2E8F0;
    padding: 3px 9px;
    border-radius: 999px;
    border: 1px solid rgba(255,255,255,0.2);
  }
  .nb-btn {
    border: 1px solid rgba(255,255,255,0.28);
    background: rgba(255,255,255,0.08);
    color: #FFFFFF;
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.14s ease;
  }
  .nb-btn:hover { background: rgba(255,255,255,0.2); }
  .nb-btn.on { background: #F59E0B; border-color: #F59E0B; color: #0F172A; }

  .nb-verbatim {
    display: none;
    background: #F8FAFC;
    border-bottom: 1px solid #E2E8F0;
    padding: 10px 15px;
    font-size: 11.7px;
    line-height: 1.52;
    color: #334155;
  }
  .nb-verbatim.open { display: block; }
  .nb-verbatim b { color: #0F172A; }

  .nb-v-hdr {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
    padding-bottom: 7px;
    margin-bottom: 9px;
    border-bottom: 1.5px solid #CBD5E1;
    font-size: 10.6px;
    font-weight: 800;
    color: #0F172A;
    letter-spacing: 0.25px;
  }
  .nb-v-badge {
    background: #1E3A8A;
    color: #FFFFFF;
    font-size: 9.8px;
    font-weight: 800;
    padding: 2px 8px;
    border-radius: 999px;
    text-transform: uppercase;
  }
  .nb-v-body {
    font-size: 11.8px;
    line-height: 1.56;
    color: #1E293B;
  }
  .nb-v-body p {
    margin: 0 0 8px 0;
    text-align: justify;
  }
  .nb-v-body p:last-child { margin-bottom: 0; }
  .nb-v-tbl-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 10px;
    margin: 9px 0 10px 0;
  }
  @media (max-width: 780px) { .nb-v-tbl-grid { grid-template-columns: 1fr; } }
  .nb-v-tbl-box {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 7px;
    overflow: hidden;
  }
  .nb-v-tbl-cap {
    background: #E2E8F0;
    color: #0F172A;
    font-size: 10.6px;
    font-weight: 800;
    padding: 5px 9px;
    text-transform: uppercase;
  }
  .nb-v-tbl {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.1px;
  }
  .nb-v-tbl th, .nb-v-tbl td {
    padding: 4px 8px;
    border-bottom: 1px solid #E2E8F0;
  }
  .nb-v-tbl th {
    background: #F8FAFC;
    color: #334155;
    font-weight: 800;
    text-align: left;
  }
  .nb-v-tbl th:last-child, .nb-v-tbl td:last-child {
    text-align: right;
    font-family: Consolas, monospace;
    font-weight: 700;
    color: #0F172A;
  }
  .nb-v-tbl tr:last-child td { border-bottom: none; }
  .nb-v-params {
    margin: 7px 0 9px 0;
    padding: 7px 11px 7px 24px;
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-left: 3.5px solid #475569;
    border-radius: 6px;
    font-size: 11.5px;
    line-height: 1.48;
  }
  .nb-v-params li { margin-bottom: 3px; }
  .nb-v-params li:last-child { margin-bottom: 0; }
  .nb-v-qs {
    margin-top: 9px;
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-left: 4px solid #1D4ED8;
    border-radius: 7px;
    padding: 8px 11px;
  }
  .nb-v-qs-tit {
    font-size: 10.5px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.35px;
    color: #1E3A8A;
    margin-bottom: 5px;
  }
  .nb-v-qitem {
    margin-bottom: 5px;
    font-size: 11.6px;
    line-height: 1.48;
    color: #0F172A;
  }
  .nb-v-qitem:last-child { margin-bottom: 0; }


  .nb-datos-sec {
    background: #F8FAFC;
    border-bottom: 1px solid #E2E8F0;
    padding: 11px 14px 12px 14px;
  }
  .nb-sec-kicker {
    font-size: 10.4px;
    font-weight: 800;
    color: #475569;
    text-transform: uppercase;
    letter-spacing: 0.45px;
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
  }
  .nb-ask-pill {
    font-size: 10.8px;
    font-weight: 700;
    text-transform: none;
    letter-spacing: 0;
    background: #EFF6FF;
    color: #1D4ED8;
    border: 1px solid #BFDBFE;
    padding: 2px 9px;
    border-radius: 999px;
  }
  .nb-datos-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 9px;
  }
  @media (max-width: 860px) { .nb-datos-grid { grid-template-columns: 1fr; } }
  .nb-dcard {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 3px solid #1D4ED8;
    border-radius: 8px;
    padding: 9px 11px;
  }
  .nb-dcard.dc-proj { border-top-color: #7C3AED; }
  .nb-dcard.dc-trap { border-top-color: #059669; background: #FAFFFC; }
  .nb-dcard-tit {
    font-size: 11px;
    font-weight: 800;
    color: #0F172A;
    margin-bottom: 6px;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .nb-kv {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 8px;
    padding: 3px 0;
    border-bottom: 1px dashed #E2E8F0;
    font-size: 11.3px;
    line-height: 1.35;
  }
  .nb-kv:last-child { border-bottom: none; padding-bottom: 0; }
  .nb-k { color: #475569; font-weight: 600; }
  .nb-v { color: #0F172A; font-family: Consolas, monospace; font-weight: 800; text-align: right; }
  .nb-trap-ul {
    margin: 0;
    padding-left: 15px;
    font-size: 11.2px;
    line-height: 1.44;
    color: #1E293B;
  }
  .nb-trap-ul li { margin-bottom: 4px; }
  .nb-trap-ul li:last-child { margin-bottom: 0; }

  .nb-paper {
    padding: 13px 15px 14px 15px;
    background-color: #FFFFFF;
    background-image:
      linear-gradient(to right, rgba(203, 213, 225, 0.24) 1px, transparent 1px),
      linear-gradient(to bottom, rgba(203, 213, 225, 0.24) 1px, transparent 1px);
    background-size: 20px 20px;
  }
  .nb-steps {
    position: relative;
    display: flex;
    flex-direction: column;
    gap: 9px;
  }
  .nb-step {
    display: grid;
    grid-template-columns: 32px minmax(0, 1fr);
    gap: 11px;
    align-items: start;
  }
  .nb-num {
    width: 30px;
    height: 30px;
    border-radius: 50%;
    border: 2px solid #1D4ED8;
    background: #FFFFFF;
    color: #1D4ED8;
    font-family: Consolas, monospace;
    font-size: 11.5px;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    margin-top: 6px;
    transition: all 0.14s ease;
    box-shadow: 0 1px 3px rgba(15,23,42,0.08);
    user-select: none;
  }
  .nb-num:hover { background: #EFF6FF; transform: scale(1.06); }
  .nb-step.done .nb-num {
    background: #059669;
    border-color: #059669;
    color: #FFFFFF;
  }
  .nb-card {
    background: rgba(255, 255, 255, 0.96);
    border: 1px solid #E2E8F0;
    border-radius: 8px;
    padding: 9px 12px;
    box-shadow: 0 1px 2px rgba(15,23,42,0.04);
    transition: border-color 0.14s ease;
  }
  .nb-step.done .nb-card {
    border-color: #86EFAC;
    background: rgba(240, 253, 244, 0.94);
  }
  .nb-card-top {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 4px;
  }
  .nb-card-tit {
    font-size: 12px;
    font-weight: 800;
    color: #0F172A;
  }
  .nb-card-why {
    font-size: 11.4px;
    color: #475569;
    line-height: 1.42;
    margin-bottom: 6px;
  }
  .nb-calc-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 8px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    border-radius: 6px;
    padding: 5px 9px;
  }
  .nb-eq {
    font-family: Consolas, monospace;
    font-size: 11.3px;
    line-height: 1.55;
    color: #1E293B;
    word-break: break-word;
    flex: 1 1 320px;
  }
  .nb-res {
    display: inline-block;
    padding: 3px 9px;
    border-radius: 6px;
    background: #DCFCE7;
    border: 1px solid #86EFAC;
    color: #14532D;
    font-family: Consolas, monospace;
    font-weight: 800;
    font-size: 11.5px;
    white-space: nowrap;
    transition: filter 0.14s ease, background 0.14s ease;
  }
  .nb-sheet.blind .nb-res {
    filter: blur(6px);
    user-select: none;
    cursor: pointer;
    background: #CBD5E1;
    border-color: #94A3B8;
  }
  .nb-sheet.blind .nb-res.peek {
    filter: none;
    background: #DCFCE7;
    border-color: #86EFAC;
  }

  .nb-concept-pill {
    font-size: 9.8px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.35px;
    color: #1E40AF;
    background: #DBEAFE;
    border: 1px solid #93C5FD;
    padding: 2px 7px;
    border-radius: 999px;
    white-space: nowrap;
  }
  .nb-formula-line {
    font-family: Consolas, monospace;
    font-size: 11px;
    font-weight: 700;
    color: #334155;
    background: #F1F5F9;
    border-left: 3px solid #64748B;
    border-radius: 4px;
    padding: 4px 8px;
    margin-bottom: 6px;
  }
  .nb-why-deep {
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-left: 3.5px solid #2563EB;
    border-radius: 6px;
    padding: 6px 9px;
    margin-bottom: 7px;
    font-size: 11.3px;
    line-height: 1.46;
    color: #1E293B;
  }
  .nb-why-deep b { color: #1E3A8A; }
  .nb-sheet.compact .nb-why-deep,
  .nb-sheet.compact .nb-cierre { display: none; }
  .nb-conecta {
    margin-top: 5px;
    font-size: 10.9px;
    font-weight: 700;
    color: #1D4ED8;
    line-height: 1.35;
  }
  .nb-cierre {
    margin-top: 12px;
    background: #F0FDF4;
    border: 1px solid #86EFAC;
    border-left: 4px solid #15803D;
    border-radius: 8px;
    padding: 9px 12px;
    font-size: 11.6px;
    line-height: 1.48;
    color: #14532D;
  }
  .nb-cierre-tit {
    font-size: 10.6px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    color: #166534;
    margin-bottom: 4px;
  }


  .g03-grid2 {
    display: grid;
    grid-template-columns: 1.05fr 1.15fr;
    gap: 10px;
    margin: 8px 0;
  }
  @media (max-width: 860px) { .g03-grid2 { grid-template-columns: 1fr; } }
  .g03-box {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 7px;
    padding: 10px 12px;
    font-size: 11.8px;
    line-height: 1.46;
    overflow-x: auto;
  }
  .g03-box-tit {
    font-size: 12px;
    font-weight: 800;
    color: #1E3A8A;
    margin-bottom: 6px;
  }
  .g03-alert {
    margin-top: 8px;
    padding: 8px 11px;
    border-radius: 6px;
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid #D97706;
    font-size: 11.7px;
    color: #78350F;
    line-height: 1.45;
  }
  .g03-toggle-row {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    align-items: center;
    margin: 8px 0;
  }
  .g03-chk {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 4px 9px;
    font-size: 11.4px;
    font-weight: 700;
    color: #0F172A;
    cursor: pointer;
  }

  .wrap.mode-aprender.step-1 #panel-guia_03dic .nb-paper,
  .wrap.mode-aprender.step-1 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-1 #panel-guia_03dic .tutor-box { display: none; }
  .wrap.mode-aprender.step-2 #panel-guia_03dic .g03-grid2,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .tutor-box { display: none; }
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-grid2,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .sliders-grid,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-toggle-row { display: none; }
</style>
"""


JS_GUIA_03DIC_60FPS = r"""
<script id="js-guia-03dic-60fps">
(function() {
  if (window.__guia03Dic60fpsActiva) return;
  window.__guia03Dic60fpsActiva = true;

  function fClp(v, dec) {
    const d = dec || 0;
    const neg = v < 0;
    const absV = Math.abs(v);
    const s = d === 0 ? fmtInt(absV) : fmtDec(absV, d);
    return (neg ? "-$" : "$") + s;
  }
  function fUsd(v, dec) {
    const d = dec === undefined ? 2 : dec;
    const neg = v < 0;
    const absV = Math.abs(v);
    const s = d === 0 ? fmtInt(absV) : fmtDec(absV, d);
    return (neg ? "-US$" : "US$") + s;
  }
  function fFa(r, n) {
    return r <= 0 ? n : (1 - Math.pow(1 + r, -n)) / r;
  }

  const g03BlindState = {};
  const g03VerbState = {};
  const g03DoneState = {};
  const g03CompactState = {};

  window.toggleG03Blind = function(key) {
    g03BlindState[key] = !g03BlindState[key];
    const sh = document.getElementById("nb-sheet-" + key);
    if (sh) sh.classList.toggle("blind", !!g03BlindState[key]);
    const b = document.getElementById("nb-b-btn-" + key);
    if (b) {
      b.classList.toggle("on", !!g03BlindState[key]);
      b.textContent = g03BlindState[key] ? "Modo Ciego: ON (clic en resultado)" : "Modo Ciego (Practicar)";
    }
  };

  window.toggleG03Concept = function(key) {
    g03CompactState[key] = !g03CompactState[key];
    const sh = document.getElementById("nb-sheet-" + key);
    if (sh) sh.classList.toggle("compact", !!g03CompactState[key]);
    const b = document.getElementById("nb-c-btn-" + key);
    if (b) {
      b.classList.toggle("on", !g03CompactState[key]);
      b.textContent = g03CompactState[key] ? "Conceptos: OFF (Compacto)" : "Conceptos: ON";
    }
  };

  window.toggleG03Verb = function(key) {
    g03VerbState[key] = !g03VerbState[key];
    const vb = document.getElementById("nb-verb-" + key);
    if (vb) vb.classList.toggle("open", !!g03VerbState[key]);
    const b = document.getElementById("nb-v-btn-" + key);
    if (b) b.textContent = g03VerbState[key] ? "Ocultar enunciado PDF" : "Ver enunciado PDF";
  };

  window.toggleG03Step = function(key, idx, total) {
    const k = `${key}_${idx}`;
    g03DoneState[k] = !g03DoneState[k];
    const row = document.getElementById(`nb-st-${key}-${idx}`);
    const num = document.getElementById(`nb-nm-${key}-${idx}`);
    if (row) row.classList.toggle("done", !!g03DoneState[k]);
    if (num) num.textContent = g03DoneState[k] ? "✓" : String(idx + 1).padStart(2, "0");
    let cnt = 0;
    for (let i = 0; i < total; i++) if (g03DoneState[`${key}_${i}`]) cnt++;
    const pr = document.getElementById("nb-prog-" + key);
    if (pr) pr.textContent = `${cnt} / ${total} pasos`;
  };

  window.peekG03Res = function(spanEl) {
    spanEl.classList.toggle("peek");
  };

  function renderNotebookSheet(key, cfg) {
    const host = document.getElementById("nb-host-" + key);
    if (!host) return;
    const isBlind = !!g03BlindState[key];
    const isVerb = !!g03VerbState[key];
    const isCompact = !!g03CompactState[key];
    const tot = cfg.pasos.length;
    let cnt = 0;
    for (let i = 0; i < tot; i++) if (g03DoneState[`${key}_${i}`]) cnt++;

    const kvHtml = arr => arr.map(([k, v]) => `<div class="nb-kv"><span class="nb-k">${k}</span><span class="nb-v">${v}</span></div>`).join("");
    const trapsHtml = cfg.trampas.map(t => `<li>${t}</li>`).join("");
    const stepsHtml = cfg.pasos.map((p, idx) => {
      const done = !!g03DoneState[`${key}_${idx}`];
      const badge = done ? "✓" : String(idx + 1).padStart(2, "0");
      const pill = p.concepto ? `<span class="nb-concept-pill">${p.concepto}</span>` : "";
      const form = p.formula ? `<div class="nb-formula-line">Fórmula: ${p.formula}</div>` : "";
      const deep = p.por_que ? `<div class="nb-why-deep"><b>Por qué económico:</b> ${p.por_que}</div>` : "";
      const conn = p.conecta ? `<div class="nb-conecta">${p.conecta}</div>` : "";
      return `
        <div id="nb-st-${key}-${idx}" class="nb-step${done ? ' done' : ''}">
          <div id="nb-nm-${key}-${idx}" class="nb-num" onclick="toggleG03Step('${key}', ${idx}, ${tot})" title="Clic para marcar paso hecho en tu hoja">${badge}</div>
          <div class="nb-card">
            <div class="nb-card-top">
              <span class="nb-card-tit">${p.tit}</span>
              ${pill}
            </div>
            <div class="nb-card-why">${p.why}</div>
            ${deep}
            ${form}
            <div class="nb-calc-row">
              <span class="nb-eq">${p.eq}</span>
              <span class="nb-res" onclick="peekG03Res(this)" title="Clic para revelar u ocultar">${p.res}</span>
            </div>
            ${conn}
          </div>
        </div>`;
    }).join("");

    const cierreHtml = cfg.cierre
      ? `<div class="nb-cierre"><div class="nb-cierre-tit">Síntesis Conceptual — Cómo justificar la decisión en la prueba</div>${cfg.cierre}</div>`
      : "";

    host.innerHTML = `
      <div id="nb-sheet-${key}" class="nb-sheet${isBlind ? ' blind' : ''}${isCompact ? ' compact' : ''}">
        <div class="nb-topbar">
          <div class="nb-top-l">
            <span class="nb-tag">${cfg.tag}</span>
            <span class="nb-title">${cfg.titulo}</span>
          </div>
          <div class="nb-top-r">
            <span id="nb-prog-${key}" class="nb-prog">${cnt} / ${tot} pasos</span>
            <button id="nb-c-btn-${key}" class="nb-btn${isCompact ? '' : ' on'}" onclick="toggleG03Concept('${key}')">${isCompact ? "Conceptos: OFF (Compacto)" : "Conceptos: ON"}</button>
            <button id="nb-v-btn-${key}" class="nb-btn" onclick="toggleG03Verb('${key}')">${isVerb ? "Ocultar enunciado PDF" : "Ver enunciado PDF"}</button>
            <button id="nb-b-btn-${key}" class="nb-btn${isBlind ? ' on' : ''}" onclick="toggleG03Blind('${key}')">${isBlind ? "Modo Ciego: ON (clic en resultado)" : "Modo Ciego (Practicar)"}</button>
          </div>
        </div>

        <div id="nb-verb-${key}" class="nb-verbatim${isVerb ? ' open' : ''}">
          <div class="nb-v-hdr">
            <span>GUÍA: EVALUACIÓN INTEGRADA DE PROYECTOS — Ingeniería Comercial · Prof. Luz María Ferrada B.</span>
            <span class="nb-v-badge">Enunciado Completo Literal (PDF)</span>
          </div>
          <div class="nb-v-body">${cfg.enunciado}</div>
        </div>

        <div class="nb-datos-sec">
          <div class="nb-sec-kicker">
            <span>Paso 0 · Lo que anotas primero arriba de tu hoja</span>
            <span class="nb-ask-pill">Qué piden: ${cfg.piden}</span>
          </div>
          <div class="nb-datos-grid">
            <div class="nb-dcard">
              <div class="nb-dcard-tit">${cfg.c1Tit}</div>
              ${kvHtml(cfg.c1Kv)}
            </div>
            <div class="nb-dcard dc-proj">
              <div class="nb-dcard-tit">${cfg.c2Tit}</div>
              ${kvHtml(cfg.c2Kv)}
            </div>
            <div class="nb-dcard dc-trap">
              <div class="nb-dcard-tit">Claves Teóricas y Trampas (Ojo antes de calcular)</div>
              <ul class="nb-trap-ul">${trapsHtml}</ul>
            </div>
          </div>
        </div>

        <div class="nb-paper">
          <div class="nb-sec-kicker" style="margin-bottom:9px;">
            <span>Desarrollo en Cuaderno — haz clic en cada círculo (01, 02…) a medida que lo resuelves en papel</span>
          </div>
          <div class="nb-steps">${stepsHtml}</div>
          ${cierreHtml}
        </div>
      </div>`;
  }

  const PANEL_GUIA_03DIC_HTML = `
  <div id="panel-guia_03dic" class="panel">
    <div class="sec-title">
      <span>[03 Dic · Guía Prueba] Hoja de Cuaderno + Teoría Clara + 5 Ejercicios en Vivo</span>
      <div class="btn-bar">
        <button id="g03-btn-ej1" class="act-btn primary" onclick="selG03Sub('ej1', this)">1. Aeropuerto</button>
        <button id="g03-btn-ej2" class="act-btn" onclick="selG03Sub('ej2', this)">2. Puente vs. Barcaza</button>
        <button id="g03-btn-ej3" class="act-btn" onclick="selG03Sub('ej3', this)">3. Economía Abierta</button>
        <button id="g03-btn-ej2b" class="act-btn" onclick="selG03Sub('ej2b', this)">2-bis. Muebles (Carbón)</button>
        <button id="g03-btn-ej4" class="act-btn" onclick="selG03Sub('ej4', this)">4. Artesanos (5 años)</button>
        <button id="g03-btn-vet" class="act-btn" onclick="selG03Sub('vet', this)">Teoría: VET y Turismo</button>
      </div>
    </div>

    <div id="g03-sub-ej1" class="g03-sub active">
      <div id="nb-host-ej1"></div>
      <div class="g03-toggle-row">
        <button id="g03-q1-ex" class="act-btn primary" onclick="setG03Q1(100030)">Q1 Exacto (100.030 pax · ε = -1,43)</button>
        <button id="g03-q1-rd" class="act-btn" onclick="setG03Q1(100000)">Q1 Redondeado clase (100.000 pax)</button>
      </div>
      <div class="sliders-grid">
        <div class="sl-card"><div class="sl-head"><span>Tasa Social r (%)</span><span id="g03-e1-rs-v" class="sl-val">12,0%</span></div><input id="g03-e1-rs" type="range" min="5" max="20" step="0.5" value="12" oninput="drawG03Ej1()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Tasa Licitación Privado (%)</span><span id="g03-e1-rl-v" class="sl-val">16,0%</span></div><input id="g03-e1-rl" type="range" min="8" max="24" step="0.5" value="16" oninput="drawG03Ej1()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Externalidad Ruido ($/pax)</span><span id="g03-e1-ext-v" class="sl-val">$200</span></div><input id="g03-e1-ext" type="range" min="0" max="600" step="50" value="200" oninput="drawG03Ej1()" /></div>
      </div>
      <div class="kpis">
        <div class="kpi" style="border-left-color:#1D4ED8;"><div class="kpi-lbl">Nuevo Flujo Q1 (Cap. 120k)</div><div id="g03-e1-kq1" class="kpi-val">100.030 pax</div><div id="g03-e1-kdq" class="kpi-sub">+30.030 nuevos viajes</div></div>
        <div class="kpi" style="border-left-color:#DC2626;"><div class="kpi-lbl">VAN Privado (Incremental)</div><div id="g03-e1-kvanp" class="kpi-val">-$832.708.333</div><div class="kpi-sub">No conviene privadamente</div></div>
        <div class="kpi" style="border-left-color:#059669;"><div class="kpi-lbl">VANS Social (Perpetuidad)</div><div id="g03-e1-kvans" class="kpi-val">+$505.054.167</div><div class="kpi-sub">Sí conviene al país</div></div>
        <div class="kpi" style="border-left-color:#7C3AED;"><div class="kpi-lbl">Licitación 10a (Máx. Pago)</div><div id="g03-e1-klic" class="kpi-val">-$177.988.837</div><div id="g03-e1-klics" class="kpi-sub">Paga $0 (pide subsidio)</div></div>
      </div>
      <div class="g03-grid2">
        <div class="g03-box">
          <div class="g03-box-tit">Gráfico Mercado Aeropuerto: Tarifa ($5.000 → $3.500), Impuesto ($500) y CmgS</div>
          <svg id="svg-g03-ej1" viewBox="0 0 540 325"></svg>
        </div>
        <div class="g03-box">
          <div class="g03-box-tit">Conciliación Exacta: Enfoque Eficiencia vs. Enfoque Agencia (Anual)</div>
          <div id="g03-e1-tbl"></div>
          <div id="g03-e1-lic-box" class="g03-alert"></div>
        </div>
      </div>
    </div>

    <div id="g03-sub-ej2" class="g03-sub">
      <div id="nb-host-ej2"></div>
      <div class="g03-toggle-row">
        <label class="g03-chk"><input id="g03-e2-emb" type="checkbox" checked onchange="drawG03Ej2()" /> Incluir rescate barcazas (+$50M = $40M × 1,25)</label>
        <label class="g03-chk"><input id="g03-e2-peaje" type="checkbox" onchange="drawG03Ej2()" /> Tratar $100/pax como peaje (en vez de costo real cruce)</label>
        <button id="g03-e2-h50" class="act-btn primary" onclick="setG03H2(50)">Horizonte 50 años (Puente)</button>
        <button id="g03-e2-h30" class="act-btn" onclick="setG03H2(30)">Horizonte 30 años (Barcaza)</button>
      </div>
      <div class="sliders-grid">
        <div class="sl-card"><div class="sl-head"><span>Tasa Social r (%) — Guía: 12%</span><span id="g03-e2-r-v" class="sl-val">12,0%</span></div><input id="g03-e2-r" type="range" min="5.5" max="15" step="0.5" value="12" oninput="drawG03Ej2()" /></div>
      </div>
      <div class="kpis">
        <div class="kpi" style="border-left-color:#1D4ED8;"><div class="kpi-lbl">Inversión Social Puente</div><div id="g03-e2-kinv" class="kpi-val">$1.377.023.090</div><div class="kpi-sub">Dep. e intereses = $0</div></div>
        <div class="kpi" style="border-left-color:#7C3AED;"><div class="kpi-lbl">Cmg Social Barcaza</div><div id="g03-e2-kcmg" class="kpi-val">$757,04 / pax</div><div class="kpi-sub">IVA 19% · Arancel 11% · Div. 1,06</div></div>
        <div class="kpi" style="border-left-color:#059669;"><div class="kpi-lbl">Beneficio Neto Social Anual</div><div id="g03-e2-kbns" class="kpi-val">$208.204.103</div><div id="g03-e2-kbnss" class="kpi-sub">LR + AD − Costo cruce</div></div>
        <div class="kpi" style="border-left-color:#0F766E;"><div class="kpi-lbl">VANS del Proyecto</div><div id="g03-e2-kvans" class="kpi-val">+$402.007.571</div><div id="g03-e2-kvanss" class="kpi-sub">Conviene construir</div></div>
      </div>
      <div class="g03-grid2">
        <div class="g03-box">
          <div class="g03-box-tit">Gráfico Puente vs. Barcaza: Liberación de Recursos (LR) y Tráfico Nuevo (AD)</div>
          <svg id="svg-g03-ej2" viewBox="0 0 540 325"></svg>
        </div>
        <div class="g03-box">
          <div class="g03-box-tit">Resumen de Valoración Social (Puente vs. Barcaza)</div>
          <div id="g03-e2-tbl"></div>
        </div>
      </div>
    </div>

    <div id="g03-sub-ej3" class="g03-sub">
      <div id="nb-host-ej3"></div>
      <div class="sliders-grid">
        <div class="sl-card"><div class="sl-head"><span>TC Privado ($/US$)</span><span id="g03-e3-tcp-v" class="sl-val">$500</span></div><input id="g03-e3-tcp" type="range" min="400" max="1000" step="25" value="500" oninput="drawG03Ej3()" /></div>
        <div class="sl-card"><div class="sl-head"><span>TC Social ($/US$)</span><span id="g03-e3-tcs-v" class="sl-val">$550</span></div><input id="g03-e3-tcs" type="range" min="400" max="1100" step="25" value="550" oninput="drawG03Ej3()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Tasa Descuento r (5 años)</span><span id="g03-e3-r-v" class="sl-val">6,0%</span></div><input id="g03-e3-r" type="range" min="4" max="14" step="0.5" value="6" oninput="drawG03Ej3()" /></div>
      </div>
      <div class="kpis">
        <div class="kpi" style="border-left-color:#1D4ED8;"><div class="kpi-lbl">Factor Divisa (FCSD)</div><div id="g03-e3-kfcsd" class="kpi-val">1,1000</div><div id="g03-e3-kfa" class="kpi-sub">FA(6%, 5a) = 4,2124</div></div>
        <div class="kpi" style="border-left-color:#475569;"><div class="kpi-lbl">VAN Privado (5 años)</div><div id="g03-e3-kvanp" class="kpi-val">+$140.618.189</div><div class="kpi-sub">Inv $70M · BN $50M/año</div></div>
        <div class="kpi" style="border-left-color:#059669;"><div class="kpi-lbl">VANS Social B (Pprom US$9·TC)</div><div id="g03-e3-kvansb" class="kpi-val">+$183.007.282</div><div class="kpi-sub">Consumo interno a DAP media</div></div>
        <div class="kpi" style="border-left-color:#7C3AED;"><div class="kpi-lbl">VANS Social C (Pprom US$9·TC*)</div><div id="g03-e3-kvansc" class="kpi-val">+$206.701.828</div><div class="kpi-sub">Con ajuste divisa en consumo</div></div>
      </div>
      <div id="g03-e3-tbl" class="g03-box"></div>
    </div>

    <div id="g03-sub-ej2b" class="g03-sub">
      <div id="nb-host-ej2b"></div>
      <div class="sliders-grid">
        <div class="sl-card"><div class="sl-head"><span>Subsidio Madera (US$/m³)</span><span id="g03-e2b-sub-v" class="sl-val">US$ 30</span></div><input id="g03-e2b-sub" type="range" min="0" max="60" step="5" value="30" oninput="drawG03Ej2b()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Factor Divisa (FCSD)</span><span id="g03-e2b-div-v" class="sl-val">1,06</span></div><input id="g03-e2b-div" type="range" min="1.00" max="1.20" step="0.01" value="1.06" oninput="drawG03Ej2b()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Tasa Descuento r (%)</span><span id="g03-e2b-r-v" class="sl-val">12,0%</span></div><input id="g03-e2b-r" type="range" min="6" max="18" step="0.5" value="12" oninput="drawG03Ej2b()" /></div>
      </div>
      <div class="kpis">
        <div class="kpi" style="border-left-color:#1D4ED8;"><div class="kpi-lbl">VAN Privado (Perpetuo)</div><div id="g03-e2b-kvanp" class="kpi-val">+US$ 2.153.002</div><div class="kpi-sub">Con escudo dep. 20 años</div></div>
        <div class="kpi" style="border-left-color:#DC2626;"><div class="kpi-lbl">Costo Social Madera (4.800 m³)</div><div id="g03-e2b-kmad" class="kpi-val">US$ 834.000/año</div><div id="g03-e2b-kmads" class="kpi-sub">Mayor que priv. US$ 768k</div></div>
        <div class="kpi" style="border-left-color:#059669;"><div class="kpi-lbl">VANS (Eficiencia = Agencia)</div><div id="g03-e2b-kvans" class="kpi-val">+US$ 5.988.182</div><div id="g03-e2b-kbns" class="kpi-sub">BNS = US$ 846.000/año</div></div>
      </div>
      <div class="g03-grid2">
        <div class="g03-box">
          <div class="g03-box-tit">Gráfico Mercado Madera Aserrada con Subsidio (CS = Producción + Menor Consumo)</div>
          <svg id="svg-g03-madera" viewBox="0 0 540 325"></svg>
        </div>
        <div class="g03-box">
          <div class="g03-box-tit">Comprobación Exacta (c): Ganadores y Perdedores (Valor Presente)</div>
          <div id="g03-e2b-tbl"></div>
        </div>
      </div>
    </div>

    <div id="g03-sub-ej4" class="g03-sub">
      <div id="nb-host-ej4"></div>
      <div class="g03-toggle-row">
        <button id="g03-e4-p105" class="act-btn primary" onclick="setG03Mp4(105)">MP Nacional: $100 → $110 (Pprom = $105)</button>
        <button id="g03-e4-p95" class="act-btn" onclick="setG03Mp4(95)">MP Nacional: $90 → $100 (Pprom = $95)</button>
        <label class="g03-chk"><input id="g03-e4-ct" type="checkbox" checked onchange="drawG03Ej4()" /> Recuperar Capital de Trabajo (+$2.000.000 en Año 5)</label>
      </div>
      <div class="kpis">
        <div class="kpi" style="border-left-color:#1D4ED8;"><div class="kpi-lbl">Inversión Social (t=0)</div><div id="g03-e4-kinv" class="kpi-val">$9.800.000</div><div class="kpi-sub">Eq.Imp 4,4M + CT 2M + Nac 2M + MONC 1,4M</div></div>
        <div class="kpi" style="border-left-color:#DC2626;"><div class="kpi-lbl">Costo Social Anual</div><div id="g03-e4-kct" class="kpi-val">$41.100.000</div><div class="kpi-sub">CF $1,62M + CV sobre 120k u.</div></div>
        <div class="kpi" style="border-left-color:#059669;"><div class="kpi-lbl">VANS (12%, 5 años)</div><div id="g03-e4-kvans" class="kpi-val">+$118.914.391</div><div class="kpi-sub">Incluye +$1M/año externalidad MIDEPLAN</div></div>
      </div>
      <div id="g03-e4-tbl" class="g03-box"></div>
    </div>

    <div id="g03-sub-vet" class="g03-sub">
      <div id="g03-vet-tutor" class="tutor-box"></div>
      <div class="g03-box" style="margin:8px 0;">
        <div class="g03-box-tit">Taxonomía Exacta del Valor Económico Total (VET) — Lista para memorizar</div>
        <table class="cl-tbl">
          <thead><tr><th>Rama del VET</th><th>Categoría</th><th>Qué mide (y cómo responder en prueba)</th></tr></thead>
          <tbody>
            <tr><td><b>Valor de Uso (VU)</b></td><td>Uso Directo (VUD)</td><td style="text-align:left;font-family:inherit;">Consumo o disfrute <b>HOY</b> (madera, agua, pesca, turismo/recreación en parque).</td></tr>
            <tr><td><b>Valor de Uso (VU)</b></td><td>Uso Indirecto (VUI)</td><td style="text-align:left;font-family:inherit;">Funciones ecosistémicas <b>HOY</b> (captura de CO₂, regulación hídrica, polinización).</td></tr>
            <tr class="ra2-highlight-row"><td><b>Valor de Uso (VU)</b></td><td>Valor de Opción (VO)</td><td style="text-align:left;font-family:inherit;"><b>Tercera categoría propia dentro de Uso:</b> pagar hoy por mantener abierta la opción de uso potencial <b>FUTURO</b> (puede ser directo o indirecto más adelante).</td></tr>
            <tr><td><b>Valor de No Uso (VNU)</b></td><td>Valor de Existencia (VE)</td><td style="text-align:left;font-family:inherit;">Valorar que una especie/ecosistema exista (ej. huemul, ballenas) sin planear visitarlo nunca.</td></tr>
            <tr><td><b>Valor de No Uso (VNU)</b></td><td>Valor de Legado (VL)</td><td style="text-align:left;font-family:inherit;">Conservar el recurso hoy para que lo disfruten las <b>generaciones futuras</b>.</td></tr>
          </tbody>
        </table>
        <div class="g03-alert">
          <b>Nota Cuaderno (Ejercicio 2 — 40 años al 5,5%):</b> Tus costos unitarios ($352,23), inversión ($1.220.015,97) y beneficio anual ($782.160) están perfectos, pero <b>$12.550.637</b> es solo el VP de los beneficios sin restar la inversión inicial. Al restar −$1.220.016, el resultado exacto es <b>VANS = $11.330.621</b>.
        </div>
      </div>
      <div id="mt-g03-prueba" class="mt-box"></div>
    </div>
  </div>
  `;

  let g03Q1 = 100030;
  let g03H2 = 50;
  let g03Mp4 = 105;

  window.setG03Q1 = function(val) {
    g03Q1 = val;
    document.getElementById("g03-q1-ex").classList.toggle("primary", val === 100030);
    document.getElementById("g03-q1-rd").classList.toggle("primary", val === 100000);
    drawG03Ej1();
  };
  window.setG03H2 = function(h) {
    g03H2 = h;
    document.getElementById("g03-e2-h50").classList.toggle("primary", h === 50);
    document.getElementById("g03-e2-h30").classList.toggle("primary", h === 30);
    drawG03Ej2();
  };
  window.setG03Mp4 = function(p) {
    g03Mp4 = p;
    document.getElementById("g03-e4-p105").classList.toggle("primary", p === 105);
    document.getElementById("g03-e4-p95").classList.toggle("primary", p === 95);
    drawG03Ej4();
  };

  window.selG03Sub = function(key, btn) {
    document.querySelectorAll("#panel-guia_03dic .g03-sub").forEach(d => d.classList.remove("active"));
    const t = document.getElementById("g03-sub-" + key);
    if (t) t.classList.add("active");
    if (btn && btn.parentElement) {
      btn.parentElement.querySelectorAll(".act-btn").forEach(b => b.classList.remove("primary"));
      btn.classList.add("primary");
    }
    if (key === "ej1") drawG03Ej1();
    if (key === "ej2") drawG03Ej2();
    if (key === "ej3") drawG03Ej3();
    if (key === "ej2b") drawG03Ej2b();
    if (key === "ej4") drawG03Ej4();
    if (key === "vet") renderG03Vet();
  };

  window.drawG03Ej1 = function() {
    const rSoc = +document.getElementById("g03-e1-rs").value / 100;
    const rLic = +document.getElementById("g03-e1-rl").value / 100;
    const ext = +document.getElementById("g03-e1-ext").value;
    document.getElementById("g03-e1-rs-v").textContent = fmtDec(rSoc * 100, 1) + "%";
    document.getElementById("g03-e1-rl-v").textContent = fmtDec(rLic * 100, 1) + "%";
    document.getElementById("g03-e1-ext-v").textContent = fClp(ext);

    const Q0 = 70000, Pc0 = 5000, imp = 500, Pp0 = 4500, CmgP0 = 1500, CF0 = 60e6;
    const Q1 = g03Q1, dQ = Q1 - Q0, Pc1 = 3500, Pp1 = 3000, CmgP1 = 500, dCF = 20e6, CF1 = 80e6;
    const CmgS0 = CmgP0 + ext, CmgS1 = CmgP1 + ext;
    const InvP = 1e9, InvS = 800e6;

    const BN0 = Q0 * (Pp0 - CmgP0) - CF0;
    const BN1 = Q1 * (Pp1 - CmgP1) - CF1;
    const dBN = BN1 - BN0;
    const VANp = -InvP + dBN / rSoc;

    const AD = dQ * (Pc0 + Pc1) / 2;
    const ahorQ0 = Q0 * (CmgS0 - CmgS1);
    const cosDQ = dQ * CmgS1;
    const BNS = AD + ahorQ0 - cosDQ - dCF;
    const VANS = -InvS + BNS / rSoc;

    const dEC = (Pc0 - Pc1) * Q0 + 0.5 * (Pc0 - Pc1) * dQ;
    const dFisco = imp * dQ;
    const dExt = -ext * dQ;

    const fa10 = fFa(rLic, 10);
    const vpLic = BN1 * fa10;
    const maxPago = -InvP + vpLic;

    document.getElementById("g03-e1-kq1").textContent = fmtInt(Q1) + " pax";
    document.getElementById("g03-e1-kdq").textContent = "+" + fmtInt(dQ) + " nuevos viajes";
    document.getElementById("g03-e1-kvanp").textContent = fClp(VANp);
    document.getElementById("g03-e1-kvans").textContent = (VANS >= 0 ? "+" : "") + fClp(VANS);
    document.getElementById("g03-e1-klic").textContent = fClp(maxPago);
    document.getElementById("g03-e1-klics").textContent = maxPago < 0 ? "Paga $0 (pide subsidio)" : "Máx. oferta al Estado";

    renderNotebookSheet("ej1", {
      tag: "Ejercicio 1",
      titulo: "Ampliación de Aeropuerto (Externalidad + Impuesto + Licitación)",
      piden: "a) Gráfico, Q1 y precios · b) VAN Privado vs VANS · c) Licitación 10a al 16%",
      enunciado: "<p><b>1.</b> Suponga que el Estado está evaluando la conveniencia socio-económica de remodelar y ampliar el aeropuerto de una importante ciudad de provincia. El aeropuerto actual es de propiedad del Estado y tiene un flujo de pasajeros que embarcan/desembarcan de <b>70.000 personas por año</b>. Estos pasajeros pagan una tasa de embarque equivalente de <b>$5.000 cada uno</b>, el que incluye un <b>impuesto de $500</b>. Se estima que el costo marginal de embarcar/desembarcar pasajeros es constante e igual a <b>$1.500 por persona</b>. Por otra parte, los costos fijos alcanzan a <b>$60 millones por año</b>. Además, se estima que el funcionamiento del aeropuerto produce ruido y riesgos de accidentes a la población cercana. Esta externalidad negativa en la producción del servicio del aeropuerto se ha estimado que es constante e igual a <b>$200 por pasajero</b> desembarcado/embarcado.</p>\n<p>La remodelación y ampliación del aeropuerto requiere invertir <b>$1.000 millones</b> (inversión privada), que corregida a valores sociales alcanza al <b>80% de la inversión privada</b>. El nuevo aeropuerto tendría una capacidad máxima de embarcar/desembarcar pasajeros igual a <b>120.000 personas por año</b>, y gracias a la incorporación intensiva de tecnología, el costo marginal de embarque/desembarque descendería a <b>$500 por pasajero</b> (constante). Los costos fijos se incrementarían en <b>$20 millones por año</b>. En estas condiciones, la tasa de embarque disminuiría a <b>$3.500 por pasajero</b> (impuesto incluido).</p>\n<p>Estudios de demanda por transporte aéreo realizados por una consultora especializada estiman que la elasticidad-precio de la demanda por viajes hacia y desde esta ciudad ante variaciones en la tasa de embarque es <b>&minus;1,43</b> (<i>&epsilon; = (&Delta;Q/Q)/(&Delta;P/P)</i>) y que la demanda es lineal en el tramo relevante para la evaluación de este proyecto.</p>\n<p>Suponga que la tasa social de descuento es <b>12% real anual</b>. Que todos los valores monetarios están expresados en pesos del 2001 (de igual poder adquisitivo). Por simplicidad suponga que la demanda a un precio dado no crece con el tiempo y que la vida útil del proyecto se puede considerar como <b>infinita</b>.</p>\n<div class=\"nb-v-qs\">\n  <div class=\"nb-v-qs-tit\">Preguntas literales de la guía</div>\n  <div class=\"nb-v-qitem\"><b>a)</b> Represente gráficamente la situación con y sin proyecto en este mercado. Determine el nuevo flujo de pasajeros que pasarán por el aeropuerto. Los respectivos precios que pagan los consumidores, los precios que reciben los productores, los costos marginales privados y los sociales.</div>\n  <div class=\"nb-v-qitem\"><b>b)</b> Evalúe la conveniencia económica de la realización de este proyecto desde el punto de vista privado y para el conjunto de la sociedad.</div>\n  <div class=\"nb-v-qitem\"><b>c)</b> Suponga ahora que el Estado licitará este proyecto entre privados para que inviertan en el proyecto y lo administren por <b>10 años</b>. Si una empresa está interesada en participar en esa licitación, ¿cuánto es lo máximo que estaría dispuesta a pagar al Estado por desarrollar este proyecto si su costo de oportunidad del dinero es <b>16% real anual</b>? (Por simplicidad considere que no existe impuesto a las utilidades).</div>\n</div>",
      c1Tit: "1. Situación Actual (Sin Proyecto)",
      c1Kv: [
        ["Pasajeros (Q0)", "70.000 / año"],
        ["Tarifa Pc0 (Imp $500)", "$5.000 (Pp0 = $4.500)"],
        ["Cmg Privado / Social", "$1.500 / $" + fmtInt(CmgS0)],
        ["Costos Fijos (CF0)", "$60.000.000 / año"],
        ["Elasticidad (ε)", "-1,43 (lineal)"]
      ],
      c2Tit: "2. Con Proyecto (Ampliación)",
      c2Kv: [
        ["Inversión Priv / Soc", "$1.000M / $800M"],
        ["Capacidad máxima", "120.000 pax / año"],
        ["Tarifa Pc1 (Imp $500)", "$3.500 (Pp1 = $3.000)"],
        ["Cmg Privado / Social", "$500 / $" + fmtInt(CmgS1)],
        ["CF1 y Tasas", "$80M | r=12% ∞ · Lic 16% 10a"]
      ],
      trampas: [
        "<b>Impuesto $500:</b> el operador recibe Pp = Pc − $500; para el país es transferencia al Fisco.",
        "<b>Externalidad ($" + ext + "):</b> se SUMA al costo privado (CmgS = CmgP + $" + ext + ").",
        "<b>Licitación (c):</b> un privado nuevo evalúa todo <b>BN1</b> (no el incremental ΔBN), porque sin ganar obtiene $0."
      ],
      pasos: [
        {
          tit: "Saca el nuevo flujo Q1 con la elasticidad",
          concepto: "Elasticidad-Precio y Tope",
          why: "La tarifa cae 30% ((3.500−5.000)/5.000 = −0,30). Verifica que Q1 no supere el tope de 120.000.",
          por_que: "El pasajero reacciona a la tarifa total que paga de su bolsillo (Pc, con impuesto incluido), no al precio neto del operador (Pp). Siempre se valida la restricción física (120k pax) para no sobreestimar la demanda.",
          formula: "ΔQ = Q₀ · ε · [(Pc₁ − Pc₀) / Pc₀]   ⇒   Q₁ = min(Q₀ + ΔQ, Cap. máx)",
          eq: `ΔP/P₀ = ($3.500 − $5.000) / $5.000 = −0,30<br>ΔQ = 70.000 × (−1,43) × (−0,30) = +${fmtInt(dQ)} pax<br>Q₁ = 70.000 + ${fmtInt(dQ)} = ${fmtInt(Q1)} pax (≤ 120.000)`,
          res: `Q1 = ${fmtInt(Q1)} pax`,
          conecta: `↳ Q₁ = ${fmtInt(Q1)} pax entra en BN₁ (Paso 02) y en el trapecio AD (Paso 03).`
        },
        {
          tit: "Evalúa VAN Privado (incremental, perpetuo)",
          concepto: "Principio Incremental",
          why: "Resta el beneficio anual con proyecto menos el sin proyecto y divide por r = " + fmtDec(rSoc*100,1) + "%.",
          por_que: "El operador usa su ingreso neto de impuesto (Pp = $4.500 → $3.000) y su costo privado (no paga la externalidad del ruido de $" + ext + "/pax). Como el aeropuerto ya operaba ganando BN₀, el proyecto solo suma la diferencia ΔBN.",
          formula: "BN = Q·(Pp − CmgP) − CF   |   VANp = −InvP + (BN₁ − BN₀) / r",
          eq: `BN₀ = 70.000 × ($4.500 − $1.500) − $60.000.000 = ${fClp(BN0)}<br>BN₁ = ${fmtInt(Q1)} × ($3.000 − $500) − $80.000.000 = ${fClp(BN1)}<br>ΔBN = ${fClp(BN1)} − ${fClp(BN0)} = ${fClp(dBN)}<br>VANp = −$1.000.000.000 + ${fClp(dBN)} / ${fmtDec(rSoc,3)} = −$1.000M + ${fClp(dBN / rSoc)}`,
          res: `VANp = ${fClp(VANp)}`,
          conecta: `↳ Guarda BN₁ = ${fClp(BN1)}: lo necesitarás íntegro para la licitación del Paso 05.`
        },
        {
          tit: "Calcula Beneficio Neto Social Anual (Eficiencia)",
          concepto: "Enfoque Eficiencia (Fontaine)",
          why: "Suma el trapecio AD + ahorro en los 70k viajes antiguos, y resta el costo social de nuevos viajes y ΔCF ($20M).",
          por_que: "El trapecio AD valora los nuevos viajes a tarifa CON impuesto (disposición real a pagar del usuario), mientras que los costos incorporan el ruido (CmgS = CmgP + $" + ext + "). En los 70k viajes antiguos el beneficio es el ahorro de recursos reales al bajar CmgS de $" + fmtInt(CmgS0) + " a $" + fmtInt(CmgS1) + ".",
          formula: "BNS = ΔQ·(Pc₀+Pc₁)/2 + Q₀·(CmgS₀ − CmgS₁) − ΔQ·CmgS₁ − ΔCF",
          eq: `AD = ${fmtInt(dQ)} × ($5.000 + $3.500) / 2 = ${fClp(AD)}<br>Ahorro Q₀ = 70.000 × ($${fmtInt(CmgS0)} − $${fmtInt(CmgS1)}) = ${fClp(ahorQ0)}<br>Costo ΔQ = ${fmtInt(dQ)} × $${fmtInt(CmgS1)} = ${fClp(cosDQ)}  |  ΔCF = $80M − $60M = $20.000.000<br>BNS = ${fClp(AD)} + ${fClp(ahorQ0)} − ${fClp(cosDQ)} − $20.000.000`,
          res: `BNS = ${fClp(BNS)}/año`,
          conecta: `↳ Este BNS = ${fClp(BNS)}/año pasa al numerador del VANS en el Paso 04.`
        },
        {
          tit: "Calcula el VANS perpetuo (y cuadra con Agencia)",
          concepto: "Brecha Privado vs. Social",
          why: "Descuenta BNS en perpetuidad al " + fmtDec(rSoc*100,1) + "% y resta la inversión social ($800M).",
          por_que: "¿Por qué el privado pierde (" + fClp(VANp) + ") y el país gana (" + (VANS>=0?"+":"") + fClp(VANS) + ")? Porque bajar la tarifa transfiere un excedente masivo a los pasajeros (ΔEC = +" + fClp(dEC) + "/año) que el operador no captura, el Fisco recauda +" + fClp(dFisco) + "/año extra y la inversión social cuesta $200M menos.",
          formula: "VANS = −InvS + BNS / r   ≡   (ΔEC + ΔOp + ΔFisco + ΔExt) / r − InvS",
          eq: `VP(BNS) = ${fClp(BNS)} / ${fmtDec(rSoc,3)} = ${fClp(BNS / rSoc)}<br>VANS = −$800.000.000 + ${fClp(BNS / rSoc)}<br>Agencia/año: ΔEC(${fClp(dEC)}) + ΔOp(${fClp(dBN)}) + ΔFisco(${fClp(dFisco)}) + ΔExt(${fClp(dExt)}) = ${fClp(BNS)}`,
          res: `VANS = ${(VANS>=0?"+":"")+fClp(VANS)}`,
          conecta: `↳ Comprueba el cuadre exacto Eficiencia ≡ Agencia en la tabla inferior derecha.`
        },
        {
          tit: "Calcula el pago máximo en la licitación (c)",
          concepto: "Costo de Oportunidad Licitante",
          why: "Trae BN1 completo por 10 años al " + fmtDec(rLic*100,1) + "% (FA = " + fmtDec(fa10,4) + ") y resta la inversión privada ($1.000M).",
          por_que: "Clave de certamen: a diferencia del Paso 02 (donde el Estado ya ganaba BN₀), un privado nuevo que postula a la licitación parte en $0 si no se la adjudica; por lo tanto, evalúa el flujo completo BN₁ descontado a su tasa exigida (" + fmtDec(rLic*100,1) + "%) durante 10 años.",
          formula: "Pago máx = −InvP + BN₁ · FA(r_lic, 10)",
          eq: `FA(${fmtDec(rLic*100,1)}%, 10) = [1 − (1 + ${fmtDec(rLic,3)})⁻¹⁰] / ${fmtDec(rLic,3)} = ${fmtDec(fa10,4)}<br>VP(BN₁) = ${fClp(BN1)} × ${fmtDec(fa10,4)} = ${fClp(vpLic)}<br>Pago máx = −$1.000.000.000 + ${fClp(vpLic)}`,
          res: maxPago < 0 ? `Paga $0 (subsidio ${fClp(-maxPago)})` : `Máx. ${fClp(maxPago)}`,
          conecta: maxPago < 0 ? `↳ Al dar negativo, ningún privado pagará: el Estado debe licitar con subsidio mínimo de ${fClp(-maxPago)}.` : `↳ Oferta tope racional que un privado pagaría al Estado por la concesión.`
        }
      ],
      cierre: `<b>En primer lugar</b>, privadamente el proyecto no conviene (<b>VANp = ${fClp(VANp)}</b>) porque la rebaja tarifaria de $5.000 a $3.500 impide recuperar la inversión privada. <b>Sin embargo</b>, socialmente es muy rentable (<b>VANS = ${(VANS>=0?"+":"")+fClp(VANS)}</b>) por el ahorro real de costos en los 70.000 viajes base y el gran aumento del excedente del consumidor. <b>En consecuencia</b>, conviene ejecutarlo como obra pública o concesión ${maxPago < 0 ? "con subsidio estatal mínimo de " + fClp(-maxPago) : "cobrando hasta " + fClp(maxPago)}.`
    });

    document.getElementById("g03-e1-tbl").innerHTML = `
      <table class="cl-tbl">
        <thead><tr><th>Enfoque</th><th>Componente</th><th>Monto Anual</th></tr></thead>
        <tbody>
          <tr><td>Eficiencia</td><td style="text-align:left;">Aumento Disponibilidad (AD)</td><td>${fClp(AD)}</td></tr>
          <tr><td>Eficiencia</td><td style="text-align:left;">Ahorro Q0 (70.000 × $1.000)</td><td>${fClp(ahorQ0)}</td></tr>
          <tr><td>Eficiencia</td><td style="text-align:left;">Costo social nuevos viajes (ΔQ × $${fmtInt(CmgS1)})</td><td>${fClp(-cosDQ)}</td></tr>
          <tr><td>Eficiencia</td><td style="text-align:left;">Incremento Costos Fijos (ΔCF)</td><td>${fClp(-dCF)}</td></tr>
          <tr class="ra2-highlight-row"><td><b>Total</b></td><td style="text-align:left;"><b>Beneficio Neto Social Anual (BNS)</b></td><td><b>${fClp(BNS)}</b></td></tr>
          <tr><td>Agencia</td><td style="text-align:left;">ΔEC (${fClp(dEC)}) + Op (${fClp(dBN)}) + Fisco (${fClp(dFisco)}) + Ext (${fClp(dExt)})</td><td><b>${fClp(dEC+dBN+dFisco+dExt)}</b></td></tr>
        </tbody>
      </table>`;
    document.getElementById("g03-e1-lic-box").innerHTML = maxPago < 0
      ? `<b>(c) Licitación 10 años al ${fmtDec(rLic*100,1)}%:</b> VP(BN<sub>1</sub>) = ${fClp(vpLic)} &lt; Inversión $1.000M ⇒ El privado <b>no pagaría nada ($0)</b> y pediría un <b>subsidio mínimo de ${fClp(-maxPago)}</b>.`
      : `<b>(c) Licitación 10 años al ${fmtDec(rLic*100,1)}%:</b> El privado estaría dispuesto a pagar hasta <b>${fClp(maxPago)}</b> al Estado.`;

    const svg = document.getElementById("svg-g03-ej1");
    if (svg) {
      svg.innerHTML = "";
      addDefs(svg);
      const M = { l: 84, r: 52, t: 28, b: 52 }, W = 540, H = 325;
      const sx = q => M.l + (q / 125000) * (W - M.l - M.r);
      const sy = p => H - M.b - (p / 6000) * (H - M.t - M.b);
      drawAxesPizarra(svg, M.l, M.t, W - M.r, H - M.b, "Tarifa / Costo ($)", "Pasajeros / año");

      // Areas sombreadas
      el("rect", { x: sx(0), y: sy(CmgS0), width: sx(Q0) - sx(0), height: sy(CmgS1) - sy(CmgS0), fill: "rgba(5,150,105,0.20)", stroke: "#059669", "stroke-width": "1.3" }, svg);
      el("polygon", { points: `${sx(Q0)},${sy(CmgS1)} ${sx(Q1)},${sy(CmgS1)} ${sx(Q1)},${sy(Pc1)} ${sx(Q0)},${sy(Pc0)}`, fill: "rgba(29,78,216,0.18)", stroke: "#1D4ED8", "stroke-width": "1.3" }, svg);

      // Lineas guia horizontales hacia el eje Y
      el("line", { x1: M.l, y1: sy(Pc0), x2: sx(Q0), y2: sy(Pc0), stroke: "#475569", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);
      el("line", { x1: M.l, y1: sy(Pc1), x2: sx(Q1), y2: sy(Pc1), stroke: "#1D4ED8", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);

      // Recta de demanda EXACTA pasando por E0(Q0, Pc0) y E1(Q1, Pc1)
      const mPend = (Pc0 - Pc1) / (Q1 - Q0);
      const pInt = Pc0 + mPend * Q0;
      const qTop = Math.max(0, (pInt - 5900) / mPend);
      const pTop = pInt - mPend * qTop;
      const qBot = 120000;
      const pBot = Math.max(0, pInt - mPend * qBot);
      el("line", { x1: sx(qTop), y1: sy(pTop), x2: sx(qBot), y2: sy(pBot), stroke: "#0F172A", "stroke-width": "2.6" }, svg);

      // Pisos de Costo Marginal Social (CmgS0 y CmgS1)
      el("line", { x1: M.l, y1: sy(CmgS0), x2: sx(Q0), y2: sy(CmgS0), stroke: "#DC2626", "stroke-width": "2.2" }, svg);
      el("line", { x1: M.l, y1: sy(CmgS1), x2: sx(120000), y2: sy(CmgS1), stroke: "#059669", "stroke-width": "2.2" }, svg);

      // Lineas guia verticales hacia el eje X
      el("line", { x1: sx(Q0), y1: sy(Pc0), x2: sx(Q0), y2: H - M.b, stroke: "#64748B", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);
      el("line", { x1: sx(Q1), y1: sy(Pc1), x2: sx(Q1), y2: H - M.b, stroke: "#1D4ED8", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);

      // Etiquetas numericas en eje Y
      [
        [Pc0,   "Pc0 $" + fmtInt(Pc0),    "#0F172A"],
        [Pc1,   "Pc1 $" + fmtInt(Pc1),    "#1D4ED8"],
        [CmgS0, "CmgS0 $" + fmtInt(CmgS0), "#DC2626"],
        [CmgS1, "CmgS1 $" + fmtInt(CmgS1), "#059669"]
      ].forEach(([pv, lb, col]) => {
        const ty = el("text", { x: M.l - 7, y: sy(pv) + 3.5, fill: col, "font-size": "9.4", "font-weight": "800", "text-anchor": "end" }, svg);
        ty.textContent = lb;
      });

      // Llave visual caida de tarifa (-$1.500 / -30%)
      el("line", { x1: M.l + 14, y1: sy(Pc0) + 3, x2: M.l + 14, y2: sy(Pc1) - 3, stroke: "#DC2626", "stroke-width": "1.6" }, svg);
      drawPill(svg, M.l + 20, sy((Pc0 + Pc1) / 2), "↓ -$1.500 (-30%)", "#DC2626", "#FEF2F2", "start", "9.2");

      // Puntos E0 y E1
      el("circle", { cx: sx(Q0), cy: sy(Pc0), r: 5, fill: "#0F172A", stroke: "#FFF", "stroke-width": "1.5" }, svg);
      el("circle", { cx: sx(Q1), cy: sy(Pc1), r: 5, fill: "#1D4ED8", stroke: "#FFF", "stroke-width": "1.5" }, svg);
      drawPill(svg, sx(Q0) + 8, sy(Pc0) - 14, "E0", "#0F172A", "#FFFFFF", "start", "9.5");
      drawPill(svg, sx(Q1) + 8, sy(Pc1) - 13, "E1", "#1D4ED8", "#EFF6FF", "start", "9.5");

      // Etiquetas de curvas a la derecha
      drawPill(svg, sx(qBot) + 6, sy(pBot), "D", "#0F172A", "#FFFFFF", "start", "9.5");
      drawPill(svg, sx(120000) + 6, sy(CmgS1), "CmgS1", "#059669", "#ECFDF5", "start", "9.0");

      // Valores en millones dentro de las areas sombreadas
      const netoDQ = AD - cosDQ;
      drawPill(svg, sx(Q0 * 0.5), sy((CmgS0 + CmgS1) / 2), `Ahorro Q0: +$${fmtDec(ahorQ0 / 1e6, 1)}M`, "#059669", "#ECFDF5", "middle", "9.3");
      drawPill(svg, sx((Q0 + Q1) / 2), sy(2350), `Neto nuevos: +$${fmtDec(netoDQ / 1e6, 1)}M`, "#1D4ED8", "#EFF6FF", "middle", "9.2");
      drawPill(svg, sx((Q0 + Q1) / 2), H - M.b - 13, `+${fmtInt(dQ)} pax`, "#1D4ED8", "#FFFFFF", "middle", "8.6");

      // Etiquetas numericas en eje X
      const t1 = el("text", { x: sx(Q0), y: H - M.b + 15, fill: "#0F172A", "font-size": "9.4", "font-weight": "800", "text-anchor": "middle" }, svg);
      t1.textContent = "Q0 (70.000)";
      const t2 = el("text", { x: sx(Q1), y: H - M.b + 15, fill: "#1D4ED8", "font-size": "9.4", "font-weight": "800", "text-anchor": "middle" }, svg);
      t2.textContent = `Q1 (${fmtInt(Q1)})`;
    }
  };

  window.drawG03Ej2 = function() {
    const r = +document.getElementById("g03-e2-r").value / 100;
    const incEmb = document.getElementById("g03-e2-emb").checked;
    const esPeaje = document.getElementById("g03-e2-peaje").checked;
    document.getElementById("g03-e2-r-v").textContent = fmtDec(r * 100, 1) + "%";

    const fImp = 1.06 / (1.19 * 1.11), fNac = 1 / 1.19;
    const invS = 2e9 * (0.07 * 1 + 0.09 * 0.8 + 0.17 * 0.7 + 0.25 * fImp + 0.27 * fNac);
    const cmgS = 1000 * (0.08 * 1 + 0.10 * 0.8 + 0.05 * 0.7 + 0.47 * fImp + 0.22 * fNac);
    const emb = incEmb ? 50e6 : 0;
    const LR = 100000 * cmgS;
    const AD = 150000 * (2000 + 100) / 2;
    const VSP = LR + AD;
    const BNS = VSP - (esPeaje ? 0 : 250000 * 100);
    const fa = fFa(r, g03H2);
    const VANS = -invS + emb + BNS * fa;

    document.getElementById("g03-e2-kinv").textContent = fClp(invS);
    document.getElementById("g03-e2-kcmg").textContent = fClp(cmgS, 2) + " / pax";
    document.getElementById("g03-e2-kbns").textContent = fClp(BNS);
    document.getElementById("g03-e2-kbnss").textContent = esPeaje ? "VSP = LR + AD ($100 peaje)" : "VSP − $25M (costo cruce)";
    document.getElementById("g03-e2-kvans").textContent = (VANS >= 0 ? "+" : "") + fClp(VANS);
    document.getElementById("g03-e2-kvanss").textContent = VANS >= 0 ? `Conviene (${g03H2}a, FA=${fmtDec(fa,3)})` : "No conviene";

    renderNotebookSheet("ej2", {
      tag: "Ejercicio 2",
      titulo: "Construcción de Puente vs. Barcaza (IVA + Arancel + Divisa + MO)",
      piden: "Determinar si conviene construir el puente para el país (VANS)",
      enunciado: "<p><b>2.</b> Se estudia la factibilidad de construir un puente que permita mejorar el sistema de transporte entre dos ciudades separadas por un río. En la actualidad la travesía se realiza a través de una línea de barcaza de propiedad privada cuya tarifa es de <b>$2.000 por pasajero</b> de ida o de vuelta y se venden <b>100.000 pasajes al año</b>. El costo de operación anual de la línea es aproximadamente <b>$1.000 por pasaje</b>. En este país el transporte colectivo no paga IVA y los empresarios del transporte no tienen derecho a recuperar IVA de las compras.</p>\n<p>Los costos de insumos importados incluyen un <b>arancel a la importación de 11%</b> sobre el precio CIF (insumos colocados sobre la embarcación en el puerto nacional de recepción). Incluye además costos de internación, transporte y almacenamiento de los repuestos importados. Por las rentas provenientes del servicio de transporte en el canal, el empresario paga una tasa de <b>impuesto a la renta anual de 45%</b>. De los activos con que cuenta la empresa sólo las embarcaciones tienen uso alternativo: están avaluadas comercialmente en <b>$40.000.000</b> (similar al valor libro) y su costo de oportunidad es <b>mayor en un 25%</b>.</p>\n<p>El MOP tiene proyectado construir un puente que reduciría el costo de ir desde una ciudad a otra a sólo <b>$100 por persona</b>. Con este costo, se estima que el número de personas que atravesarán el canal aumente a <b>250.000 por año</b>. El costo del puente, a precio de mercado con impuestos incluidos, se estima en <b>2.000 millones de pesos</b>.</p>\n<div class=\"nb-v-tbl-grid\">\n  <div class=\"nb-v-tbl-box\">\n    <div class=\"nb-v-tbl-cap\">Estructura Costos Barcaza ($1.000/pax · IVA incl.)</div>\n    <table class=\"nb-v-tbl\">\n      <thead><tr><th>Componentes</th><th>%</th></tr></thead>\n      <tbody>\n        <tr><td>Mano de Obra Calificada</td><td>8%</td></tr>\n        <tr><td>Mano de Obra Semi Calificada</td><td>10%</td></tr>\n        <tr><td>Mano de Obra no Calificada</td><td>5%</td></tr>\n        <tr><td>Combustibles y lubricantes</td><td>35%</td></tr>\n        <tr><td>Repuestos importados</td><td>12%</td></tr>\n        <tr><td>Repuestos nacionales</td><td>15%</td></tr>\n        <tr><td>Depreciación legal</td><td>5%</td></tr>\n        <tr><td>Intereses</td><td>3%</td></tr>\n        <tr><td>Gastos varios</td><td>7%</td></tr>\n      </tbody>\n    </table>\n  </div>\n  <div class=\"nb-v-tbl-box\">\n    <div class=\"nb-v-tbl-cap\">Estructura Inversión Puente ($2.000M · Imp. incl.)</div>\n    <table class=\"nb-v-tbl\">\n      <thead><tr><th>Componentes</th><th>%</th></tr></thead>\n      <tbody>\n        <tr><td>Mano de Obra Calificada</td><td>7%</td></tr>\n        <tr><td>Mano de Obra Semi Calificada</td><td>9%</td></tr>\n        <tr><td>Mano de Obra no Calificada</td><td>17%</td></tr>\n        <tr><td>Combustibles y lubricantes</td><td>5%</td></tr>\n        <tr><td>Repuestos importados</td><td>20%</td></tr>\n        <tr><td>Repuestos nacionales</td><td>15%</td></tr>\n        <tr><td>Depreciación legal</td><td>10%</td></tr>\n        <tr><td>Intereses</td><td>5%</td></tr>\n        <tr><td>Gastos varios</td><td>12%</td></tr>\n      </tbody>\n    </table>\n  </div>\n</div>\n<p>El puente se construirá en un año. Su vida útil es de <b>50 años</b> y sus costos de mantención anual son despreciables. Se supone que el actual sistema de barcaza se mantendrá también durante <b>30 años</b>, manteniendo el flujo de pasajeros, en ambos casos, constante en el tiempo.</p>\n<ul class=\"nb-v-params\">\n  <li>El precio de la <b>divisa social</b> es superior en un <b>6%</b> a la tasa oficial.</li>\n  <li>El precio sombra de la <b>mano de obra semi calificada</b> es un <b>20% inferior</b> al precio de mercado y el de la <b>no calificada</b> un <b>30% inferior</b>.</li>\n  <li>La <b>tasa social de descuento</b> es de un <b>12%</b>.</li>\n</ul>\n<div class=\"nb-v-qs\">\n  <div class=\"nb-v-qs-tit\">Pregunta literal de la guía</div>\n  <div class=\"nb-v-qitem\">Determinar si es conveniente la construcción desde el punto de vista del país.</div>\n</div>",
      c1Tit: "1. Actualidad (Barcaza)",
      c1Kv: [
        ["Pasajes y Tarifa", "100.000 pax · $2.000"],
        ["Costo op. privado", "$1.000 / pasaje (c/IVA)"],
        ["Estructura MO barc.", "MOC 8% · MOSC 10% · MONC 5%"],
        ["Imp / Nac barc.", "Imp 47% · Nac 22% · Dep/Int 8%"],
        ["Rescate barcazas", "$40M × 1,25 = +$50M (t=0)"]
      ],
      c2Tit: "2. Proyecto (Puente MOP)",
      c2Kv: [
        ["Pasajes y Costo cruce", "250.000 pax · $100"],
        ["Inversión privada", "$2.000.000.000 (c/IVA)"],
        ["Estructura MO puente", "MOC 7% · MOSC 9% · MONC 17%"],
        ["Imp / Nac puente", "Imp 25% · Nac 27% · Dep/Int 15%"],
        ["Horizonte y TSD", "50 años (barc 30a) · r = 12%"]
      ],
      trampas: [
        "<b>Depreciación, Intereses e Imp. Renta (45%):</b> valen <b>$0</b> en el flujo social (no son consumo real de recursos).",
        "<b>Cascada importados:</b> F<sub>imp</sub> = 1,06 / (1,19 × 1,11) = <b>0,8025</b>; nacionales afectos: 1 / 1,19 = <b>0,8403</b>.",
        "<b>Ojo con tu cuaderno:</b> en el PDF oficial la TSD es <b>12%</b> (no 6%) y las barcazas liberan <b>+$50M</b> en t=0."
      ],
      pasos: [
        {
          tit: "Anota los factores sociales en la esquina de tu hoja",
          concepto: "Precios Sombra SNI",
          why: "Se repiten idénticos en la tabla del puente y en la de la barcaza.",
          por_que: "IVA (19%) y arancel (11%) son transferencias internas al Fisco, por eso se dividen. Luego los bienes importados se multiplican por 1,06 (escasez social de divisas) y la mano de obra semi/no calificada refleja menor costo de oportunidad por desempleo (0,80 y 0,70).",
          formula: "F_imp = FCSD / [(1+IVA)·(1+t_a)]   |   F_nac = 1 / (1+IVA)",
          eq: `F_imp = 1,06 / (1,19 × 1,11) = 1,06 / 1,3209 = ${fmtDec(fImp,4)}<br>F_nac = 1 / 1,19 = ${fmtDec(fNac,4)}  |  MOC = 1,0 · MOSC = 0,8 · MONC = 0,7`,
          res: "Factores listos",
          conecta: "↳ Estos factores limpian tanto la inversión (Paso 02) como la barcaza (Paso 03)."
        },
        {
          tit: "Corrige la Inversión del Puente ($2.000M)",
          concepto: "Exclusión Contable / Financiera",
          why: "Multiplica cada % por $2.000M y su factor; omite Depreciación (10%) e Intereses (5%).",
          por_que: "La depreciación no es flujo real de recursos (el puente ya se descuenta íntegro en t=0) y los intereses son una transferencia entre deudor y acreedor, no cemento ni horas de trabajo.",
          formula: "I_s = ∑ (Monto_i · FC_i)   [Dep = $0; Intereses = $0]",
          eq: `MO: $140M×1 + $180M×0,8 + $340M×0,7 = $140M + $144M + $238M = $522M<br>Imp (25%): $500M × ${fmtDec(fImp,4)} = ${fClp(500e6*fImp)}  |  Nac (27%): $540M × ${fmtDec(fNac,4)} = ${fClp(540e6*fNac)}<br>I_s = $522M + ${fClp(500e6*fImp)} + ${fClp(540e6*fNac)} (Dep 10% e Int 5% = $0)`,
          res: `Is = ${fClp(invS)}`,
          conecta: `↳ I_s = ${fClp(invS)} entra negativo en t=0 en el Paso 05.`
        },
        {
          tit: "Corrige el Costo Marginal de la Barcaza ($1.000/u)",
          concepto: "Recursos Liberados Reales",
          why: "Aplica los mismos factores sobre $1.000; omite Depreciación (5%) e Intereses (3%).",
          por_que: "Al reemplazar la barcaza por el puente, el país ahorra combustible, repuestos y tripulación en los 100k viajes actuales. Valorarlo a costo social (y no a la tarifa de $2.000) evita contar utilidades privadas del naviero como ahorro de recursos.",
          formula: "CmgS_barc = ∑ (CP_i · FC_i)",
          eq: `MO: $80×1 + $100×0,8 + $50×0,7 = $80 + $80 + $35 = $195<br>Imp (47%): $470 × ${fmtDec(fImp,4)} = ${fClp(470*fImp,2)}  |  Nac (22%): $220 × ${fmtDec(fNac,4)} = ${fClp(220*fNac,2)}<br>CmgS = $195 + ${fClp(470*fImp,2)} + ${fClp(220*fNac,2)} (Dep 5% e Int 3% = $0)`,
          res: `CmgS = ${fClp(cmgS,2)}/pax`,
          conecta: `↳ Multiplicado por 100.000 pasajes genera la Liberación de Recursos (LR) del Paso 04.`
        },
        {
          tit: "Saca Beneficio Social Anual (LR + AD)",
          concepto: "VSP = Liberación + Disponibilidad",
          why: "Liberas recursos en 100k viajes (LR) y sumas el trapecio de 150k viajes nuevos (AD)." + (esPeaje ? "" : " Resta 250k × $100 de costo de cruce."),
          por_que: "Los 100k viajeros antiguos liberan recursos de la barcaza (LR) y los 150k viajeros nuevos revelan su disposición a pagar bajo el trapecio de demanda (AD)." + (esPeaje ? " Al tratar $100 como peaje, es transferencia y no resta al BNS." : " Como los $100 son costo real de cruce, se restan en los 250k viajes totales."),
          formula: "VSP = Q₀·CmgS_barc + (Q₁ − Q₀)·(P₀ + P₁)/2   |   BNS = VSP − CS_puente",
          eq: `LR = 100.000 × ${fClp(cmgS,2)} = ${fClp(LR)}<br>AD = (250.000 − 100.000) × ($2.000 + $100) / 2 = 150.000 × $1.050 = ${fClp(AD)}<br>BNS = ${fClp(LR)} + ${fClp(AD)}${esPeaje ? " (peaje = transferencia $0)" : " − 250.000 × $100 ($25.000.000)"}`,
          res: `BNS = ${fClp(BNS)}/año`,
          conecta: `↳ Este flujo anual se actualiza por ${g03H2} años en el Paso 05.`
        },
        {
          tit: "Descuenta a " + g03H2 + " años al " + fmtDec(r*100,1) + "% y suma rescate",
          concepto: "Costo de Oportunidad de Activos",
          why: "Calcula FA(" + fmtDec(r*100,1) + "%, " + g03H2 + ") = " + fmtDec(fa,4) + ", resta Is y suma +$50M de barcazas.",
          por_que: "Las barcazas desplazadas quedan libres para trabajar en otra ruta: su beneficio social en t=0 es su costo de oportunidad alternativo ($40M × 1,25 = +$50M). El impuesto a la renta de 45% que pagaba el naviero es solo transferencia.",
          formula: "VANS = −I_s + Rescate_barcazas + BNS · FA(r, n)",
          eq: `FA(${fmtDec(r*100,1)}%, ${g03H2}) = [1 − (1 + ${fmtDec(r,3)})^(-${g03H2})] / ${fmtDec(r,3)} = ${fmtDec(fa,4)}<br>VP(BNS) = ${fClp(BNS)} × ${fmtDec(fa,4)} = ${fClp(BNS * fa)}  |  Rescate = ${incEmb ? "$40M × 1,25 = +$50M" : "$0"}<br>VANS = −${fClp(invS)} + ${fClp(emb)} + ${fClp(BNS * fa)}`,
          res: `VANS = ${(VANS>=0?"+":"")+fClp(VANS)}`,
          conecta: VANS >= 0 ? "↳ VANS > 0: conviene construir el puente." : "↳ VANS < 0: no conviene construir bajo estos supuestos."
        }
      ],
      cierre: `<b>Primero</b>, al depurar IVA, arancel, depreciación e intereses, la inversión social cae a <b>${fClp(invS)}</b> y el rescate alternativo de las barcazas suma <b>+${fClp(emb)}</b> en t=0. <b>Luego</b>, la liberación de recursos de la barcaza (LR) más el tráfico inducido (AD) generan <b>${fClp(BNS)}/año</b>. <b>En consecuencia</b>, el proyecto alcanza un <b>VANS = ${(VANS>=0?"+":"")+fClp(VANS)}</b> (${g03H2} años al ${fmtDec(r*100,1)}%), por lo que <b>${VANS>=0?"conviene construirlo":"no conviene construirlo"}</b>.`
    });

    document.getElementById("g03-e2-tbl").innerHTML = `
      <table class="cl-tbl">
        <thead><tr><th>Partida</th><th>Cálculo</th><th>Valor Social</th></tr></thead>
        <tbody>
          <tr><td style="text-align:left;">Inversión Social Puente (t=0)</td><td style="text-align:left;">$2.000M ponderado por factores sociales</td><td>-${fClp(invS)}</td></tr>
          <tr><td style="text-align:left;">Embarcaciones liberadas (t=0)</td><td style="text-align:left;">$40.000.000 × (1 + 0,25)</td><td>+${fClp(emb)}</td></tr>
          <tr><td style="text-align:left;">Liberación de Recursos (LR anual)</td><td style="text-align:left;">100.000 pax × ${fClp(cmgS,2)}</td><td>+${fClp(LR)}</td></tr>
          <tr><td style="text-align:left;">Aumento en Disponibilidad (AD anual)</td><td style="text-align:left;">150.000 pax × ($2.000 + $100) / 2</td><td>+${fClp(AD)}</td></tr>
          <tr><td style="text-align:left;">Costo cruce puente ($100/pax)</td><td style="text-align:left;">${esPeaje ? "Transferencia (peaje = $0)" : "250.000 pax × $100"}</td><td>${esPeaje ? "$0" : "-$25.000.000"}</td></tr>
          <tr class="ra2-highlight-row"><td style="text-align:left;"><b>VANS (${g03H2} años al ${fmtDec(r*100,1)}%)</b></td><td style="text-align:left;"><b>FA = ${fmtDec(fa,4)}</b></td><td><b>${(VANS>=0?"+":"")+fClp(VANS)}</b></td></tr>
        </tbody>
      </table>`;

    const svg = document.getElementById("svg-g03-ej2");
    if (svg) {
      svg.innerHTML = "";
      addDefs(svg);
      const M = { l: 84, r: 52, t: 28, b: 52 }, W = 540, H = 325;
      const sx = q => M.l + (q / 285000) * (W - M.l - M.r);
      const sy = p => H - M.b - (p / 2350) * (H - M.t - M.b);
      drawAxesPizarra(svg, M.l, M.t, W - M.r, H - M.b, "Tarifa / Costo ($)", "Pasajes / año");

      const q0 = 100000, q1 = 250000, p0 = 2000, p1 = 100;

      // Areas principales: LR (verde) y AD (azul)
      el("rect", { x: sx(0), y: sy(cmgS), width: sx(q0) - sx(0), height: sy(0) - sy(cmgS), fill: "rgba(5,150,105,0.20)", stroke: "#059669", "stroke-width": "1.3" }, svg);
      el("polygon", { points: `${sx(q0)},${sy(0)} ${sx(q1)},${sy(0)} ${sx(q1)},${sy(p1)} ${sx(q0)},${sy(p0)}`, fill: "rgba(29,78,216,0.18)", stroke: "#1D4ED8", "stroke-width": "1.3" }, svg);

      // Franja inferior si $100/pax es costo real de cruce (resta -$25M)
      if (!esPeaje) {
        el("rect", { x: sx(0), y: sy(p1), width: sx(q1) - sx(0), height: sy(0) - sy(p1), fill: "rgba(220,38,38,0.26)", stroke: "#DC2626", "stroke-width": "1.1" }, svg);
      }

      // Guias horizontales hacia eje Y
      el("line", { x1: M.l, y1: sy(p0), x2: sx(q0), y2: sy(p0), stroke: "#475569", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);
      el("line", { x1: M.l, y1: sy(cmgS), x2: sx(q0), y2: sy(cmgS), stroke: "#059669", "stroke-width": "2.2" }, svg);
      el("line", { x1: M.l, y1: sy(p1), x2: sx(q1), y2: sy(p1), stroke: esPeaje ? "#64748B" : "#DC2626", "stroke-dasharray": esPeaje ? "4,3" : "none", "stroke-width": esPeaje ? "1.3" : "1.9" }, svg);

      // Recta de demanda pasando exactamente por E0(100k, $2.000) y E1(250k, $100)
      const mP = (p0 - p1) / (q1 - q0);
      const pInt = p0 + mP * q0;
      const qTop = (pInt - 2300) / mP;
      const qBot = pInt / mP;
      el("line", { x1: sx(qTop), y1: sy(2300), x2: sx(qBot), y2: sy(0), stroke: "#0F172A", "stroke-width": "2.5" }, svg);

      // Guias verticales hacia eje X
      el("line", { x1: sx(q0), y1: sy(p0), x2: sx(q0), y2: H - M.b, stroke: "#64748B", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);
      el("line", { x1: sx(q1), y1: sy(p1), x2: sx(q1), y2: H - M.b, stroke: "#1D4ED8", "stroke-dasharray": "4,3", "stroke-width": "1.2" }, svg);

      // Etiquetas numericas eje Y
      [
        [p0,   "P0 $2.000", "#0F172A"],
        [cmgS, "CmgS $" + fmtInt(cmgS), "#059669"],
        [p1,   (esPeaje ? "Peaje " : "P1 ") + "$100", esPeaje ? "#475569" : "#DC2626"]
      ].forEach(([pv, lb, col]) => {
        const ty = el("text", { x: M.l - 7, y: sy(pv) + 3.5, fill: col, "font-size": "9.3", "font-weight": "800", "text-anchor": "end" }, svg);
        ty.textContent = lb;
      });

      // Llave caida tarifa (-$1.900)
      el("line", { x1: M.l + 14, y1: sy(p0) + 3, x2: M.l + 14, y2: sy(p1) - 3, stroke: "#DC2626", "stroke-width": "1.5" }, svg);
      drawPill(svg, M.l + 20, sy(1380), "↓ -$1.900", "#DC2626", "#FEF2F2", "start", "9.1");

      // Puntos E0 y E1
      el("circle", { cx: sx(q0), cy: sy(p0), r: 5, fill: "#0F172A", stroke: "#FFF", "stroke-width": "1.5" }, svg);
      el("circle", { cx: sx(q1), cy: sy(p1), r: 5, fill: "#1D4ED8", stroke: "#FFF", "stroke-width": "1.5" }, svg);
      drawPill(svg, sx(q0) + 8, sy(p0) - 13, "E0", "#0F172A", "#FFFFFF", "start", "9.4");
      drawPill(svg, sx(q1) + 8, sy(p1) - 13, "E1", "#1D4ED8", "#EFF6FF", "start", "9.4");
      drawPill(svg, sx(qTop) + 8, sy(2280), "D", "#0F172A", "#FFFFFF", "start", "9.3");

      // Etiquetas de montos dentro de LR, AD y resumen BNS arriba a la derecha
      drawPill(svg, sx(50000), sy(cmgS * 0.57), `LR: +$${fmtDec(LR / 1e6, 1)}M`, "#059669", "#ECFDF5", "middle", "9.2");
      drawPill(svg, sx(152000), sy(640), `AD: +$${fmtDec(AD / 1e6, 1)}M`, "#1D4ED8", "#EFF6FF", "middle", "9.2");
      drawPill(svg, sx(270000), sy(2100), `BNS = $${fmtDec(BNS / 1e6, 1)}M/año`, "#0F172A", "#F8FAFC", "end", "9.3");
      drawPill(svg, sx(270000), sy(1820), esPeaje ? "Peaje $100 = transf. ($0)" : "Costo cruce: -$25,0M/año", esPeaje ? "#059669" : "#DC2626", esPeaje ? "#ECFDF5" : "#FEF2F2", "end", "8.8");

      // Etiquetas eje X (misma altura para no chocar con 'Pasajes / año')
      const tx0 = el("text", { x: sx(q0), y: H - M.b + 15, fill: "#0F172A", "font-size": "9.3", "font-weight": "800", "text-anchor": "middle" }, svg);
      tx0.textContent = "Q0 (100.000)";
      const tx1 = el("text", { x: sx(q1), y: H - M.b + 15, fill: "#1D4ED8", "font-size": "9.3", "font-weight": "800", "text-anchor": "middle" }, svg);
      tx1.textContent = "Q1 (250.000)";
    }
  };

  window.drawG03Ej3 = function() {
    const tcp = +document.getElementById("g03-e3-tcp").value;
    const tcs = +document.getElementById("g03-e3-tcs").value;
    const r = +document.getElementById("g03-e3-r").value / 100;
    document.getElementById("g03-e3-tcp-v").textContent = fClp(tcp);
    document.getElementById("g03-e3-tcs-v").textContent = fClp(tcs);
    document.getElementById("g03-e3-r-v").textContent = fmtDec(r * 100, 1) + "%";

    const fcsd = tcs / tcp, fa = fFa(r, 5);
    const invP = 20e6 + 100000 * tcp, bnP = 50e6, vanP = -invP + bnP * fa;
    const invS = 20e6 + 100000 * tcs, cosS = 50e6 * fcsd + 50e6, expSust = 100e6 * fcsd;
    const qCons = 50e6 / (8 * tcp);
    const cA = 50e6, cB = qCons * 9 * tcp, cC = qCons * 9 * tcs;
    const vA = -invS + (expSust + cA - cosS) * fa;
    const vB = -invS + (expSust + cB - cosS) * fa;
    const vC = -invS + (expSust + cC - cosS) * fa;

    document.getElementById("g03-e3-kfcsd").textContent = fmtDec(fcsd, 4);
    document.getElementById("g03-e3-kfa").textContent = `FA(${fmtDec(r*100,1)}%, 5a) = ${fmtDec(fa, 4)}`;
    document.getElementById("g03-e3-kvanp").textContent = (vanP >= 0 ? "+" : "") + fClp(vanP);
    document.getElementById("g03-e3-kvansb").textContent = (vB >= 0 ? "+" : "") + fClp(vB);
    document.getElementById("g03-e3-kvansc").textContent = (vC >= 0 ? "+" : "") + fClp(vC);

    renderNotebookSheet("ej3", {
      tag: "Ejercicio 3",
      titulo: "Evaluación Privada y Social en Economía Abierta (5 años)",
      piden: "Evaluar desde el punto de vista privado y social para 5 años",
      enunciado: "<p><b>3.</b> Evalúe desde el punto de vista privado y social, para <b>5 años</b> el siguiente proyecto:</p>\n<ul class=\"nb-v-params\">\n  <li><b>Ingresos:</b> Aumento de Exportaciones <b>$50.000.000</b>; Sustitución de Importaciones <b>$50.000.000</b>; Incremento del consumo <b>$50.000.000</b>.</li>\n  <li><b>Costos:</b> Insumos nacionales susceptibles de exportación <b>$50.000.000</b> e Insumos nacionales no susceptibles de exportar <b>$50.000.000</b>.</li>\n  <li><b>Inversión inicial:</b> Bienes nacionales <b>$20.000.000</b> y Bienes internacionales <b>US$100.000</b>.</li>\n</ul>\n<p>Un dólar cuesta <b>$500</b>, el precio social se estima en <b>$550</b>, la tasa de descuento se estima en <b>6% social y privada</b>. El <b>Precio CIF = Precio FOB</b>.</p>\n<p>Al aumentar el consumo interno el producto se vende a <b>US$8</b>. El precio al que se vende al mercado externo es de <b>US$10</b>.</p>\n<div class=\"nb-v-qs\">\n  <div class=\"nb-v-qs-tit\">Pregunta literal de la guía</div>\n  <div class=\"nb-v-qitem\">Evalúe desde el punto de vista privado y social para un horizonte de 5 años.</div>\n</div>",
      c1Tit: "1. Inversión e Ingresos",
      c1Kv: [
        ["Inv. Nac / Internacional", "$20M / US$100.000"],
        ["Exportaciones", "$50.000.000 / año"],
        ["Sustitución Import.", "$50.000.000 / año"],
        ["Incremento Consumo", "$50.000.000 / año"],
        ["Precio Interno / Ext.", "US$8 / US$10"]
      ],
      c2Tit: "2. Costos y Parámetros",
      c2Kv: [
        ["Insumos Exportables", "$50.000.000 / año"],
        ["Insumos No Export.", "$50.000.000 / año"],
        ["TC Privado / Social", `$${tcp} / $${tcs}`],
        ["Factor Divisa (FCSD)", fmtDec(fcsd, 4)],
        ["Horizonte y Tasa", `5 años · r = ${fmtDec(r*100,1)}%`]
      ],
      trampas: [
        "<b>Regla transables:</b> todo lo que genera, ahorra o desvía divisas va multiplicado por <b>FCSD = " + fmtDec(fcsd,2) + "</b>.",
        "<b>No transables:</b> los $20M de inversión nacional y $50M de insumos no exportables quedan <b>sin multiplicar</b>.",
        "<b>Consumo interno ($50M):</b> equivale a " + fmtInt(qCons) + " u. vendidas a US$8 (vs US$10 ext.) ⇒ precio medio DAP = <b>US$9</b>."
      ],
      pasos: [
        {
          tit: "Saca FCSD y Factor de Anualidad (5 años)",
          concepto: "Prima Social de la Divisa",
          why: "Divide TC social por TC privado y calcula FA para 5 años al " + fmtDec(r*100,1) + "%.",
          por_que: "Como el tipo de cambio social ($" + tcs + ") supera al de mercado ($" + tcp + "), cada dólar que el proyecto genera o ahorra vale " + fmtDec((fcsd-1)*100,1) + "% más para el país. Ese factor FCSD es el criterio que separa bienes transables de no transables.",
          formula: "FCSD = R* / R   |   FA(r, 5) = [1 − (1+r)^(−5)] / r",
          eq: `FCSD = $${tcs} / $${tcp} = ${fmtDec(fcsd,4)}<br>FA(${fmtDec(r*100,1)}%, 5) = [1 − (1 + ${fmtDec(r,3)})⁻⁵] / ${fmtDec(r,3)} = ${fmtDec(fa,6)}`,
          res: `FA = ${fmtDec(fa,6)}`,
          conecta: `↳ Usaremos FCSD = ${fmtDec(fcsd,4)} únicamente en partidas transables (Pasos 03 y 04).`
        },
        {
          tit: "Resuelve la columna Privada",
          concepto: "Línea Base Financiera",
          why: "Convierte US$100k a TC=$" + tcp + ", suma $150M de ingresos y resta $100M de costos.",
          por_que: "El inversionista privado valora sus dólares al tipo de cambio de mercado ($" + tcp + ") y trata por igual ventas exportadas, sustitución de importaciones y consumo interno.",
          formula: "VANp = −(Inv_nac + Inv_USD·R) + (Ing_P − Cos_P) · FA",
          eq: `InvP = $20M + US$100.000 × $${tcp} = ${fClp(invP)}  |  BN_P = $150M − $100M = $50.000.000<br>VP(BN_P) = $50M × ${fmtDec(fa,4)} = ${fClp(bnP * fa)}<br>VANp = −${fClp(invP)} + ${fClp(bnP * fa)}`,
          res: `VANp = ${fClp(vanP)}`,
          conecta: `↳ Compararemos este VAN privado contra el VANS social del Paso 04.`
        },
        {
          tit: "Corrige Inversión y Costos Sociales",
          concepto: "Transables vs. No Transables",
          why: "Aplica × " + fmtDec(fcsd,2) + " a la inversión externa y a los insumos susceptibles de exportación.",
          por_que: "Consumir insumos nacionales 'susceptibles de exportación' ($50M) reduce las exportaciones del país: su costo de oportunidad son divisas perdidas (× " + fmtDec(fcsd,2) + "). Los no exportables ($50M) y bienes nacionales ($20M) no afectan la balanza de pagos y quedan × 1.",
          formula: "InvS = Inv_nac + Inv_USD·R*   |   CosS = Ins_exp·FCSD + Ins_no_exp",
          eq: `InvS = $20M + US$100.000 × $${tcs} = $20M + ${fClp(100000*tcs)} = ${fClp(invS)}<br>CosS = $50M × ${fmtDec(fcsd,4)} + $50M = ${fClp(50e6*fcsd)} + $50.000.000`,
          res: `CosS = ${fClp(cosS)}/año`,
          conecta: `↳ Este costo social anual se resta a los ingresos corregidos del Paso 04.`
        },
        {
          tit: "Valora Ingresos Sociales y calcula el VANS",
          concepto: "Divisas + DAP Consumo Interno",
          why: "Exp + Sust = $100M × " + fmtDec(fcsd,2) + " = " + fClp(expSust) + ". Suma el consumo interno a precio medio US$9 (" + fClp(cB) + " a TC priv o " + fClp(cC) + " a TC*).",
          por_que: "Exportar genera divisas y sustituir importaciones las ahorra (ambos × FCSD). Para el consumo interno ($50M a US$8 vs. US$10 externo), la regla del trapecio valora las " + fmtInt(qCons) + " u. al promedio US$9 (Variante B con R privado o Variante C si se indexa a R*).",
          formula: "VSP = (Exp + Sust)·FCSD + Q_cons · [(P_ext + P_int)/2]",
          eq: `Exp + Sust = ($50M + $50M) × ${fmtDec(fcsd,4)} = ${fClp(expSust)}<br>Q_cons = $50M / (US$8 × $${tcp}) = ${fmtInt(qCons)} u  ⇒  Consumo (Var B) = ${fmtInt(qCons)} × US$9 × $${tcp} = ${fClp(cB)}<br>BN_S = ${fClp(expSust)} + ${fClp(cB)} − ${fClp(cosS)} = ${fClp(expSust+cB-cosS)}/año<br>VANS B = −${fClp(invS)} + ${fClp(expSust+cB-cosS)} × ${fmtDec(fa,4)} = −${fClp(invS)} + ${fClp((expSust+cB-cosS)*fa)}`,
          res: `VANS B = ${fClp(vB)}`,
          conecta: `↳ En la tabla inferior puedes comparar las 3 variantes (A, B y C) y dejar explícito tu supuesto en la prueba.`
        }
      ],
      cierre: `<b>En economía abierta</b>, la clave conceptual es distinguir entre partidas <b>transables</b> (corregidas por FCSD = ${fmtDec(fcsd,2)}) y <b>no transables</b> (sin ajuste), valorando el incremento del consumo interno a su disposición a pagar media (US$9). <b>Como el proyecto es generador neto de divisas</b>, su rentabilidad social (<b>VANS B = ${fClp(vB)}</b>) supera claramente a la privada (<b>${fClp(vanP)}</b>).`
    });

    document.getElementById("g03-e3-tbl").innerHTML = `
      <table class="cl-tbl">
        <thead><tr><th>Escenario (5 años al ${fmtDec(r*100,1)}%)</th><th>Inversión</th><th>Ingresos/año</th><th>Costos/año</th><th>BN/año</th><th>VAN / VANS</th></tr></thead>
        <tbody>
          <tr><td style="text-align:left;">Evaluación Privada</td><td>${fClp(invP)}</td><td>$150.000.000</td><td>$100.000.000</td><td>$50.000.000</td><td><b>${fClp(vanP)}</b></td></tr>
          <tr><td style="text-align:left;">Social A (Consumo sin ajuste = $50M)</td><td>${fClp(invS)}</td><td>${fClp(expSust+cA)}</td><td>${fClp(cosS)}</td><td>${fClp(expSust+cA-cosS)}</td><td><b>${fClp(vA)}</b></td></tr>
          <tr class="ra2-highlight-row"><td style="text-align:left;"><b>Social B (Consumo a Pprom US$9 × $${tcp})</b></td><td>${fClp(invS)}</td><td>${fClp(expSust+cB)}</td><td>${fClp(cosS)}</td><td>${fClp(expSust+cB-cosS)}</td><td><b>${fClp(vB)}</b></td></tr>
          <tr><td style="text-align:left;">Social C (Consumo a Pprom US$9 × $${tcs})</td><td>${fClp(invS)}</td><td>${fClp(expSust+cC)}</td><td>${fClp(cosS)}</td><td>${fClp(expSust+cC-cosS)}</td><td><b>${fClp(vC)}</b></td></tr>
        </tbody>
      </table>`;
  };

  window.drawG03Ej2b = function() {
    const sub = +document.getElementById("g03-e2b-sub").value;
    const fcsd = +document.getElementById("g03-e2b-div").value;
    const r = +document.getElementById("g03-e2b-r").value / 100;
    document.getElementById("g03-e2b-sub-v").textContent = "US$ " + sub;
    document.getElementById("g03-e2b-div-v").textContent = fmtDec(fcsd, 2);
    document.getElementById("g03-e2b-r-v").textContent = fmtDec(r * 100, 1) + "%";

    const fa20 = fFa(r, 20);
    const invP = 1180000, ingP = 2400000, ebitda = 462000, dep = 54000, tR = 0.15;
    const escDep = tR * dep;
    const vanP = -invP + (ebitda * (1 - tR)) / r + escDep * fa20;

    const invS = 100000 + 300000 + 100000 + 80000 + (500000 / 1.10) * fcsd;
    const Pp0 = 150 + sub, Pp1 = 160 + sub;
    const csMadProd = 3000 * (Pp0 + Pp1) / 2;
    const csMadCons = 1800 * (150 + 160) / 2;
    const csMad = csMadProd + csMadCons;
    const vsp = ingP * fcsd;
    const ctS = csMad + 100000 + 364000 + 200000 + 200000;
    const bns = vsp - ctS;
    const vans = -invS + bns / r;

    const vpTrab = 100000 + 256000 / r;
    const vpProdMad = (50000 * 10 + 0.5 * 3000 * 10) / r;
    const vpConsMad = -(48200 * 10 + 0.5 * 1800 * 10) / r;
    const vpFisco = vans - vanP - vpTrab - vpProdMad - vpConsMad;

    document.getElementById("g03-e2b-kvanp").textContent = "+" + fUsd(vanP, 0);
    document.getElementById("g03-e2b-kmad").textContent = fUsd(csMad, 0) + "/año";
    document.getElementById("g03-e2b-kmads").textContent = `Prod ${fUsd(csMadProd,0)} + Cons ${fUsd(csMadCons,0)}`;
    document.getElementById("g03-e2b-kvans").textContent = (vans >= 0 ? "+" : "") + fUsd(vans, 0);
    document.getElementById("g03-e2b-kbns").textContent = `BNS = ${fUsd(bns, 0)}/año`;

    renderNotebookSheet("ej2b", {
      tag: "Ejercicio 2-bis",
      titulo: "Exportadora de Muebles — Zona del Carbón (Subsidio + Agencia)",
      piden: "a) Gráficos · b) VAN Privado y VANS · c) Ganadores y Perdedores · d) Indirectos",
      enunciado: "<p><b>2 (bis).</b> Se está evaluando el proyecto de la primera empresa exportadora de muebles de madera que se instalaría en la deprimida zona del carbón. La empresa tendrá una capacidad de producción de <b>4.000 unidades equivalentes por año</b>. Se estima que el precio internacional (FOB) de estos muebles es de <b>600 US$</b> la unidad equivalente. Dado el pequeño tamaño del proyecto con relación al mercado, se puede suponer que el precio internacional no se verá afectado.</p>\n<p>Las inversiones requeridas son las siguientes: compra de terreno (<b>US$ 100.000</b>), construcción de oficinas y talleres (que incluyen <b>US$ 300.000</b> en materiales, <b>US$ 200.000</b> en mano de obra no calificada y <b>US$ 80.000</b> en mano de obra calificada) e importación de maquinaria especializada (<b>US$ 500.000</b>, arancel del <b>10% incluido</b>).</p>\n<div class=\"nb-v-tbl-box\" style=\"max-width:440px;margin:8px 0 10px 0;\">\n  <div class=\"nb-v-tbl-cap\">Costos variables por unidad de mueble de exportación</div>\n  <table class=\"nb-v-tbl\">\n    <thead><tr><th>Componente</th><th>Costo (US$/Unidad)</th></tr></thead>\n    <tbody>\n      <tr><td>Madera Aserrada</td><td>192</td></tr>\n      <tr><td>Mano de Obra No Calificada</td><td>50</td></tr>\n      <tr><td>Mano de Obra Semi calificada</td><td>130</td></tr>\n      <tr><td>Materiales nacionales (barnices, tarugos, etc.)</td><td>50</td></tr>\n    </tbody>\n  </table>\n</div>\n<p>Los costos fijos del proyecto son <b>250.000 US$/año</b>. De ellos, sólo el <b>80%</b> corresponde a costo social. Por tratarse de una empresa exportadora, el IVA no es relevante.</p>\n<p>Cada unidad de mueble de exportación requiere de <b>1,2 m&sup3;</b> de madera aserrada de alta calidad. Este insumo tiene muchos usos posibles, como molduras, juguetes, etc. En la zona existen varias empresas productoras de madera aserrada. Actualmente se transan <b>50.000 m&sup3;/año</b> a un precio de <b>150 US$/m&sup3;</b> de madera. Se estima que con la entrada del proyecto ese precio subiría a <b>160 US$/m&sup3;</b> de madera, en tanto que la cantidad transada llegaría a <b>53.000 m&sup3;/año</b>. Suponga que existe un <b>subsidio para los productores de madera</b> equivalente a <b>30 US$/m&sup3;</b> de madera aserrada.</p>\n<p>La tasa de descuento social es <b>12% real anual</b>. En la zona, el factor de corrección de la mano de obra no calificada es <b>0,5</b>, el de la mano de obra semi calificada es <b>0,7</b>, el de las divisas es <b>1,06</b> y la tasa de impuesto a la renta es de un <b>15%</b>.</p>\n<div class=\"nb-v-qs\">\n  <div class=\"nb-v-qs-tit\">Preguntas literales de la guía</div>\n  <div class=\"nb-v-qitem\"><b>a)</b> Represente gráficamente el efecto del proyecto en el mercado de muebles de exportación y en el de la madera aserrada. Usando el enfoque de eficiencia, identifique las áreas correspondientes a los beneficios y costos sociales directos.</div>\n  <div class=\"nb-v-qitem\"><b>b)</b> Determine la conveniencia de realizar el proyecto desde el punto de vista privado y para el país. Suponga, por simplicidad, que la vida útil del proyecto es superior a los 30 años y por lo tanto se puede suponer infinita y los activos fijos tienen una depreciación lineal en 20 años.</div>\n  <div class=\"nb-v-qitem\"><b>c)</b> Identifique quiénes ganan y quiénes pierden con el proyecto y estime la magnitud de las ganancias y las pérdidas respectivas. Demuestre que por esta vía se obtienen los mismos resultados que con los cálculos anteriores.</div>\n  <div class=\"nb-v-qitem\"><b>d)</b> Identifique eventuales efectos indirectos del proyecto y otros beneficios o costos no considerados en su evaluación.</div>\n</div>",
      c1Tit: "1. Proyecto e Inversiones (US$)",
      c1Kv: [
        ["Exportación anual", "4.000 u × $600 = $2,4M"],
        ["Terreno + Oficinas", "$100k + $580k (200k MONC)"],
        ["Maquinaria imp.", "$500k (arancel 10% incl.)"],
        ["CV/u + CF anual", "$422/u ($1.688k) + $250k"],
        ["Deprec. y Renta", "20 años ($54k/a) · t = 15%"]
      ],
      c2Tit: "2. Madera y Factores Sociales",
      c2Kv: [
        ["Demanda madera", "4.800 m³/año (1,2 m³/u)"],
        ["Mercado madera", "50k→53k m³ | Pc $150→$160"],
        ["Subsidio productores", `US$${sub}/m³ (Pp $${Pp0}→$${Pp1})`],
        ["Factores MO / CF", "MONC 0,5 · MOSC 0,7 · CF 80%"],
        ["Divisa y Tasa", `FCSD ${fmtDec(fcsd,2)} · r = ${fmtDec(r*100,1)}% (∞)`]
      ],
      trampas: [
        "<b>De dónde salen los 4.800 m³:</b> +3.000 m³ de mayor oferta (valorados a <b>Pp = $" + Pp0 + "→$" + Pp1 + "</b>) y 1.800 m³ de menor consumo ajeno (a <b>Pc = $150→$160</b>).",
        "<b>Efecto del subsidio:</b> hace que la madera cueste socialmente <b>" + fUsd(csMad-768000,0) + " más</b> que su costo privado ($768k).",
        "<b>Cuadre Agencia (c):</b> Privado + Trabajadores + Prod. Madera + Cons. Madera + Fisco/Divisas = <b>VANS exacto</b>."
      ],
      pasos: [
        {
          tit: "Calcula VAN Privado perpetuo (con escudo fiscal 20 años)",
          concepto: "Escudo Finito vs. Perpetuidad",
          why: "EBITDA = $2.400k − $1.938k = $462k. Como la depreciación dura 20 años, suma su escudo (15% × $54k = $8.100/a) solo por 20 años.",
          por_que: "Error típico en examen: perpetuar el escudo fiscal de la depreciación. Aunque el flujo operativo sea infinito, los activos terminan de depreciarse en el año 20; por eso el ahorro tributario (t·Dep) se descuenta con FA(20) y no ÷ r.",
          formula: "VANp = −InvP + [EBITDA·(1 − t)] / r + (t · Dep) · FA(r, 20)",
          eq: `EBITDA = 4.000×$600 − (4.000×$422 + $250k) = $2.400k − $1.938k = $462.000<br>VP(Op) = ($462.000 × 0,85) / ${fmtDec(r,3)} = ${fUsd((ebitda*0.85)/r,0)}<br>Escudo Dep (20a) = (0,15 × $54.000) × ${fmtDec(fa20,4)} = $8.100 × ${fmtDec(fa20,4)} = ${fUsd(escDep*fa20,0)}<br>VANp = −$1.180.000 + ${fUsd((ebitda*0.85)/r,0)} + ${fUsd(escDep*fa20,0)}`,
          res: `VANp = +${fUsd(vanP,2)}`,
          conecta: `↳ Este VANp entra como primer actor en el cuadre de Agencia (Paso 05).`
        },
        {
          tit: "Corrige la Inversión Social (t=0)",
          concepto: "Arancel, Divisa y Desempleo",
          why: "Quita arancel 10% a maquinaria (÷ 1,10) y multiplica por FCSD " + fmtDec(fcsd,2) + "; en oficinas aplica FC MONC 0,5.",
          por_que: "Primero se limpia el arancel (transferencia interna) y luego se valora la divisa a su prima social (" + fmtDec(fcsd,2) + "). El factor MONC = 0,5 en la zona del carbón refleja alto desempleo estructural: contratar mano de obra no calificada cuesta al país solo la mitad del salario privado.",
          formula: "Is = Terr + Mat + MONC·0,5 + MOC + (Maq / 1,10)·FCSD",
          eq: `Terr + Oficinas = $100k + $300k + ($200k × 0,5) + $80k = $580.000<br>Maquinaria = ($500.000 / 1,10) × ${fmtDec(fcsd,2)} = ${fUsd((500000/1.10)*fcsd,2)}<br>I_s = $580.000 + ${fUsd((500000/1.10)*fcsd,2)}`,
          res: `Is = ${fUsd(invS,2)}`,
          conecta: `↳ Is = ${fUsd(invS,2)} se resta al valor presente del BNS en el Paso 04.`
        },
        {
          tit: "Resuelve el Costo Social de la Madera (4.800 m³)",
          concepto: "Insumo con Subsidio (Distorsión)",
          why: "Oferta nueva (3.000 m³) a precio productor promedio; menor consumo (1.800 m³) a precio consumidor promedio.",
          por_que: "Corazón conceptual del ejercicio: el subsidio de US$" + sub + "/m³ oculta el verdadero costo marginal de producir madera (Pp = US$" + Pp0 + "→US$" + Pp1 + "). Por eso los 3.000 m³ adicionales se valoran a Pp promedio, mientras los 1.800 m³ desplazados a otros compradores se valoran a Pc (US$150→US$160).",
          formula: "CS_mad = ΔQ_of·(Pp₀+Pp₁)/2 + ΔQ_cons·(Pc₀+Pc₁)/2",
          eq: `Oferta nueva (3.000 m³): 3.000 × ($${Pp0} + $${Pp1}) / 2 = 3.000 × $${(Pp0+Pp1)/2} = ${fUsd(csMadProd,0)}<br>Menor consumo (1.800 m³): 1.800 × ($150 + $160) / 2 = 1.800 × $155 = ${fUsd(csMadCons,0)}<br>CS_mad = ${fUsd(csMadProd,0)} + ${fUsd(csMadCons,0)}`,
          res: `CS_mad = ${fUsd(csMad,0)}/año`,
          conecta: `↳ Al ser mayor que el costo privado (US$768k), castiga el BNS en el Paso 04.`
        },
        {
          tit: "Calcula VSP, Costo Social Total y VANS",
          concepto: "Divisas de Exportación y VANS",
          why: "VSP = $2,4M × " + fmtDec(fcsd,2) + " = " + fUsd(vsp,0) + ". Suma CS_mad + MONC ($100k) + MOSC ($364k) + Mat ($200k) + CF ($200k).",
          por_que: "Como el 100% de los muebles se exporta, el país captura divisas puras (× FCSD). El impuesto a la renta (15%) desaparece del flujo social por ser transferencia, y los costos fijos se toman a su costo real (80%).",
          formula: "VSP = Ventas_FOB·FCSD   |   VANS = −Is + (VSP − CT_S) / r",
          eq: `VSP = $2.400.000 × ${fmtDec(fcsd,2)} = ${fUsd(vsp,0)}<br>CT_S = ${fUsd(csMad,0)} + $100k(MONC) + $364k(MOSC) + $200k(Mat) + $200k(CF) = ${fUsd(ctS,0)}<br>BNS = ${fUsd(vsp,0)} − ${fUsd(ctS,0)} = ${fUsd(bns,0)}/año<br>VANS = −${fUsd(invS,2)} + ${fUsd(bns,0)} / ${fmtDec(r,3)} = −${fUsd(invS,2)} + ${fUsd(bns/r,2)}`,
          res: `VANS = +${fUsd(vans,2)}`,
          conecta: `↳ Verificamos este resultado exacto por Ganadores y Perdedores en el Paso 05.`
        },
        {
          tit: "Verifica por Ganadores y Perdedores (letra c)",
          concepto: "Identidad Eficiencia ≡ Agencia",
          why: "Suma los 5 actores en Valor Presente (tabla inferior derecha) para demostrar que da idéntico.",
          por_que: "El Enfoque de Agencia descompone el bienestar social por actor: confirma que nadie fue contado dos veces y revela quién gana (trabajadores, productores de madera, inversionista) y quién pierde (otros compradores de madera por el alza de precio).",
          formula: "VANS = VANp + VP(Trab) + VP(Prod.Mad) + VP(Cons.Mad) + VP(Fisco/Div)",
          eq: `Priv(${fUsd(vanP,0)}) + Trab(${fUsd(vpTrab,0)}) + Prod.Mad(${fUsd(vpProdMad,0)})<br>+ Cons.Mad(${fUsd(vpConsMad,0)}) + Fisco/Div(${fUsd(vpFisco,0)})`,
          res: `Agencia = +${fUsd(vans,2)}`,
          conecta: "↳ Si cuadra al centavo con el Paso 04, tu desarrollo está 100% blindado."
        }
      ],
      cierre: `<b>Aunque el subsidio a la madera</b> encarece su costo social frente al privado (<b>${fUsd(csMad,0)}</b> vs. US$768.000), la generación neta de divisas y el bajo costo de oportunidad del trabajo en la zona del carbón impulsan el bienestar país hasta <b>VANS = +${fUsd(vans,2)}</b>, conciliado al centavo por Eficiencia y Agencia.`
    });

    document.getElementById("g03-e2b-tbl").innerHTML = `
      <table class="cl-tbl">
        <thead><tr><th>Actor (Agencia)</th><th>Efecto</th><th>VP (${fmtDec(r*100,1)}%)</th></tr></thead>
        <tbody>
          <tr><td style="text-align:left;">Inversionista privado</td><td style="text-align:left;">VAN Privado (dep. 20a)</td><td>+${fUsd(vanP, 2)}</td></tr>
          <tr><td style="text-align:left;">Trabajadores</td><td style="text-align:left;">+$100k t=0 + $256k/año</td><td>+${fUsd(vpTrab, 2)}</td></tr>
          <tr><td style="text-align:left;">Productores madera</td><td style="text-align:left;">+US$515.000/año (ΔEP)</td><td>+${fUsd(vpProdMad, 2)}</td></tr>
          <tr><td style="text-align:left;">Otros cons. madera</td><td style="text-align:left;">−US$491.000/año (ΔEC)</td><td>${fUsd(vpConsMad, 2)}</td></tr>
          <tr><td style="text-align:left;">Fisco y divisas</td><td style="text-align:left;">Arancel+Renta+Div−Subsidio+CF</td><td>${(vpFisco>=0?"+":"")+fUsd(vpFisco, 2)}</td></tr>
          <tr class="ra2-highlight-row"><td style="text-align:left;"><b>SUMA AGENCIA</b></td><td style="text-align:left;"><b>= VANS Eficiencia</b></td><td><b>+${fUsd(vans, 2)}</b></td></tr>
        </tbody>
      </table>`;

    const svg = document.getElementById("svg-g03-madera");
    if (svg) {
      svg.innerHTML = "";
      addDefs(svg);
      const M = { l: 76, r: 58, t: 28, b: 52 }, W = 540, H = 325;
      const pMax = Math.max(210, Pp1 + 18);
      const sx = q => M.l + ((q - 45500) / 10000) * (W - M.l - M.r);
      const sy = p => H - M.b - ((p - 120) / (pMax - 120)) * (H - M.t - M.b);
      drawAxesPizarra(svg, M.l, M.t, W - M.r, H - M.b, "Precio (US$/m³)", "Madera (m³/año)");

      // Areas sombreadas: Menor consumo ajeno (azul) + Nueva oferta a Pp (rojo)
      el("polygon", { points: `${sx(48200)},${H-M.b} ${sx(50000)},${H-M.b} ${sx(50000)},${sy(150)} ${sx(48200)},${sy(160)}`, fill: "rgba(29,78,216,0.20)", stroke: "#1D4ED8", "stroke-width": "1.2" }, svg);
      el("polygon", { points: `${sx(50000)},${H-M.b} ${sx(53000)},${H-M.b} ${sx(53000)},${sy(Pp1)} ${sx(50000)},${sy(Pp0)}`, fill: "rgba(220,38,38,0.20)", stroke: "#DC2626", "stroke-width": "1.2" }, svg);

      // Guias horizontales hacia eje Y
      el("line", { x1: M.l, y1: sy(150), x2: sx(50000), y2: sy(150), stroke: "#475569", "stroke-dasharray": "4,3", "stroke-width": "1.1" }, svg);
      el("line", { x1: M.l, y1: sy(160), x2: sx(53000), y2: sy(160), stroke: "#1D4ED8", "stroke-dasharray": "4,3", "stroke-width": "1.1" }, svg);
      if (sub > 0) {
        el("line", { x1: M.l, y1: sy(Pp0), x2: sx(50000), y2: sy(Pp0), stroke: "#DC2626", "stroke-dasharray": "4,3", "stroke-width": "1.1" }, svg);
        el("line", { x1: M.l, y1: sy(Pp1), x2: sx(53000), y2: sy(Pp1), stroke: "#991B1B", "stroke-dasharray": "4,3", "stroke-width": "1.1" }, svg);
      }

      // Curvas Oferta Social S(Pp), Oferta Privada con Subsidio (S-Sub), Demanda D y D'
      el("line", { x1: sx(47000), y1: sy(Pp0 - 10), x2: sx(54500), y2: sy(Pp1 + 5), stroke: "#DC2626", "stroke-width": "2.4" }, svg);
      if (sub > 0) {
        el("line", { x1: sx(47000), y1: sy(140), x2: sx(54500), y2: sy(165), stroke: "#F97316", "stroke-width": "1.8", "stroke-dasharray": "5,3" }, svg);
      }
      el("line", { x1: sx(46500), y1: sy(169.4), x2: sx(52000), y2: sy(138.9), stroke: "#0F172A", "stroke-width": "2.3" }, svg);
      el("line", { x1: sx(51300), y1: sy(169.4), x2: sx(54800), y2: sy(150), stroke: "#1D4ED8", "stroke-width": "2.3", "stroke-dasharray": "5,3" }, svg);

      // Etiquetas eje Y
      const yTicks = [[150, "Pc0 $150", "#475569"], [160, "Pc1 $160", "#1D4ED8"]];
      if (sub > 0) yTicks.push([Pp0, "Pp0 $" + Pp0, "#DC2626"], [Pp1, "Pp1 $" + Pp1, "#991B1B"]);
      yTicks.forEach(([pv, lb, col]) => {
        const ty = el("text", { x: M.l - 7, y: sy(pv) + 3.5, fill: col, "font-size": "9.2", "font-weight": "800", "text-anchor": "end" }, svg);
        ty.textContent = lb;
      });

      // Cuna de subsidio entre Pp1 y Pc1
      if (sub > 0) {
        el("line", { x1: sx(53000) + 5, y1: sy(Pp1) + 2, x2: sx(53000) + 5, y2: sy(160) - 2, stroke: "#EA580C", "stroke-width": "1.8" }, svg);
        drawPill(svg, sx(53000) + 10, sy((Pp1 + 160) / 2), `Sub +$${sub}`, "#EA580C", "#FFF7ED", "start", "8.9");
      }

      // Puntos clave
      [[50000, 150, "#0F172A"], [53000, 160, "#1D4ED8"], [48200, 160, "#1D4ED8"], [50000, Pp0, "#DC2626"], [53000, Pp1, "#991B1B"]].forEach(([qv, pv, col]) => {
        el("circle", { cx: sx(qv), cy: sy(pv), r: 4.3, fill: col, stroke: "#FFF", "stroke-width": "1.3" }, svg);
      });

      // Badges de curvas a la derecha
      drawPill(svg, sx(54500) + 5, sy(Pp1 + 5), "S (Pp)", "#DC2626", "#FEF2F2", "start", "8.9");
      if (sub > 0) drawPill(svg, sx(54500) + 5, sy(165), "S−Sub", "#EA580C", "#FFF7ED", "start", "8.6");
      drawPill(svg, sx(54800) + 5, sy(150), "D'", "#1D4ED8", "#EFF6FF", "start", "9.0");
      drawPill(svg, sx(52000) + 4, sy(138.9) + 10, "D", "#0F172A", "#FFFFFF", "start", "9.0");

      // Badges numericos sobre las areas + total CS arriba
      drawPill(svg, sx(49100), sy(134), `Cons: $${fmtInt(csMadCons / 1000)}k`, "#1D4ED8", "#EFF6FF", "middle", "8.9");
      drawPill(svg, sx(51500), sy(134), `Prod: $${fmtInt(csMadProd / 1000)}k`, "#DC2626", "#FEF2F2", "middle", "8.9");
      drawPill(svg, sx(47600), sy(pMax - 6), `CS Madera = US$${fmtInt(csMad)}/año`, "#0F172A", "#F8FAFC", "start", "9.1");

      // Etiquetas eje X
      [[48200, "48,2k", "#1D4ED8", 15], [50000, "50k", "#0F172A", 15], [53000, "53k", "#DC2626", 15]].forEach(([qv, lb, col, dy]) => {
        const tx = el("text", { x: sx(qv), y: H - M.b + dy, fill: col, "font-size": "9.3", "font-weight": "800", "text-anchor": "middle" }, svg);
        tx.textContent = lb;
      });
    }
  };

  window.drawG03Ej4 = function() {
    const recCt = document.getElementById("g03-e4-ct").checked;
    const invS = 9800000;
    const ctS = 1620000 + 120000 * (224 + g03Mp4);
    let vans = -invS, rows = "";
    for (let t = 1; t <= 5; t++) {
      const qe = 80000 + (t - 1) * 10000, qn = 120000 - qe;
      const vsp = qe * 638 + qn * 590;
      const rct = (t === 5 && recCt) ? 2000000 : 0;
      const fl = vsp + 1000000 - ctS + rct;
      const vp = fl / Math.pow(1.12, t);
      vans += vp;
      rows += `<tr><td>Año ${t}</td><td>${fmtInt(qe)}</td><td>${fmtInt(qn)}</td><td>${fClp(vsp)}</td><td>${fClp(fl)}</td><td><b>${fClp(vp)}</b></td></tr>`;
    }
    document.getElementById("g03-e4-kct").textContent = fClp(ctS);
    document.getElementById("g03-e4-kvans").textContent = (vans >= 0 ? "+" : "") + fClp(vans);

    renderNotebookSheet("ej4", {
      tag: "Ejercicio 4",
      titulo: "Pequeños Artesanos Exportadores (Flujo Dinámico 5 años + Externalidad)",
      piden: "Determinar el VANS (5 años, TSD = 12%)",
      enunciado: "<p><b>4.</b> Un grupo de pequeños artesanos se organizan para exportar un producto que estiman tiene una capacidad de producción de <b>120.000 unidades al año</b> a <b>$580 por unidad</b>. Sin embargo, dado que el mercado externo es exigente se asume la estrategia de vender al exterior <b>80.000 unidades en el primer año</b> e ir aumentando en <b>10.000 unidades cada año</b>; la diferencia se vendería en el mercado nacional.</p>\n<p>En el mercado interno el consumo aumentaría en las unidades que venda el proyecto, bajando el precio de <b>$600 a $580</b>. Los siguientes son los costos de producción:</p>\n<div class=\"nb-v-tbl-grid\">\n  <div class=\"nb-v-tbl-box\">\n    <div class=\"nb-v-tbl-cap\">Costos Fijos ($/unidad)</div>\n    <table class=\"nb-v-tbl\">\n      <thead><tr><th>Ítem</th><th>$/u</th></tr></thead>\n      <tbody>\n        <tr><td>M.O. calificada</td><td>5</td></tr>\n        <tr><td>M.O. no calificada</td><td>5</td></tr>\n        <tr><td>Gastos Varios</td><td>5</td></tr>\n      </tbody>\n    </table>\n  </div>\n  <div class=\"nb-v-tbl-box\">\n    <div class=\"nb-v-tbl-cap\">Costos Variables ($/unidad)</div>\n    <table class=\"nb-v-tbl\">\n      <thead><tr><th>Ítem</th><th>$/u</th></tr></thead>\n      <tbody>\n        <tr><td>Materia Prima importada</td><td>100</td></tr>\n        <tr><td>Materia Prima Nacional</td><td>100</td></tr>\n        <tr><td>M.O. calificada</td><td>30</td></tr>\n        <tr><td>M.O. No calificada</td><td>120</td></tr>\n      </tbody>\n    </table>\n  </div>\n</div>\n<p>La mayor demanda de la materia prima ocasiona que el precio suba en <b>$10</b>, y la producción pase de <b>500.000 a 740.000 unidades al año</b>.</p>\n<p>La inversión requerida es de <b>$10.000.000</b>: el <b>40%</b> equipos importados, el <b>20%</b> capital de trabajo, <b>20%</b> equipos nacionales y el <b>20%</b> restante M.O. no calificada. Los equipos se deprecian legalmente en <b>5 años</b> plazo en línea recta.</p>\n<p>Producto de esta inversión se estimulará la exportación en artesanías similares lo que el MIDEPLAN valora en <b>$1.000.000 anuales</b>.</p>\n<ul class=\"nb-v-params\">\n  <li>El tipo de cambio oficial es de <b>$100</b> y el social un <b>10% superior</b>.</li>\n  <li>La mano de obra no calificada tiene un factor de corrección para proyectos sociales del <b>0,7</b>.</li>\n  <li>La tasa de descuento es del <b>10%</b>, la que corresponde al interés cobrado por el crédito solicitado para cubrir la inversión inicial, que será amortizada <b>5 años</b> después de solicitar el préstamo.</li>\n  <li>La tasa de descuento social es del <b>12%</b>.</li>\n  <li><b>Todos los valores son netos.</b> Todos los valores que corresponden a transacciones con el exterior están valorizados a dólar oficial.</li>\n</ul>\n<div class=\"nb-v-qs\">\n  <div class=\"nb-v-qs-tit\">Pregunta literal de la guía</div>\n  <div class=\"nb-v-qitem\">Determinar el V.A.N.S.</div>\n</div>",
      c1Tit: "1. Ventas y Externalidad",
      c1Kv: [
        ["Producción fija", "120.000 u / año"],
        ["Mix Exp / Nac", "80k/40k → 120k/0 (+10k/a)"],
        ["Precio Exp / Interno", "$580 | $600 → $580"],
        ["Externalidad MIDEPLAN", "+$1.000.000 / año"],
        ["Horizonte y TSD", "5 años · r_soc = 12%"]
      ],
      c2Tit: "2. Inversión, Costos y FC",
      c2Kv: [
        ["Inv. $10M (40/20/20/20)", "4M Imp · 2M CT · 2M Nac · 2M MONC"],
        ["CF/u (sobre 120k u)", "MOC $5 · MONC $5 · Var $5"],
        ["CV/u (sobre 120k u)", "MPimp $100 · MPn $100 · MOC $30 · MONC $120"],
        ["Alza MP nacional", "+$10 (sin distorsión)"],
        ["Factores sociales", "FCSD = 1,10 · MONC = 0,70"]
      ],
      trampas: [
        "<b>Crédito 10% y depreciación 5a:</b> NO entran en el VANS (son financiamiento y gasto contable).",
        "<b>MP nacional sin impuestos/subsidios:</b> se valora directo a precio promedio <b>(P0 + P1)/2</b> ($" + g03Mp4 + "/u).",
        "<b>Capital de Trabajo ($2M):</b> sale en t=0 y se recupera íntegro en el Año 5."
      ],
      pasos: [
        {
          tit: "Corrige la Inversión Social (t=0)",
          concepto: "Exclusión Financiamiento y Dep.",
          why: "Multiplica equipos importados por 1,10 y MONC por 0,7; CT y equipos nacionales quedan × 1.",
          por_que: "Como los valores ya vienen netos de IVA, solo aplicamos prima de divisa (1,10) a equipos importados y FC MONC (0,70) por desempleo. El crédito bancario al 10% y la depreciación lineal son trampas: en evaluación social pura se excluyen.",
          formula: "InvS = Eq_imp·FCSD + CT + Eq_nac + MONC·0,70",
          eq: "Eq.Imp = $4M × 1,10 = $4.400.000  |  MONC = $2M × 0,70 = $1.400.000<br>InvS = $4.400.000 + $2.000.000(CT) + $2.000.000(Nac) + $1.400.000",
          res: "InvS = $9.800.000",
          conecta: "↳ InvS sale en t=0 y los $2.000.000 de Capital de Trabajo retornan en el Año 5."
        },
        {
          tit: "Calcula Costos Sociales Anuales (120.000 u)",
          concepto: "Insumo Sin Distorsión (Trapecio)",
          why: "CF = 120k×(5 + 5×0,7 + 5) = $1,62M. CV/u = 100×1,10 + " + g03Mp4 + " + 30 + 120×0,7.",
          por_que: "Como la MP nacional sube +$10 en un mercado sin impuestos ni subsidios, el precio de oferta coincide con el de demanda: su costo social unitario es exactamente el promedio (P₀ + P₁)/2 = $" + g03Mp4 + "/u.",
          formula: "CT_S = CF_S + Q·(MP_imp·1,10 + MP_nac_prom + MOC + MONC·0,70)",
          eq: `CF_S = 120.000 × ($5 + $5×0,70 + $5) = 120.000 × $13,5 = $1.620.000<br>CV_S/u = $100×1,10 + $${g03Mp4} + $30 + $120×0,70 = $110 + $${g03Mp4} + $30 + $84 = $${224 + g03Mp4}/u<br>CT_S = $1.620.000 + 120.000 × $${224 + g03Mp4} = $1.620.000 + ${fClp(120000*(224+g03Mp4))}`,
          res: `CT_S = ${fClp(ctS)}/año`,
          conecta: "↳ Como la producción total es fija (120k u/año), CT_S se repite constante los 5 años."
        },
        {
          tit: "Determina precios sociales de venta",
          concepto: "Mix Exportación vs. Interno",
          why: "Cada unidad exportada vale $580×1,10 = $638; cada unidad nacional vale (600+580)/2 = $590.",
          por_que: "Reasignar 10.000 unidades al año desde mercado interno ($590 de DAP media) hacia exportación ($638 con prima de divisa) crea +$480.000/año adicionales de riqueza social. Por cambiar el flujo año a año, no se puede usar FA.",
          formula: "VSP_t = Q_exp,t · ($580·1,10) + Q_nac,t · [($600+$580)/2]",
          eq: "P_exp = $580 × 1,10 = $638/u  |  P_nac = ($600 + $580) / 2 = $590/u<br>Año 1: 80k×$638 + 40k×$590 = $74.640.000  →  Año 5: 120k×$638 = $76.560.000",
          res: "+$480k cada año",
          conecta: "↳ Estos VSP crecientes alimentan la tabla de descuento año a año del Paso 04."
        },
        {
          tit: "Suma externalidad (+$1M/a), recupera CT en Año 5 y descuenta al 12%",
          concepto: "Flujo Dinámico + Externalidad",
          why: "Trae cada flujo anual dividiendo por (1,12)^t y resta InvS = $9.800.000.",
          por_que: "La externalidad positiva de MIDEPLAN (+$1M/año) se suma directo al beneficio social, el Capital de Trabajo ($2M) se recupera al cerrar el Año 5 y todo se descuenta siempre a la TSD del 12% (jamás al 10% del crédito).",
          formula: "VANS = −InvS + ∑ [VSP_t + Ext − CT_S + Rec_CT₅] / (1,12)^t",
          eq: `Flujo_t = VSP_t + $1.000.000(Ext) − ${fClp(ctS)}${recCt ? " (+$2.000.000 CT en Año 5)" : ""}<br>VANS = −$9.800.000 + ∑ Flujo_t / (1,12)^t = −$9.800.000 + ${fClp(vans + invS)}`,
          res: `VANS = +${fClp(vans)}`,
          conecta: "↳ Verifica cada año descontado en la tabla inferior."
        }
      ],
      cierre: `<b>En este flujo dinámico a 5 años</b>, excluir el financiamiento bancario (10%) y la depreciación, valorar el desplazamiento hacia exportaciones con prima de divisa (+$480k/año) y sumar la externalidad positiva de MIDEPLAN (+$1M/año) arrojan un <b>VANS = +${fClp(vans)}</b> al 12% social.`
    });

    document.getElementById("g03-e4-tbl").innerHTML = `
      <table class="cl-tbl">
        <thead><tr><th>Año</th><th>Q Export ($638)</th><th>Q Nac. ($590)</th><th>VSP Anual</th><th>Flujo Social (+Ext +CT)</th><th>VP (12%)</th></tr></thead>
        <tbody>${rows}<tr class="ra2-highlight-row"><td colspan="5" style="text-align:left;"><b>VANS TOTAL (restando Inversión Social −$9.800.000)</b></td><td><b>+${fClp(vans)}</b></td></tr></tbody>
      </table>`;
  };

  const G03_MT_QS = [
    {
      id: "g03_q1",
      q: "1. ¿El Valor de Opción (VO) es un valor de uso directo o indirecto?",
      opts: [
        "No es ni uso directo actual ni indirecto actual: es una tercera categoría propia dentro del Valor de Uso (uso potencial FUTURO, que abarca ambos)",
        "Es estrictamente un Valor de No Uso junto al Valor de Existencia",
        "Solo aplica a recursos mineros no renovables"
      ],
      ans: 0,
      why: "<b>Clave de prueba:</b> VET = Valor de Uso (Directo + Indirecto + <b>Valor de Opción</b>) + Valor de No Uso (Existencia + Legado)."
    },
    {
      id: "g03_q2",
      q: "2. En el ejercicio del 16/23 nov, ¿cuál es la conexión económica entre reciclaje/basura y el aumento de turistas?",
      opts: [
        "Es un error de redacción sin relación económica",
        "Limpiar/reciclar mejora la calidad paisajística y atrae más turistas (beneficio recreativo + costos evitados), mientras que más turistas sin manejo generan externalidad negativa de basura",
        "Los turistas pagan IVA doble por reciclar"
      ],
      ans: 1,
      why: "<b>Exacto:</b> en proyectos de reciclaje/limpieza el mayor turismo entra como beneficio directo recreativo; en proyectos turísticos puros, la basura extra entra como externalidad negativa."
    },
    {
      id: "g03_q3",
      q: "3. En el Ejercicio 2-bis (Muebles), ¿por qué el costo social de la madera aserrada (US$834k) es MAYOR que el costo privado (US$768k)?",
      opts: [
        "Porque existe un subsidio de US$30/m³ a los productores de madera que oculta parte del costo real de producir los 3.000 m³ adicionales",
        "Porque se le aplica un impuesto al consumo",
        "Porque la madera siempre es importada"
      ],
      ans: 0,
      why: "<b>Trampa clásica de Fontaine:</b> un subsidio hace que el precio privado (US$160) sea más bajo que el costo marginal real de producción (US$180→190)."
    },
    {
      id: "g03_q4",
      q: "4. En el Ejercicio 4 (Artesanos), ¿qué haces con el crédito bancario al 10% y la depreciación lineal a 5 años al calcular el VANS?",
      opts: [
        "Se restan intereses, amortización y depreciación al 10%",
        "No entran en la evaluación social (el crédito es transferencia financiera y la depreciación no es flujo real); se descuenta al 12% social",
        "Se suman al beneficio de exportación"
      ],
      ans: 1,
      why: "<b>Regla de oro SNI:</b> en evaluación social pura se excluyen créditos, intereses, amortizaciones, depreciación e impuestos a la renta."
    }
  ];
  const g03Ans = {};

  window.respG03Mt = function(qId, idx) {
    g03Ans[qId] = idx;
    renderG03Vet();
  };

  window.renderG03Vet = function() {
    const tut = document.getElementById("g03-vet-tutor");
    if (tut && !tut.dataset.ready) {
      tut.dataset.ready = "1";
      tut.innerHTML = `
        <div class="tutor-head">
          <span class="tutor-tit">Tutor Conceptual — Valor Económico Total (VET), Valor de Opción y Reciclaje/Turismo</span>
          <span class="g03-badge-prueba">Guía RA2 · 5 Ejercicios + VET</span>
        </div>
        <div class="tutor-prose">
          <p><span class="conn-tag">En primer lugar</span> el <b>Valor Económico Total (VET)</b> suma el <b>Valor de Uso</b> y el <b>Valor de No Uso</b>. Dentro del Valor de Uso existen tres categorías: <b>Uso Directo</b> (hoy), <b>Uso Indirecto</b> (servicios ecosistémicos hoy) y <b>Valor de Opción</b> (pagar hoy por conservar la opción de un uso <i>futuro</i>, ya sea directo o indirecto).</p>
          <p><span class="conn-tag ct-ok">En segundo lugar</span> la conexión entre <b>reciclaje/basura y turistas</b> no es un error: si el proyecto limpia o recicla, mejora el paisaje y <b>aumenta la demanda turística</b> (beneficio recreativo + ahorro de vertedero); <b>a la inversa</b>, si el proyecto atrae turistas sin gestión de residuos, la basura adicional es una <b>externalidad negativa</b> que resta en el VANS.</p>
        </div>`;
    }
    const mt = document.getElementById("mt-g03-prueba");
    if (!mt) return;
    let ok = 0;
    const cards = G03_MT_QS.map(q => {
      const u = g03Ans[q.id], ansd = u !== undefined, isOk = ansd && u === q.ans;
      if (isOk) ok++;
      const btns = q.opts.map((op, i) => `<button class="mt-btn ${u === i ? 'sel' : ''}" onclick="respG03Mt('${q.id}',${i})">${op}</button>`).join("");
      const st = ansd ? `<span style="font-weight:800;font-size:11.3px;color:${isOk?'#15803D':'#DC2626'};margin-left:6px;">${isOk ? '✓ Correcto' : '✗ Revisa'}</span>` : "";
      return `<div class="mt-qcard${ansd ? ' answered ' + (isOk ? 'ok' : 'bad') : ''}"><div class="mt-qtxt">${q.q}${st}</div><div class="mt-opts">${btns}</div><div class="mt-fb">${q.why}</div></div>`;
    }).join("");
    mt.innerHTML = `<div class="mt-head"><span class="mt-tit">Autoevaluación Rápida Prueba 03 Dic (${ok}/${G03_MT_QS.length})</span></div>${cards}`;
  };

  function montarGuia03Dic() {
    const wrap = document.getElementById("app-wrap");
    if (!wrap || document.getElementById("panel-guia_03dic")) return;
    const prac = document.getElementById("panel-practicar");
    if (prac) prac.insertAdjacentHTML("beforebegin", PANEL_GUIA_03DIC_HTML);
    else wrap.insertAdjacentHTML("beforeend", PANEL_GUIA_03DIC_HTML);

    const topTabs = document.querySelector(".top-tabs");
    if (topTabs && !topTabs.querySelector("[data-tab-g03='1']")) {
      const btn = document.createElement("button");
      btn.className = "tab-btn";
      btn.dataset.tabG03 = "1";
      btn.setAttribute("onclick", "openTab('guia_03dic', this)");
      btn.style.borderColor = "#DC2626";
      btn.style.color = "#991B1B";
      btn.style.fontWeight = "800";
      btn.textContent = "13. [03 Dic · PRUEBA] Guía 5 Ejercicios + VET";
      topTabs.appendChild(btn);
    }

    const calStrip = document.querySelector("#cal-fdic26-bar .cal-strip");
    if (calStrip && !calStrip.querySelector("[data-cal-g03='1']")) {
      const pill = document.createElement("button");
      pill.className = "cal-pill cp-eval";
      pill.dataset.calG03 = "1";
      pill.style.borderColor = "#DC2626";
      pill.style.background = "#FEF2F2";
      pill.style.color = "#991B1B";
      pill.setAttribute("onclick", "jumpToTab('guia_03dic')");
      pill.innerHTML = `<span class="cal-dt" style="background:#DC2626;color:#FFF;">03 Dic</span><span>Prueba RA2 · Guía 5 Ejercicios + VET</span>`;
      calStrip.appendChild(pill);
      const badge = document.querySelector("#cal-fdic26-bar .cal-badge-new");
      if (badge) {
        badge.textContent = "Guía RA2 · 5 Ejercicios + VET";
        badge.style.background = "#DC2626";
      }
    }

    if (Array.isArray(LEARN_TOPICS) && !LEARN_TOPICS.some(t => t.id === "t_guia_03dic")) {
      LEARN_TOPICS.push({
        id: "t_guia_03dic",
        tab: "guia_03dic",
        sub: null,
        retoIdx: 12,
        title: "12. [03 Dic · PRUEBA] Hoja de Cuaderno + Teoría + 5 Ejercicios y VET",
        s1: "<b>Paso 1 — Paso 0 (Lo que anotas primero) y Gráfico:</b> Mira las 3 fichas limpias de datos/trampas arriba de la hoja (no necesitas el PDF) e interactúa con el gráfico.",
        s2: "<b>Paso 2 — Resuelve en Papel (Modo Ciego):</b> Activa <b>Modo Ciego</b> arriba de la hoja cuadriculada, resuelve paso a paso y haz clic en cada círculo (01, 02…) y en cada resultado para comprobar.",
        s3: "<b>Paso 3 — Teoría VET y Autoevaluación:</b> Revisa las trampas clave y contesta las 4 preguntas rápidas en la pestaña <b>Teoría: VET y Turismo</b>."
      });
      const sel = document.getElementById("learn-topic-sel");
      if (sel) {
        const opt = document.createElement("option");
        opt.value = LEARN_TOPICS.length - 1;
        opt.textContent = LEARN_TOPICS[LEARN_TOPICS.length - 1].title;
        sel.appendChild(opt);
      }
    }

    if (Array.isArray(PRAC_RETOS) && !PRAC_RETOS.some(r => r.id === "r13")) {
      PRAC_RETOS.push({
        id: "r13", topicIdx: LEARN_TOPICS.length - 1, short: "13. Guía 03 Dic",
        title: "Simulacro Prueba 03 Dic — Aeropuerto, Muebles (Subsidio) y Valor de Opción",
        enun: "Verifica los 3 puntos clave de la <b>Guía de Evaluación Integrada de Proyectos</b> que entran en la prueba de mañana:",
        qs: [
          { lbl: "1. En el Aeropuerto (Q1 = 100.030, r = 12% perpetuo), el VANS social aproximado ($ millones) es:", type: "num", ans: 505, tol: 0.02, ph: "ej. 505" },
          { lbl: "2. En Muebles Zona del Carbón, ¿cuál es el Costo Social anual de los 4.800 m³ de madera con subsidio (US$)?", type: "num", ans: 834000, tol: 0.02, ph: "ej. 834000" },
          { lbl: "3. ¿Cómo clasifica el Valor de Opción (VO) dentro del VET?", type: "sel", opts: ["Seleccionar...", "Tercera categoría propia dentro del Valor de Uso (uso potencial futuro directo o indirecto)", "Valor de No Uso junto a Existencia", "No forma parte del VET"], ans: "Tercera categoría propia dentro del Valor de Uso (uso potencial futuro directo o indirecto)" }
        ],
        hint: "<b>Pista:</b> Aeropuerto VANS = −800M + 156,6M/0,12 ≈ +$505M. Madera = 3.000×185 + 1.800×155 = US$834.000.",
        sol: "1) <b>+$505M</b> | 2) <b>US$834.000</b> | 3) <b>Tercera categoría propia dentro del Valor de Uso (uso potencial futuro)</b>."
      });
      if (typeof saveStudioProg === "function") saveStudioProg();
    }

    const _oTab = window.openTab;
    if (typeof _oTab === "function") {
      window.openTab = function(name, btn) {
        const ret = _oTab.apply(this, arguments);
        if (name === "guia_03dic") { drawG03Ej1(); renderG03Vet(); }
        return ret;
      };
    }
    const _oAct = window.activatePanelClean;
    if (typeof _oAct === "function") {
      window.activatePanelClean = function(panelName) {
        const ret = _oAct.apply(this, arguments);
        if (panelName === "guia_03dic") { drawG03Ej1(); renderG03Vet(); }
        return ret;
      };
    }
  }

  montarGuia03Dic();
  try { drawG03Ej1(); drawG03Ej2(); drawG03Ej3(); drawG03Ej2b(); drawG03Ej4(); renderG03Vet(); } catch (e) {}
})();
</script>
"""


def inyectar_guia_03dic_60fps(html_base: str, modo_catedra: bool = False) -> str:
    if not html_base or 'id="js-guia-03dic-60fps"' in html_base:
        return html_base

    html_out = html_base
    if "</head>" in html_out:
        html_out = html_out.replace("</head>", CSS_GUIA_03DIC_60FPS + "\n</head>", 1)
    else:
        html_out = CSS_GUIA_03DIC_60FPS + html_out

    idx_body = html_out.rfind("</body>")
    if idx_body != -1:
        html_out = html_out[:idx_body] + JS_GUIA_03DIC_60FPS + "\n" + html_out[idx_body:]
    else:
        html_out = html_out + JS_GUIA_03DIC_60FPS
    try:
        from motor_ejercicio_09dic_piure import inyectar_ejercicio_09dic_piure
        html_out = inyectar_ejercicio_09dic_piure(html_out, modo_catedra=modo_catedra)
    except Exception:
        pass
    return html_out
