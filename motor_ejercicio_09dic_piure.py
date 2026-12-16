# -*- coding: utf-8 -*-
"""
motor_ejercicio_09dic_piure.py — PANEL 14 (60 FPS): EJERCICIO INTEGRADOR 09 DIC (PIURE MAULLÍN)
Se inyecta automáticamente al final de motor_guia_03dic_60fps.py dentro del Laboratorio 60 FPS.
"""

CSS_PIURE_09DIC = r"""
<style id="css-piure-09dic">
  #panel-piure_09dic, #panel-piure_09dic * { box-sizing: border-box; }
  .piu-sub { display: none; }
  .piu-sub.active { display: block; }
  .tab-btn.active[data-tab-piu="1"] {
    background: #0F766E !important;
    color: #FFFFFF !important;
    border-color: #115E59 !important;
  }
  .piu-grid2 {
    display: grid;
    grid-template-columns: 1.05fr 1.15fr;
    gap: 10px;
    margin: 8px 0;
  }
  @media (max-width: 860px) { .piu-grid2 { grid-template-columns: 1fr; } }
  .piu-card {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 11.8px;
    line-height: 1.48;
  }
  .piu-card-tit {
    font-size: 12px;
    font-weight: 800;
    color: #0F766E;
    margin-bottom: 6px;
  }
  .piu-warn {
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid #D97706;
    border-radius: 6px;
    padding: 8px 11px;
    font-size: 11.6px;
    color: #78350F;
    margin: 8px 0;
    line-height: 1.46;
  }
</style>
"""

JS_PIURE_09DIC = r"""
<script id="js-piure-09dic">
(function() {
  if (window.__piure09DicActivo) return;
  window.__piure09DicActivo = true;

  const _fI = v => (typeof fmtInt === "function" ? fmtInt(v) : Math.round(v).toLocaleString("es-CL"));
  const _fD = (v, d) => (typeof fmtDec === "function" ? fmtDec(v, d) : Number(v).toFixed(d).replace(".", ","));
  const _fUsd = (v, d = 2) => (v < 0 ? "-US$ " : "US$ ") + (d === 0 ? _fI(Math.abs(v)) : _fD(Math.abs(v), d));
  const _fa = (r, n) => (r <= 0 ? n : (1 - Math.pow(1 + r, -n)) / r);

  let piuMode = "coherente";
  let piuBlind = false;
  let piuVerb = false;
  const piuDone = {};

  const PANEL_PIURE_HTML = `
  <div id="panel-piure_09dic" class="panel">
    <div class="sec-title">
      <span>[09 Dic · Caso Integrador] Exportación de Piure Deshidratado (Maullín) — Prueba 21 Dic</span>
      <div class="btn-bar">
        <button id="piu-btn-num" class="act-btn primary" onclick="selPiuSub('num', this)">A. Privado, País, Subsidio y Gráfico (d–f)</button>
        <button id="piu-btn-teo" class="act-btn" onclick="selPiuSub('teo', this)">B. Árboles, MML y Externalidad EA5 (a–c, g)</button>
      </div>
    </div>

    <div id="piu-sub-num" class="piu-sub active">
      <div id="piu-nb-host"></div>

      <div class="g03-toggle-row">
        <button id="piu-m-coh" class="act-btn primary" onclick="setPiuMode('coherente')">Caso A: Coherente tabla CV (2 UMP/UE = 800k UMP)</button>
        <button id="piu-m-lit" class="act-btn" onclick="setPiuMode('literal')">Caso B: Literal 0,5 UMP/UE (200k UMP tope oferta)</button>
      </div>

      <div class="sliders-grid">
        <div class="sl-card"><div class="sl-head"><span>Tasa Descuento r (%)</span><span id="piu-r-v" class="sl-val">12,0%</span></div><input id="piu-r" type="range" min="5.5" max="18" step="0.5" value="12" oninput="drawPiure09()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Subsidio Piure (US$/UMP)</span><span id="piu-sub-v" class="sl-val">US$ 0,30</span></div><input id="piu-sub" type="range" min="0" max="0.6" step="0.05" value="0.30" oninput="drawPiure09()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Factor Divisa (FCSD)</span><span id="piu-div-v" class="sl-val">1,06</span></div><input id="piu-div" type="range" min="1.00" max="1.20" step="0.01" value="1.06" oninput="drawPiure09()" /></div>
        <div class="sl-card"><div class="sl-head"><span>Externalidad Ambiental (US$/UMP)</span><span id="piu-ext-v" class="sl-val">US$ 0,00</span></div><input id="piu-ext" type="range" min="0" max="0.50" step="0.05" value="0.00" oninput="drawPiure09()" /></div>
      </div>

      <div class="kpis">
        <div class="kpi" style="border-left-color:#1D4ED8;"><div class="kpi-lbl">VAN Privado (Perpetuo)</div><div id="piu-k-vanp" class="kpi-val">+US$ 1.275.378</div><div class="kpi-sub">Dep. 10a (escudo US$21,6k/a)</div></div>
        <div class="kpi" style="border-left-color:#7C3AED;"><div class="kpi-lbl">Inversión Social (Is)</div><div id="piu-k-is" class="kpi-val">US$ 1.061.818</div><div class="kpi-sub">Sin arancel 10% · MONC 0,5</div></div>
        <div class="kpi" style="border-left-color:#DC2626;"><div class="kpi-lbl">Costo Social Piure (+Ext.)</div><div id="piu-k-csmp" class="kpi-val">US$ 690.000/año</div><div id="piu-k-csmps" class="kpi-sub">Prod 315k + Menor Cons 375k</div></div>
        <div class="kpi" style="border-left-color:#059669;"><div class="kpi-lbl">VANS País (Perpetuo)</div><div id="piu-k-vans" class="kpi-val">+US$ 7.013.182</div><div id="piu-k-bns" class="kpi-sub">BNS = US$ 969.000/año</div></div>
      </div>

      <div class="piu-grid2">
        <div class="piu-card">
          <div class="piu-card-tit">Gráfico d) y g): Mercado del Piure en Maullín (Subsidio + Externalidad)</div>
          <svg id="svg-piure-mkt" viewBox="0 0 540 325"></svg>
        </div>
        <div class="piu-card">
          <div class="piu-card-tit">Resumen Privado vs. Social (US$)</div>
          <div id="piu-res-tbl"></div>
          <div id="piu-note-box" class="piu-warn"></div>
        </div>
      </div>
    </div>

    <div id="piu-sub-teo" class="piu-sub">
      <div class="piu-grid2">
        <div class="piu-card">
          <div class="piu-card-tit">a) Árbol de Problemas (Enfoque Brecha Laboral Costera)</div>
          <ul style="padding-left:16px;margin:4px 0;">
            <li><b>Problema central:</b> Alto desempleo y predominio del empleo informal en comunas costeras de la Región de Los Lagos.</li>
            <li><b>Causas directas:</b> (1) Baja demanda laboral estable anual; (2) Descalce de capacitación respecto a otras industrias locales; (3) Extracción de piure informal de bajo valor agregado.</li>
            <li><b>Efectos directos:</b> Ingresos familiares inestables, empleo precario por cuenta propia y menor dinamismo económico local.</li>
          </ul>
        </div>
        <div class="piu-card">
          <div class="piu-card-tit">b) Árbol de Objetivos y Ubicación del Proyecto</div>
          <ul style="padding-left:16px;margin:4px 0;">
            <li><b>Objetivo central:</b> Reducir el desempleo e informalidad laboral costera ofreciendo empleo formal estable todo el año.</li>
            <li><b>Medios directos:</b> (1) Demanda laboral estable; (2) <b>[PROYECTO] Planta exportadora de piure deshidratado</b> aprovechando habilidades locales existentes; (3) Formalización y agregación de valor exportador.</li>
            <li><b>Fines:</b> Empleo formal estable, estabilidad de ingresos familiares y desarrollo económico costero.</li>
          </ul>
        </div>
      </div>

      <div class="piu-card" style="margin:8px 0;">
        <div class="piu-card-tit">c) Marco Lógico: 1 Propósito, 1 Componente e Indicadores (Eficacia, Eficiencia y Calidad)</div>
        <table class="cl-tbl">
          <thead><tr><th>Nivel / Tipo</th><th>Definición aplicada al caso Piure Maullín</th></tr></thead>
          <tbody>
            <tr><td><b>Propósito</b></td><td style="text-align:left;font-family:inherit;">Reducir el desempleo e informalidad en comunas costeras de Los Lagos mediante empleo formal estable todo el año.</td></tr>
            <tr><td><b>Componente</b></td><td style="text-align:left;font-family:inherit;">Planta procesadora y exportadora de piure deshidratado operativa (capacidad 400.000 UE/año) con dotación local formal.</td></tr>
            <tr><td><b>Ind. Eficacia</b></td><td style="text-align:left;font-family:inherit;">(UE exportadas al año / 400.000 UE) × 100 · o · (Puestos estables cubiertos por residentes locales / Meta anual) × 100.</td></tr>
            <tr><td><b>Ind. Eficiencia</b></td><td style="text-align:left;font-family:inherit;">Costo total anual de producción (US$) / UE producidas (meta ≤ US$ 5,125/UE) · o · Inversión ejecutada / Presupuesto.</td></tr>
            <tr><td><b>Ind. Calidad</b></td><td style="text-align:left;font-family:inherit;">% de lotes exportados que cumplen normativa sanitaria sin rechazo (meta ≥ 98%) · o · % de retención laboral anual.</td></tr>
          </tbody>
        </table>
      </div>

      <div class="piu-card">
        <div class="piu-card-tit">g) Externalidad Ambiental, Impacto en el Gráfico d) y Valoración (Clase EA 5)</div>
        <ul style="padding-left:16px;margin:4px 0;">
          <li><b>Externalidad posible:</b> (1) Sobreexplotación del banco natural de piure en Maullín al pasar de 1,5M a 1,8M UMP/año; o (2) Malos olores y descarga de riles orgánicos del proceso de deshidratación.</li>
          <li><b>Efecto en el gráfico de d):</b> <i>(nota: el PDF dice "c)" por error de letra, corresponde al gráfico d))</i>. La curva de <b>Costo Marginal Social (S_social)</b> se desplaza <b>hacia arriba</b> por sobre S privada en el monto del daño externo unitario (pruébalo moviendo el slider <i>Externalidad Ambiental</i> en la pestaña A), aumentando el costo social y reduciendo el VANS.</li>
          <li><b>Métodos de valoración (Dixon 1990 / Barzev 1999 / EA 5):</b>
            <b>Cambio en la Productividad</b> (pérdida de captura futura a precios sombra) para sobreexplotación;
            <b>Precios Hedónicos (MPH)</b> o <b>Valoración Contingente (MVC referéndum DAP/DAA)</b> para malos olores en viviendas cercanas;
            <b>Costo de Viaje (MCV)</b> si deteriora el turismo recreativo costero (área entre D1 y D2).</li>
        </ul>
      </div>
    </div>
  </div>
  `;

  window.selPiuSub = function(k, btn) {
    document.querySelectorAll("#panel-piure_09dic .piu-sub").forEach(d => d.classList.remove("active"));
    const elT = document.getElementById("piu-sub-" + k);
    if (elT) elT.classList.add("active");
    if (btn && btn.parentElement) {
      btn.parentElement.querySelectorAll(".act-btn").forEach(b => b.classList.remove("primary"));
      btn.classList.add("primary");
    }
    if (k === "num") drawPiure09();
  };

  window.setPiuMode = function(m) {
    piuMode = m;
    document.getElementById("piu-m-coh").classList.toggle("primary", m === "coherente");
    document.getElementById("piu-m-lit").classList.toggle("primary", m === "literal");
    drawPiure09();
  };

  window.togglePiuBlind = function() {
    piuBlind = !piuBlind;
    const sh = document.getElementById("piu-nb-sheet");
    if (sh) sh.classList.toggle("blind", piuBlind);
    const b = document.getElementById("piu-b-btn");
    if (b) { b.classList.toggle("on", piuBlind); b.textContent = piuBlind ? "Modo Ciego: ON" : "Modo Ciego (Practicar)"; }
  };

  window.togglePiuVerb = function() {
    piuVerb = !piuVerb;
    const v = document.getElementById("piu-verb");
    if (v) v.classList.toggle("open", piuVerb);
    const b = document.getElementById("piu-v-btn");
    if (b) b.textContent = piuVerb ? "Ocultar enunciado PDF" : "Ver enunciado PDF";
  };

  window.togglePiuStep = function(idx, tot) {
    piuDone[idx] = !piuDone[idx];
    const row = document.getElementById("piu-st-" + idx);
    const nm = document.getElementById("piu-nm-" + idx);
    if (row) row.classList.toggle("done", !!piuDone[idx]);
    if (nm) nm.textContent = piuDone[idx] ? "✓" : String(idx + 1).padStart(2, "0");
    let cnt = 0; for (let i = 0; i < tot; i++) if (piuDone[i]) cnt++;
    const pr = document.getElementById("piu-prog");
    if (pr) pr.textContent = `${cnt} / ${tot} pasos`;
  };

  window.drawPiure09 = function() {
    const r = +document.getElementById("piu-r").value / 100;
    const sub = +document.getElementById("piu-sub").value;
    const fcsd = +document.getElementById("piu-div").value;
    const extU = +document.getElementById("piu-ext").value;

    document.getElementById("piu-r-v").textContent = _fD(r * 100, 1) + "%";
    document.getElementById("piu-sub-v").textContent = "US$ " + _fD(sub, 2);
    document.getElementById("piu-div-v").textContent = _fD(fcsd, 2);
    document.getElementById("piu-ext-v").textContent = "US$ " + _fD(extU, 2);

    const invP = 1180000;
    const dep = 108000;
    const ingP = 2400000, cvP = 1800000, cfP = 250000;
    const ebitda = ingP - cvP - cfP;
    const tR = 0.20;
    const fcPerp = ebitda * (1 - tR);
    const escDep = dep * tR;
    const fa10 = _fa(r, 10);
    const vanP = -invP + fcPerp / r + escDep * fa10;

    const invS = 100000 + 300000 + 200000 * 0.5 + 80000 + (500000 / 1.10) * fcsd;
    const vsp = ingP * fcsd;
    const csSinMp = (200000 * 0.5 + 600000 * 0.7 + 200000) + (125000 * 0.5 + 75000 * 0.7 + 50000);

    const pp0 = 0.5 + sub, pp1 = 1.0 + sub;
    const ppProm = (pp0 + pp1) / 2;
    const pcProm = 0.75;

    let qOf = 300000, qCons = 500000;
    let csMpProd = qOf * ppProm, csMpCons = qCons * pcProm;
    if (piuMode === "literal") {
      qOf = 200000; qCons = 0;
      csMpProd = qOf * ppProm; csMpCons = 0;
    }
    const csExt = qOf * extU;
    const csMpTot = csMpProd + csMpCons + csExt;
    const ctS = csSinMp + csMpTot;
    const bns = vsp - ctS;
    const vans = -invS + bns / r;

    document.getElementById("piu-k-vanp").textContent = (vanP >= 0 ? "+" : "") + _fUsd(vanP, 0);
    document.getElementById("piu-k-is").textContent = _fUsd(invS, 0);
    document.getElementById("piu-k-csmp").textContent = _fUsd(csMpTot, 0) + "/año";
    document.getElementById("piu-k-csmps").textContent = piuMode === "coherente"
      ? `Prod ${_fUsd(csMpProd,0)} + Cons ${_fUsd(csMpCons,0)}` + (csExt > 0 ? ` + Ext ${_fUsd(csExt,0)}` : "")
      : `200k × ${_fD(ppProm,2)}` + (csExt > 0 ? ` + Ext ${_fUsd(csExt,0)}` : "");
    document.getElementById("piu-k-vans").textContent = (vans >= 0 ? "+" : "") + _fUsd(vans, 0);
    document.getElementById("piu-k-bns").textContent = `BNS = ${_fUsd(bns, 0)}/año`;

    const pasos = [
      {
        tit: "Calcula VAN Privado perpetuo con depreciación a 10 años (e)",
        concepto: "Terreno no se deprecia",
        why: "Activos depreciables = $580k + $500k = $1.080k → Dep = $108k/año (10 años). Impuesto renta = 20%.",
        eq: `EBITDA = $2.400k − $1.800k − $250k = $350.000  |  FC_perp = $350k × 0,80 = $280.000/a<br>Escudo Dep (10a) = $108k × 0,20 = $21.600/a × FA(${_fD(r*100,1)}%,10)=${_fD(fa10,4)} = ${_fUsd(escDep*fa10,2)}<br>VANp = −$1.180.000 + $280.000/${_fD(r,3)} + ${_fUsd(escDep*fa10,2)}`,
        res: `VANp = +${_fUsd(vanP, 2)}`
      },
      {
        tit: "Corrige la Inversión Social en t=0 (f)",
        concepto: "Arancel 10% + MONC 0,5",
        why: "Quita arancel 10% a maquinaria (÷ 1,10) y aplica FCSD " + _fD(fcsd,2) + "; en construcción aplica MONC = 0,5.",
        eq: `Terreno+Oficinas = $100k + $300k + ($200k × 0,5) + $80k = $580.000<br>Maquinaria = ($500.000 / 1,10) × ${_fD(fcsd,2)} = ${_fUsd((500000/1.10)*fcsd, 2)}`,
        res: `Is = ${_fUsd(invS, 2)}`
      },
      {
        tit: "Calcula VSP y Costos Sociales sin Materia Prima (f)",
        concepto: "Divisas y Mano de Obra",
        why: "Ventas 100% exportación × FCSD " + _fD(fcsd,2) + ". Corrige MONC (0,5) y MOSC (0,7) en CV y en CF.",
        eq: `VSP = $2.400.000 × ${_fD(fcsd,2)} = ${_fUsd(vsp, 0)}/año<br>CV sin MP = $100k(MONC) + $420k(MOSC) + $200k(Mat) = $720.000<br>CF Soc = $62,5k(MONC) + $52,5k(MOSC) + $50k(Serv) = $165.000  ⇒  Subtotal = $885.000`,
        res: `VSP = ${_fUsd(vsp, 0)}`
      },
      {
        tit: "Valora el Piure (Subsidio US$ " + _fD(sub,2) + ") y calcula VANS (f)",
        concepto: piuMode === "coherente" ? "Caso A: 800k UMP (Coherente)" : "Caso B: 200k UMP (Literal)",
        why: "Precio productor Pp = " + _fD(pp0,2) + " → " + _fD(pp1,2) + " (prom. " + _fD(ppProm,2) + "); precio comprador Pc = 0,50 → 1,00 (prom. 0,75).",
        eq: (piuMode === "coherente"
          ? `CS_MP = 300k×$${_fD(ppProm,2)} (${_fUsd(csMpProd,0)}) + 500k×$0,75 (${_fUsd(csMpCons,0)})` + (csExt > 0 ? ` + Ext(${_fUsd(csExt,0)})` : "")
          : `CS_MP = 200k×$${_fD(ppProm,2)} (${_fUsd(csMpProd,0)})` + (csExt > 0 ? ` + Ext(${_fUsd(csExt,0)})` : ""))
          + ` = ${_fUsd(csMpTot,0)}<br>BNS = ${_fUsd(vsp,0)} − ($885.000 + ${_fUsd(csMpTot,0)}) = ${_fUsd(bns,0)}/año  ⇒  VANS = −${_fUsd(invS,2)} + ${_fUsd(bns/r,2)}`,
        res: `VANS = +${_fUsd(vans, 2)}`
      }
    ];

    let cnt = 0; for (let i = 0; i < pasos.length; i++) if (piuDone[i]) cnt++;
    const stepsHtml = pasos.map((p, idx) => `
      <div id="piu-st-${idx}" class="nb-step${piuDone[idx] ? ' done' : ''}">
        <div id="piu-nm-${idx}" class="nb-num" onclick="togglePiuStep(${idx}, ${pasos.length})">${piuDone[idx] ? '✓' : String(idx + 1).padStart(2, '0')}</div>
        <div class="nb-card">
          <div class="nb-card-top"><span class="nb-card-tit">${p.tit}</span><span class="nb-concept-pill">${p.concepto}</span></div>
          <div class="nb-card-why">${p.why}</div>
          <div class="nb-calc-row"><span class="nb-eq">${p.eq}</span><span class="nb-res" onclick="this.classList.toggle('peek')">${p.res}</span></div>
        </div>
      </div>`).join("");

    document.getElementById("piu-nb-host").innerHTML = `
      <div id="piu-nb-sheet" class="nb-sheet${piuBlind ? ' blind' : ''}">
        <div class="nb-topbar">
          <div class="nb-top-l"><span class="nb-tag" style="background:#0F766E;">Ejercicio 09 Dic</span><span class="nb-title">Piure Deshidratado en Maullín (400.000 UE/año · FOB US$6)</span></div>
          <div class="nb-top-r">
            <span id="piu-prog" class="nb-prog">${cnt} / ${pasos.length} pasos</span>
            <button id="piu-v-btn" class="nb-btn" onclick="togglePiuVerb()">${piuVerb ? "Ocultar enunciado PDF" : "Ver enunciado PDF"}</button>
            <button id="piu-b-btn" class="nb-btn${piuBlind ? ' on' : ''}" onclick="togglePiuBlind()">${piuBlind ? "Modo Ciego: ON" : "Modo Ciego (Practicar)"}</button>
          </div>
        </div>
        <div id="piu-verb" class="nb-verbatim${piuVerb ? ' open' : ''}">
          <p><b>Enunciado (Ejercicio 09,12.pdf):</b> Exportación de piure deshidratado desde la costa de Los Lagos (400.000 UE/año a FOB US$6). Inversiones: terreno US$100k, construcción US$580k (300k mat, 200k MONC, 80k MOC), maquinaria importada US$500k (arancel 10% incl.). CV/UE: MP US$2, MONC US$0,5, MOSC US$1,5, mat. nac. US$0,5. CF: US$250k/año (50% MONC, 30% MOSC, 20% servicios básicos). Mercado piure Maullín: 1,5M → 1,8M UMP/año, precio US$0,5 → US$1,0/UMP, subsidio productores US$0,3/UMP, sin IVA. Tasa 12% real anual, vida útil infinita, dep. lineal 10 años, MONC 0,5, MOSC 0,7, FCSD 1,06, renta 20%.</p>
        </div>
        <div class="nb-paper"><div class="nb-steps">${stepsHtml}</div></div>
      </div>`;

    document.getElementById("piu-res-tbl").innerHTML = `
      <table class="cl-tbl">
        <thead><tr><th>Partida (US$)</th><th>Privado</th><th>País (Social)</th></tr></thead>
        <tbody>
          <tr><td style="text-align:left;">Inversión Inicial (t=0)</td><td>-${_fUsd(invP, 0)}</td><td>-${_fUsd(invS, 2)}</td></tr>
          <tr><td style="text-align:left;">Ingresos / VSP anual</td><td>${_fUsd(ingP, 0)}</td><td>${_fUsd(vsp, 0)}</td></tr>
          <tr><td style="text-align:left;">Materia Prima (Piure)</td><td>-$800.000</td><td>-${_fUsd(csMpTot, 0)}</td></tr>
          <tr><td style="text-align:left;">Otros CV + CF anual</td><td>-$1.250.000</td><td>-$885.000</td></tr>
          <tr><td style="text-align:left;">Flujo Neto Anual (Años 1–10 / ∞)</td><td>$301,6k / $280k</td><td>${_fUsd(bns, 0)}</td></tr>
          <tr class="ra2-highlight-row"><td style="text-align:left;"><b>VAN / VANS (${_fD(r*100,1)}% perpetuo)</b></td><td><b>+${_fUsd(vanP, 2)}</b></td><td><b>+${_fUsd(vans, 2)}</b></td></tr>
        </tbody>
      </table>`;

    document.getElementById("piu-note-box").innerHTML =
      `<b>Alerta de consistencia del PDF:</b> la tabla de CV cobra <b>US$2/UE</b> a un precio de <b>US$1/UMP</b>, lo que equivale a <b>2 UMP/UE</b> (800k UMP: 300k oferta nueva + 500k menor consumo). El "0,5" del párrafo es un error de tipeo (200k UMP no cuadra con +300k de mayor producción). Deja esta nota explícita en la prueba.`;

    const svg = document.getElementById("svg-piure-mkt");
    if (svg && typeof el === "function" && typeof drawAxesPizarra === "function") {
      svg.innerHTML = "";
      if (typeof addDefs === "function") addDefs(svg);
      const M = { l: 74, r: 58, t: 28, b: 50 }, W = 540, H = 325;
      const pMax = Math.max(1.65, pp1 + extU + 0.22);
      const sx = q => M.l + ((q - 850000) / 1150000) * (W - M.l - M.r);
      const sy = p => H - M.b - (p / pMax) * (H - M.t - M.b);
      drawAxesPizarra(svg, M.l, M.t, W - M.r, H - M.b, "Precio (US$/UMP)", "Piure (UMP/año)");

      const qd1 = piuMode === "coherente" ? 1000000 : 1500000;
      const qOfEnd = piuMode === "coherente" ? 1800000 : 1700000;

      if (piuMode === "coherente") {
        el("polygon", { points: `${sx(qd1)},${H-M.b} ${sx(1500000)},${H-M.b} ${sx(1500000)},${sy(0.5)} ${sx(qd1)},${sy(1.0)}`, fill: "rgba(29,78,216,0.20)", stroke: "#1D4ED8", "stroke-width": "1.2" }, svg);
      }
      el("polygon", { points: `${sx(1500000)},${H-M.b} ${sx(qOfEnd)},${H-M.b} ${sx(qOfEnd)},${sy(pp1)} ${sx(1500000)},${sy(pp0)}`, fill: "rgba(220,38,38,0.20)", stroke: "#DC2626", "stroke-width": "1.2" }, svg);

      if (extU > 0) {
        el("polygon", { points: `${sx(1500000)},${sy(pp0)} ${sx(qOfEnd)},${sy(pp1)} ${sx(qOfEnd)},${sy(pp1+extU)} ${sx(1500000)},${sy(pp0+extU)}`, fill: "rgba(217,119,6,0.34)", stroke: "#D97706", "stroke-width": "1.4" }, svg);
        el("line", { x1: sx(1350000), y1: sy(pp0 - 0.25 + extU), x2: sx(1900000), y2: sy(pp1 + 0.16 + extU), stroke: "#D97706", "stroke-width": "2.3", "stroke-dasharray": "5,3" }, svg);
        drawPill(svg, sx(1900000) + 4, sy(pp1 + 0.16 + extU), "S+Ext", "#D97706", "#FFFBEB", "start", "8.8");
      }

      el("line", { x1: sx(1350000), y1: sy(Math.max(0.1, pp0 - 0.25)), x2: sx(1900000), y2: sy(pp1 + 0.16), stroke: "#DC2626", "stroke-width": "2.4" }, svg);
      el("line", { x1: sx(1350000), y1: sy(0.25), x2: sx(1900000), y2: sy(1.16), stroke: "#64748B", "stroke-width": "1.8", "stroke-dasharray": "5,3" }, svg);
      el("line", { x1: sx(920000), y1: sy(1.08), x2: sx(1680000), y2: sy(0.32), stroke: "#0F172A", "stroke-width": "2.3" }, svg);
      el("line", { x1: sx(1650000), y1: sy(1.15), x2: sx(1940000), y2: sy(0.86), stroke: "#1D4ED8", "stroke-width": "2.2", "stroke-dasharray": "5,3" }, svg);

      [[0.5, "Pc0 $0,5", "#475569"], [1.0, "Pc1 $1,0", "#1D4ED8"], [pp0, "Pp0 $"+_fD(pp0,2), "#DC2626"], [pp1, "Pp1 $"+_fD(pp1,2), "#991B1B"]].forEach(([pv, lb, col]) => {
        el("line", { x1: M.l, y1: sy(pv), x2: sx(1800000), y2: sy(pv), stroke: col, "stroke-dasharray": "3,3", "stroke-width": "0.9", opacity: "0.6" }, svg);
        const ty = el("text", { x: M.l - 6, y: sy(pv) + 3.5, fill: col, "font-size": "9", "font-weight": "800", "text-anchor": "end" }, svg);
        ty.textContent = lb;
      });
      [[1000000, "1,0M", "#1D4ED8"], [1500000, "1,5M", "#0F172A"], [1800000, "1,8M", "#DC2626"]].forEach(([qv, lb, col]) => {
        const tx = el("text", { x: sx(qv), y: H - M.b + 15, fill: col, "font-size": "9.2", "font-weight": "800", "text-anchor": "middle" }, svg);
        tx.textContent = lb;
      });
      drawPill(svg, sx(1900000) + 4, sy(pp1 + 0.16), "S (Pp)", "#DC2626", "#FEF2F2", "start", "8.8");
      drawPill(svg, sx(1900000) + 4, sy(1.16), "S−Sub", "#475569", "#F8FAFC", "start", "8.5");
      drawPill(svg, sx(1650000), sy(0.22), `Prod: $${_fI(csMpProd/1000)}k`, "#DC2626", "#FEF2F2", "middle", "8.8");
      if (piuMode === "coherente") drawPill(svg, sx(1250000), sy(0.22), `Cons: $${_fI(csMpCons/1000)}k`, "#1D4ED8", "#EFF6FF", "middle", "8.8");
    }
  };

  function montarPiure09() {
    const wrap = document.getElementById("app-wrap");
    if (!wrap || document.getElementById("panel-piure_09dic")) return;
    const prac = document.getElementById("panel-practicar");
    if (prac) prac.insertAdjacentHTML("beforebegin", PANEL_PIURE_HTML);
    else wrap.insertAdjacentHTML("beforeend", PANEL_PIURE_HTML);

    const topTabs = document.querySelector(".top-tabs");
    if (topTabs && !topTabs.querySelector("[data-tab-piu='1']")) {
      const btn = document.createElement("button");
      btn.className = "tab-btn";
      btn.dataset.tabPiu = "1";
      btn.setAttribute("onclick", "openTab('piure_09dic', this)");
      btn.style.borderColor = "#0F766E";
      btn.style.color = "#0F766E";
      btn.style.fontWeight = "800";
      btn.textContent = "14. [09 Dic · PIURE] Caso Maullín (Prueba 21 Dic)";
      topTabs.appendChild(btn);
    }

    const calStrip = document.querySelector("#cal-fdic26-bar .cal-strip");
    if (calStrip && !calStrip.querySelector("[data-cal-piu='1']")) {
      const pill = document.createElement("button");
      pill.className = "cal-pill cp-new";
      pill.dataset.calPiu = "1";
      pill.setAttribute("onclick", "jumpToTab('piure_09dic')");
      pill.innerHTML = `<span class="cal-dt" style="background:#0F766E;color:#FFF;">09 Dic</span><span>Caso Piure Maullín → Prueba 21 Dic</span>`;
      calStrip.appendChild(pill);
    }

    if (typeof LEARN_TOPICS !== "undefined" && Array.isArray(LEARN_TOPICS) && !LEARN_TOPICS.some(t => t.id === "t_piure_09dic")) {
      LEARN_TOPICS.push({
        id: "t_piure_09dic",
        tab: "piure_09dic",
        sub: null,
        retoIdx: 13,
        title: "13. [09 Dic · NUEVO] Caso Integrador Piure Maullín (Árboles + MML + Subsidio + EA5)",
        s1: "<b>Paso 1:</b> Revisa el gráfico del mercado del piure con subsidio y mueve el slider de externalidad ambiental.",
        s2: "<b>Paso 2:</b> Activa Modo Ciego en la hoja de cuaderno y compara Caso A (coherente) vs. Caso B (literal).",
        s3: "<b>Paso 3:</b> Abre la pestaña B para repasar Árboles, Indicadores MML y valoración de externalidades."
      });
      const sel = document.getElementById("learn-topic-sel");
      if (sel) {
        const opt = document.createElement("option");
        opt.value = LEARN_TOPICS.length - 1;
        opt.textContent = LEARN_TOPICS[LEARN_TOPICS.length - 1].title;
        sel.appendChild(opt);
      }
    }

    if (typeof PRAC_RETOS !== "undefined" && Array.isArray(PRAC_RETOS) && !PRAC_RETOS.some(r => r.id === "r14")) {
      PRAC_RETOS.push({
        id: "r14", topicIdx: (typeof LEARN_TOPICS !== "undefined" ? LEARN_TOPICS.length - 1 : 12), short: "14. Piure 09 Dic",
        title: "Simulacro Prueba 21 Dic — Caso Integrador Piure Deshidratado (Maullín)",
        enun: "Con los datos de <b>Ejercicio 09,12.pdf</b> (400k UE a US$6 FOB, dep. 10 años, renta 20%, r=12% perpetuo, FCSD 1,06, MONC 0,5, MOSC 0,7):",
        qs: [
          { lbl: "1. VAN Privado (US$, redondeado al entero más cercano)", type: "num", ans: 1275378, tol: 0.02, ph: "ej. 1275378" },
          { lbl: "2. Inversión Social Is en t=0 (US$, sin arancel 10% y con MONC 0,5)", type: "num", ans: 1061818, tol: 0.02, ph: "ej. 1061818" },
          { lbl: "3. VANS País en Caso A coherente (800k UMP, US$)", type: "num", ans: 7013182, tol: 0.02, ph: "ej. 7013182" }
        ],
        hint: "<b>Pista:</b> Dep = $1.080k/10 = $108k (terreno no se deprecia). FA(12%,10)=5,6502. CS_MP = 300k×1,05 + 500k×0,75 = $690k.",
        sol: "1) <b>+US$ 1.275.378</b> | 2) <b>US$ 1.061.818</b> | 3) <b>+US$ 7.013.182</b>."
      });
      if (typeof saveStudioProg === "function") saveStudioProg();
    }

    const _oT = window.openTab;
    if (typeof _oT === "function") {
      window.openTab = function(name, btn) {
        const ret = _oT.apply(this, arguments);
        if (name === "piure_09dic") drawPiure09();
        return ret;
      };
    }
    const _oA = window.activatePanelClean;
    if (typeof _oA === "function") {
      window.activatePanelClean = function(p) {
        const ret = _oA.apply(this, arguments);
        if (p === "piure_09dic") drawPiure09();
        return ret;
      };
    }
  }

  montarPiure09();
  try { drawPiure09(); } catch (e) {}
})();
</script>
"""


def inyectar_ejercicio_09dic_piure(html_base: str, modo_catedra: bool = False) -> str:
    if not html_base or 'id="js-piure-09dic"' in html_base:
        return html_base
    out = html_base.replace("</head>", CSS_PIURE_09DIC + "\n</head>", 1) if "</head>" in html_base else CSS_PIURE_09DIC + html_base
    idx = out.rfind("</body>")
    return (out[:idx] + JS_PIURE_09DIC + "\n" + out[idx:]) if idx != -1 else (out + JS_PIURE_09DIC)
