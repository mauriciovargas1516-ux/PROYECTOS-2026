# -*- coding: utf-8 -*-
"""
motor_guia_03dic_60fps.py — MODO CUADERNO + TEORÍA CLARA + SOLUCIONARIO 60 FPS (PRUEBA 03 DIC 2026)
Se inyecta nativamente dentro del laboratorio 60 FPS de PROYECTOS-2026 (Tab 13, Tema 12,
Cronograma FDIC26 y Reto 13). Incluye en cada uno de los 5 ejercicios:
  1) Planteamiento completo y ficha de datos clave (sin necesidad de abrir el PDF de la guía).
  2) Explicación teórica intuitiva ("¿Por qué se hace así?" + trampas de prueba).
  3) Hoja de ruta "Hazlo en tu Cuaderno" paso a paso con checkboxes y Modo Ciego para practicar en papel.
  4) Simuladores 60 FPS, gráficos vectoriales y conciliación Eficiencia vs. Agencia en vivo.
"""

CSS_GUIA_03DIC_60FPS = r"""
<style id="css-guia-03dic-60fps">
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
  .g03-enun {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-left: 4.5px solid #0F172A;
    border-radius: 7px;
    padding: 9px 12px;
    margin: 6px 0 9px 0;
    font-size: 11.7px;
    line-height: 1.48;
    color: #1E293B;
  }
  .g03-enun summary {
    cursor: pointer;
    font-weight: 800;
    color: #0F172A;
    font-size: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 6px;
    list-style: none;
  }
  .g03-enun summary::-webkit-details-marker { display: none; }
  .g03-enun-body {
    margin-top: 8px;
    padding-top: 8px;
    border-top: 1px dashed #CBD5E1;
  }
  .g03-chips {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
    margin-top: 7px;
  }
  .g03-chip {
    background: #F1F5F9;
    border: 1px solid #CBD5E1;
    color: #0F172A;
    border-radius: 5px;
    padding: 2px 7px;
    font-family: Consolas, monospace;
    font-size: 10.8px;
    font-weight: 700;
  }
  .g03-chip.gc-ask {
    background: #EFF6FF;
    border-color: #93C5FD;
    color: #1E3A8A;
    font-family: inherit;
  }
  .g03-teoria {
    background: linear-gradient(135deg, #F8FAFC 0%, #F0FDF4 100%);
    border: 1px solid #BBF7D0;
    border-left: 4.5px solid #059669;
    border-radius: 7px;
    padding: 9px 12px;
    margin: 8px 0 9px 0;
    font-size: 11.8px;
    line-height: 1.5;
    color: #1E293B;
  }
  .g03-teoria-tit {
    font-size: 11.6px;
    font-weight: 800;
    color: #065F46;
    text-transform: uppercase;
    letter-spacing: 0.25px;
    margin-bottom: 5px;
  }
  .g03-teoria ul {
    margin: 4px 0 0 17px;
    padding: 0;
  }
  .g03-teoria li { margin-bottom: 4px; }
  .g03-cuad {
    background: #FFFDF7;
    border: 1.5px solid #E2D9C5;
    border-left: 5px solid #1D4ED8;
    border-radius: 8px;
    padding: 10px 13px;
    margin: 9px 0;
  }
  .g03-cuad-head {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 8px;
    padding-bottom: 6px;
    border-bottom: 1px dashed #CBD5E1;
  }
  .g03-cuad-tit {
    font-size: 12px;
    font-weight: 800;
    color: #1E3A8A;
  }
  .g03-paso {
    display: grid;
    grid-template-columns: 20px 1fr;
    gap: 8px;
    align-items: start;
    padding: 6px 8px;
    margin-bottom: 5px;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 6px;
    font-size: 11.7px;
    line-height: 1.46;
    color: #1E293B;
  }
  .g03-paso.done {
    background: #F0FDF4;
    border-color: #86EFAC;
  }
  .g03-paso input[type="checkbox"] {
    margin-top: 3px;
    cursor: pointer;
    width: 15px;
    height: 15px;
  }
  .g03-eq-txt {
    display: inline-block;
    margin-top: 3px;
    padding: 2px 7px;
    border-radius: 4px;
    background: #F8FAFC;
    border: 1px solid #E2E8F0;
    font-family: Consolas, monospace;
    font-size: 11.2px;
    color: #0F172A;
  }
  .g03-ans {
    display: inline-block;
    padding: 1px 6px;
    border-radius: 4px;
    background: #DCFCE7;
    color: #14532D;
    font-family: Consolas, monospace;
    font-weight: 800;
    font-size: 11.3px;
    transition: filter 0.14s ease;
  }
  .g03-cuad.blind .g03-ans {
    filter: blur(5.5px);
    user-select: none;
    cursor: pointer;
    background: #CBD5E1;
  }
  .g03-cuad.blind .g03-ans.peek {
    filter: none;
    background: #DCFCE7;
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
    margin-bottom: 8px;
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
  .wrap.mode-aprender.step-1 #panel-guia_03dic .g03-cuad,
  .wrap.mode-aprender.step-1 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-1 #panel-guia_03dic .tutor-box { display: none; }
  .wrap.mode-aprender.step-2 #panel-guia_03dic .g03-grid2,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .g03-teoria,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .tutor-box { display: none; }
  .wrap.mode-aprender.step-2 #panel-guia_03dic .g03-cuad { display: block; }
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-grid2,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .sliders-grid,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-toggle-row { display: none; }
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-teoria,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-cuad,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .tutor-box { display: block; }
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
  const g03ChecksState = {};

  window.toggleG03Blind = function(key) {
    g03BlindState[key] = !g03BlindState[key];
    const box = document.getElementById("g03-cuad-" + key);
    if (box) box.classList.toggle("blind", !!g03BlindState[key]);
    const btn = document.getElementById("g03-blind-btn-" + key);
    if (btn) btn.textContent = g03BlindState[key] ? "Mostrar Resultados" : "Modo Ciego (Practicar en papel)";
  };

  window.toggleG03Check = function(chkKey, elChk) {
    g03ChecksState[chkKey] = !!elChk.checked;
    const row = elChk.closest(".g03-paso");
    if (row) row.classList.toggle("done", !!elChk.checked);
  };

  window.peekG03Ans = function(elSpan) {
    elSpan.classList.toggle("peek");
  };

  function renderCuaderno(key, titulo, pasos) {
    const box = document.getElementById("g03-cuad-" + key);
    if (!box) return;
    const isBlind = !!g03BlindState[key];
    box.className = "g03-cuad" + (isBlind ? " blind" : "");
    const pasosHtml = pasos.map((p, idx) => {
      const ck = `${key}_p${idx}`;
      const isDone = !!g03ChecksState[ck];
      return `
        <div class="g03-paso${isDone ? ' done' : ''}">
          <input type="checkbox" ${isDone ? 'checked' : ''} onchange="toggleG03Check('${ck}', this)" title="Marcar paso listo en tu cuaderno" />
          <div>
            <b>Paso ${idx + 1} — ${p.tit}:</b> ${p.desc}
            ${p.eq ? `<br><span class="g03-eq-txt">${p.eq}</span>` : ""}
            ${p.res ? ` &nbsp;⇒&nbsp; <span class="g03-ans" onclick="peekG03Ans(this)" title="Clic para revelar/ocultar">${p.res}</span>` : ""}
          </div>
        </div>`;
    }).join("");
    box.innerHTML = `
      <div class="g03-cuad-head">
        <span class="g03-cuad-tit">Modo Cuaderno Paso a Paso — ${titulo} (marca cada paso mientras lo haces en papel)</span>
        <button id="g03-blind-btn-${key}" class="act-btn" style="padding:3px 9px;font-size:11px;" onclick="toggleG03Blind('${key}')">
          ${isBlind ? "Mostrar Resultados" : "Modo Ciego (Practicar en papel)"}
        </button>
      </div>
      ${pasosHtml}`;
  }

  const PANEL_GUIA_03DIC_HTML = `
  <div id="panel-guia_03dic" class="panel">
    <div class="sec-title">
      <span>[03 Dic · Guía Prueba] Modo Cuaderno + Teoría Clara + 5 Ejercicios en Vivo (Sin abrir el PDF)</span>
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
      <details class="g03-enun" open>
        <summary>
          <span>Planteamiento Completo y Datos Clave — Ejercicio 1: Remodelación y Ampliación de Aeropuerto</span>
          <span class="enun-badge">Sin necesidad de abrir la guía PDF</span>
        </summary>
        <div class="g03-enun-body">
          El Estado evalúa remodelar un aeropuerto estatal que hoy mueve <b>70.000 pax/año</b> con tarifa <b>$5.000</b> (incluye impuesto de <b>$500</b>), costo marginal privado <b>$1.500/pax</b>, costos fijos <b>$60M/año</b> y una <b>externalidad negativa por ruido/accidentes de $200/pax</b>. La ampliación requiere invertir <b>$1.000M privados</b> (<b>80% social = $800M</b>), sube capacidad máxima a <b>120.000 pax/año</b>, baja el costo marginal privado a <b>$500/pax</b>, sube costos fijos en <b>+$20M/año</b> (a $80M) y baja la tarifa a <b>$3.500</b> (impuesto incluido). Demanda lineal con elasticidad <b>ε = −1,43</b>, tasa social <b>12%</b> real anual y <b>vida útil infinita</b>.
          <div class="g03-chips">
            <span class="g03-chip">Q0=70.000 · Cap=120.000</span>
            <span class="g03-chip">Pc: $5.000 → $3.500 (Imp $500)</span>
            <span class="g03-chip">CmgP: $1.500 → $500 | Ext: $200</span>
            <span class="g03-chip">CF: $60M → $80M | Inv: $1.000M ($800M soc)</span>
            <span class="g03-chip">ε = -1,43 | r_soc = 12% (∞)</span>
            <span class="g03-chip gc-ask">Piden: a) Gráfico, Q1, precios y Cmg · b) VAN Privado vs VANS · c) Licitación privada 10a al 16%</span>
          </div>
        </div>
      </details>

      <div class="g03-teoria">
        <div class="g03-teoria-tit">Fuerza Teórica — Entiende el "Por Qué" antes de calcular</div>
        <ul>
          <li><b>Impuesto de $500 (cuña entre comprador y operador):</b> el pasajero paga <b>P<sub>c</sub></b> ($5.000 → $3.500), pero al operador solo le queda <b>P<sub>p</sub> = P<sub>c</sub> − $500</b> ($4.500 → $3.000). Para el país el impuesto es una transferencia al Fisco (no se pierde).</li>
          <li><b>Externalidad negativa ($200/pax):</b> el ruido y riesgo son un costo real para los vecinos aunque la empresa no los pague; <b>por eso se SUMAN al costo privado</b>: Cmg<sub>S</sub> = Cmg<sub>P</sub> + $200 ($1.700 sin proyecto → $700 con proyecto).</li>
          <li><b>¿Por qué en la letra (c) NO usamos el flujo incremental?</b> En (b) comparamos <i>Con vs. Sin proyecto</i> para el dueño actual (el Estado); <b>en cambio</b>, en (c) un privado entra a una licitación desde cero: si no gana obtiene $0, así que evalúa <b>todo el flujo BN<sub>1</sub></b> por 10 años al 16%.</li>
        </ul>
      </div>

      <div id="g03-cuad-ej1" class="g03-cuad"></div>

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
      <div id="g03-e1-fstrip" class="fstrip-grid"></div>
      <div class="g03-grid2">
        <div class="g03-box">
          <div class="g03-box-tit">Gráfico Mercado Aeropuerto: Tarifa ($5.000 → $3.500), Impuesto ($500) y CmgS</div>
          <svg id="svg-g03-ej1" viewBox="0 0 500 300"></svg>
        </div>
        <div class="g03-box">
          <div class="g03-box-tit">Conciliación Exacta: Enfoque Eficiencia vs. Enfoque Agencia (Anual)</div>
          <div id="g03-e1-tbl"></div>
          <div id="g03-e1-lic-box" class="g03-alert"></div>
        </div>
      </div>
    </div>

    <div id="g03-sub-ej2" class="g03-sub">
      <details class="g03-enun" open>
        <summary>
          <span>Planteamiento Completo y Datos Clave — Ejercicio 2: Construcción de Puente vs. Barcaza</span>
          <span class="enun-badge">Sin necesidad de abrir la guía PDF</span>
        </summary>
        <div class="g03-enun-body">
          Hoy una barcaza privada cruza el río cobrando <b>$2.000/pasaje</b> con <b>100.000 pasajes/año</b> y costo operativo de <b>$1.000/pasaje</b> (IVA 19% incluido, sin recuperar IVA): MOC 8%, MOSC 10%, MONC 5%, Combustibles 35%, Rep. importados 12%, Rep. nacionales 15%, Depreciación 5%, Intereses 3%, Gastos varios 7%. Los insumos importados incluyen <b>arancel de 11%</b>. Las embarcaciones tienen uso alternativo: avalúo comercial <b>$40M</b> y costo de oportunidad <b>+25% ($50M)</b>. El MOP proyecta un puente que baja el costo del cruce a <b>$100/persona</b>, subiendo la demanda a <b>250.000 pax/año</b>. Costo puente: <b>$2.000M</b> (c/impuestos): MOC 7%, MOSC 9%, MONC 17%, Combustibles 5%, Rep. imp. 20%, Rep. nac. 15%, Dep. 10%, Int. 5%, G. varios 12%. Vida útil puente <b>50 años</b> (mantención despreciable), barcaza <b>30 años</b>. Factores sociales: Divisa <b>+6% (1,06)</b>, MOSC <b>−20% (0,80)</b>, MONC <b>−30% (0,70)</b>, TSD <b>12%</b>.
          <div class="g03-chips">
            <span class="g03-chip">Q0=100k ($2.000) → Q1=250k ($100)</span>
            <span class="g03-chip">InvP=$2.000M | C_barcaza=$1.000/u</span>
            <span class="g03-chip">IVA 19% | Arancel 11% | Divisa 1,06</span>
            <span class="g03-chip">MOSC 0,80 | MONC 0,70 | Emb +$50M</span>
            <span class="g03-chip">r_soc = 12% | 50 años (barcaza 30a)</span>
            <span class="g03-chip gc-ask">Piden: Determinar si conviene construir el puente para el país (VANS)</span>
          </div>
        </div>
      </details>

      <div class="g03-teoria">
        <div class="g03-teoria-tit">Fuerza Teórica — Las 4 reglas que no puedes olvidar en este tipo de tabla</div>
        <ul>
          <li><b>Depreciación e Intereses = $0 en evaluación social:</b> la depreciación no es flujo de dinero (el activo ya se descontó al invertir) y los intereses son una transferencia financiera dentro del país.</li>
          <li><b>Limpieza en cascada de bienes importados:</b> primero quitas IVA (÷ 1,19), luego quitas arancel (÷ 1,11) y finalmente multiplicas por la prima de divisa (× 1,06) ⇒ <b>Factor = 1,06 / (1,19 × 1,11) = 0,8025</b>. Para nacionales afectos solo quitas IVA (÷ 1,19 = 0,8403).</li>
          <li><b>Activos liberados (barcazas):</b> al dejar de operar la barcaza, sus naves quedan libres para otro uso en el país; su valor social (<b>$40M × 1,25 = +$50M</b>) entra sumando en t = 0.</li>
          <li><b>Impuesto a la renta (45% del empresario):</b> es un dato distractor para evaluación social pura (es transferencia al Fisco), no se resta en el VANS.</li>
        </ul>
      </div>

      <div id="g03-cuad-ej2" class="g03-cuad"></div>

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
      <div id="g03-e2-fstrip" class="fstrip-grid"></div>
      <div id="g03-e2-tbl" class="g03-box"></div>
    </div>

    <div id="g03-sub-ej3" class="g03-sub">
      <details class="g03-enun" open>
        <summary>
          <span>Planteamiento Completo y Datos Clave — Ejercicio 3: Proyecto en Economía Abierta (5 años)</span>
          <span class="enun-badge">Sin necesidad de abrir la guía PDF</span>
        </summary>
        <div class="g03-enun-body">
          Evalúe privada y socialmente a <b>5 años</b>: <b>Ingresos anuales:</b> Aumento de Exportaciones <b>$50M</b>, Sustitución de Importaciones <b>$50M</b>, Incremento del consumo interno <b>$50M</b>. <b>Costos anuales:</b> Insumos nacionales susceptibles de exportación <b>$50M</b> e Insumos nacionales no exportables <b>$50M</b>. <b>Inversión inicial:</b> Bienes nacionales <b>$20M</b> y Bienes internacionales <b>US$100.000</b>. Tipo de cambio oficial <b>$500/US$</b>, precio social de la divisa <b>$550/US$</b>, tasa de descuento <b>6%</b> (privada y social), Precio CIF = Precio FOB. Al aumentar el consumo interno, el producto se vende a <b>US$8</b> mientras el precio al mercado externo es <b>US$10</b>.
          <div class="g03-chips">
            <span class="g03-chip">n = 5 años | r = 6% (priv y soc)</span>
            <span class="g03-chip">TC = $500 | TC* = $550 ⇒ FCSD = 1,10</span>
            <span class="g03-chip">Inv: $20M nac + US$100k int</span>
            <span class="g03-chip">Ing: $50M Exp + $50M Sust + $50M Cons</span>
            <span class="g03-chip">Cos: $50M transable + $50M no transable</span>
            <span class="g03-chip gc-ask">Piden: VAN Privado y VANS (5 años)</span>
          </div>
        </div>
      </details>

      <div class="g03-teoria">
        <div class="g03-teoria-tit">Fuerza Teórica — Regla de Oro de Bienes Transables vs. No Transables</div>
        <ul>
          <li><b>¿Cuándo multiplico por FCSD (550 / 500 = 1,10)?</b> Siempre que el ítem <b>genere, ahorre o gaste divisas</b> (o desvíe bienes exportables): Exportaciones, Sustitución de Importaciones, Insumos susceptibles de exportación e Inversión internacional.</li>
          <li><b>¿Qué queda intacto (sin × 1,10)?</b> Los bienes nacionales no transables ($20M de inversión y $50M de insumos no exportables), porque no tocan la balanza de divisas.</li>
          <li><b>La sutileza del "Incremento del consumo interno ($50M)":</b> como el precio cae de US$10 (externo) a US$8 (interno), las unidades vendidas internamente son $50M / (8 × 500) = <b>12.500 u</b>. Por regla del trapecio (Fontaine), la disposición a pagar media es <b>(10 + 8)/2 = US$9</b> (dando $56,25M a TC $500, o $61,875M si además se valora a TC* $550).</li>
        </ul>
      </div>

      <div id="g03-cuad-ej3" class="g03-cuad"></div>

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
      <div id="g03-e3-fstrip" class="fstrip-grid"></div>
      <div id="g03-e3-tbl" class="g03-box"></div>
    </div>

    <div id="g03-sub-ej2b" class="g03-sub">
      <details class="g03-enun" open>
        <summary>
          <span>Planteamiento Completo y Datos Clave — Ejercicio 2-bis: Exportadora de Muebles (Zona del Carbón)</span>
          <span class="enun-badge">Ejercicio estrella de Fontaine (Subsidio + Agencia)</span>
        </summary>
        <div class="g03-enun-body">
          Primera empresa exportadora de muebles en la zona del carbón: capacidad <b>4.000 u/año</b> a precio FOB fijo <b>US$600/u</b> (IVA no relevante). <b>Inversiones:</b> terreno <b>US$100k</b>, oficinas/talleres (materiales US$300k + MONC US$200k + MOC US$80k = <b>US$580k</b>) y maquinaria importada <b>US$500k</b> (incluye <b>arancel 10%</b>). Activos fijos se deprecian en <b>20 años</b> lineal; vida útil <b>infinita</b>. <b>CV/u:</b> Madera <b>US$192</b> (1,2 m³ × US$160), MONC <b>US$50</b>, MOSC <b>US$130</b>, Mat. nacionales <b>US$50</b>. <b>CF:</b> <b>US$250k/año</b> (solo 80% es costo social). <b>Mercado de madera aserrada:</b> el proyecto demanda <b>4.800 m³/año</b>; el mercado pasa de <b>50.000 m³ a US$150</b> a <b>53.000 m³ a US$160</b>, existiendo un <b>subsidio a productores de US$30/m³</b>. Tasa <b>12%</b>, FC MONC <b>0,5</b>, FC MOSC <b>0,7</b>, FCSD <b>1,06</b>, impuesto renta <b>15%</b>.
          <div class="g03-chips">
            <span class="g03-chip">Q=4.000 u × US$600 FOB = US$2,4M</span>
            <span class="g03-chip">InvP=US$1.180k (Dep 20a = US$54k/a)</span>
            <span class="g03-chip">Madera: 4.800 m³ | 50k→53k | Sub US$30</span>
            <span class="g03-chip">MONC 0,5 | MOSC 0,7 | Div 1,06 | t=15%</span>
            <span class="g03-chip">r = 12% (infinito)</span>
            <span class="g03-chip gc-ask">Piden: a) Gráficos · b) VAN Privado y VANS · c) Ganadores y Perdedores exacto · d) Efectos indirectos</span>
          </div>
        </div>
      </details>

      <div class="g03-teoria">
        <div class="g03-teoria-tit">Fuerza Teórica — ¿Por qué el subsidio encarece socialmente la madera?</div>
        <ul>
          <li><b>Separa de dónde salen los 4.800 m³ de madera:</b> la producción total solo subió en <b>+3.000 m³</b> (de 50k a 53k); por lo tanto, los <b>1.800 m³ faltantes</b> salen de otros compradores que dejaron de comprar madera (bajan de 50k a 48,2k).</li>
          <li><b>Dos precios distintos por culpa del subsidio (US$30):</b> los otros consumidores valoran sus 1.800 m³ al precio que ellos pagan (<b>P<sub>c</sub>: US$150 → 160</b>, promedio US$155). Pero producir los 3.000 m³ nuevos cuesta lo que recibe el productor (<b>P<sub>p</sub> = P<sub>c</sub> + $30 = US$180 → 190</b>, promedio US$185). Por eso el costo social real (<b>US$834k</b>) es <b>US$66k más caro</b> que el gasto privado (US$768k).</li>
          <li><b>Truco del Enfoque Agencia (c):</b> el país es la suma de 5 bolsillos: <i>Inversionista + Trabajadores + Productores de madera + Otros consumidores de madera + Fisco/Divisas</i>. Si tus cuentas están bien, la suma da <b>al centavo el mismo VANS</b> que Eficiencia.</li>
        </ul>
      </div>

      <div id="g03-cuad-ej2b" class="g03-cuad"></div>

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
      <div id="g03-e2b-fstrip" class="fstrip-grid"></div>
      <div class="g03-grid2">
        <div class="g03-box">
          <div class="g03-box-tit">Gráfico Mercado Madera Aserrada con Subsidio (CS = Producción + Menor Consumo)</div>
          <svg id="svg-g03-madera" viewBox="0 0 500 300"></svg>
        </div>
        <div class="g03-box">
          <div class="g03-box-tit">Comprobación Exacta (c): Ganadores y Perdedores (Valor Presente)</div>
          <div id="g03-e2b-tbl"></div>
        </div>
      </div>
    </div>

    <div id="g03-sub-ej4" class="g03-sub">
      <details class="g03-enun" open>
        <summary>
          <span>Planteamiento Completo y Datos Clave — Ejercicio 4: Pequeños Artesanos Exportadores (5 años)</span>
          <span class="enun-badge">Sin necesidad de abrir la guía PDF</span>
        </summary>
        <div class="g03-enun-body">
          Artesanos producen <b>120.000 u/año</b> a <b>$580/u</b>. Exportan <b>80.000 u el Año 1</b> y suben <b>+10.000 u/año</b> (hasta 120k el Año 5); la diferencia se vende en el mercado interno, donde el precio baja de <b>$600 a $580</b>. <b>CF/u:</b> MOC $5, MONC $5, G. varios $5. <b>CV/u:</b> MP importada $100, MP nacional $100, MOC $30, MONC $120. La mayor demanda hace subir el precio de la MP nacional en <b>+$10</b> (producción 500k → 740k). <b>Inversión $10M:</b> 40% equipos importados, 20% capital de trabajo, 20% equipos nacionales, 20% MONC (depreciación lineal 5 años). Externalidad positiva MIDEPLAN: <b>+$1.000.000/año</b>. Tipo de cambio oficial $100, social <b>+10% (FCSD = 1,10)</b>, FC MONC <b>0,7</b>. Crédito bancario al <b>10%</b> amortizado en 5 años. Tasa social <b>12%</b>. Valores netos.
          <div class="g03-chips">
            <span class="g03-chip">Q=120k/año (Exp 80k→120k | Nac 40k→0)</span>
            <span class="g03-chip">Inv=$10M (40%Imp, 20%CT, 20%Nac, 20%MONC)</span>
            <span class="g03-chip">FCSD=1,10 | MONC=0,7 | Ext=+$1M/año</span>
            <span class="g03-chip">MP Nac sube +$10 (sin distorsión)</span>
            <span class="g03-chip">r_soc = 12% (crédito 10% NO entra)</span>
            <span class="g03-chip gc-ask">Piden: Determinar el VANS (5 años)</span>
          </div>
        </div>
      </details>

      <div class="g03-teoria">
        <div class="g03-teoria-tit">Fuerza Teórica — 3 trampas puestas a propósito en este enunciado</div>
        <ul>
          <li><b>Trampa 1 (Crédito al 10% y depreciación 5 años):</b> en el VANS <b>NO entran</b> ni los intereses, ni la amortización del préstamo, ni la depreciación, ni la tasa del 10%. Solo descuentas el flujo social puro al <b>12%</b>.</li>
          <li><b>Trampa 2 (MP nacional sin distorsión):</b> aunque el precio sube +$10 y la producción sube de 500k a 740k, como <b>no hay impuesto ni subsidio</b> en ese mercado, la oferta y la demanda coinciden y todo el costo social unitario es simplemente el precio promedio <b>(P<sub>0</sub> + P<sub>1</sub>) / 2</b> ($105 si parte en $100, o $95 si $100 ya incluye el alza).</li>
          <li><b>Trampa 3 (Externalidad positiva + Capital de Trabajo):</b> el efecto demostración que MIDEPLAN valora en <b>+$1.000.000/año</b> se suma directo cada año, y los <b>$2.000.000</b> de Capital de Trabajo invertidos en t=0 se recuperan íntegros en el Año 5.</li>
        </ul>
      </div>

      <div id="g03-cuad-ej4" class="g03-cuad"></div>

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
      <div id="g03-e4-fstrip" class="fstrip-grid"></div>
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

    renderCuaderno("ej1", "Ejercicio 1 (Aeropuerto)", [
      { tit: "Calcula Q1 con elasticidad", desc: "La tarifa cae 30% ((3.500 − 5.000)/5.000 = −0,30). Multiplica por ε = −1,43 y súmalo a Q0 = 70.000 (verifica que no pase de 120.000).", eq: `dQ = 70.000 × (-1,43) × (-0,30) = +${fmtInt(dQ)}`, res: `Q1 = ${fmtInt(Q1)} pax` },
      { tit: "Anota tu tabla de precios y costos", desc: "Resta el impuesto ($500) a Pc para sacar Pp, y suma la externalidad ($" + ext + ") a CmgP para sacar CmgS.", eq: `Sin proy: Pc=$5.000, Pp=$4.500, CmgP=$1.500, CmgS=$${fmtInt(CmgS0)} | Con proy: Pc=$3.500, Pp=$3.000, CmgP=$500, CmgS=$${fmtInt(CmgS1)}`, res: "Tabla lista" },
      { tit: "Evalúa VAN Privado (incremental)", desc: "Saca BN sin proyecto (BN0), BN con proyecto (BN1), resta para tener ΔBN y divide por r = " + fmtDec(rSoc*100,1) + "% (perpetuidad).", eq: `BN0=${fClp(BN0)} | BN1=${fClp(BN1)} | ΔBN=${fClp(dBN)} | VAN = -1.000M + ΔBN / ${fmtDec(rSoc,3)}`, res: `VANp = ${fClp(VANp)}` },
      { tit: "Evalúa VANS Social (Eficiencia)", desc: "Suma el trapecio AD + el ahorro de costos en los 70k viajes antiguos, y resta el costo social de los nuevos viajes y el alza de CF ($20M).", eq: `BNS = ${fClp(AD)} + ${fClp(ahorQ0)} - ${fClp(cosDQ)} - $20M = ${fClp(BNS)} | VANS = -800M + BNS / ${fmtDec(rSoc,3)}`, res: `VANS = ${(VANS>=0?"+":"")+fClp(VANS)}` },
      { tit: "Resuelve la licitación (c)", desc: "El concesionario nuevo recibe todo BN1 por 10 años al " + fmtDec(rLic*100,1) + "% y debe invertir $1.000M. Calcula el factor de anualidad FA.", eq: `FA(${fmtDec(rLic*100,1)}%, 10) = ${fmtDec(fa10,4)} | Pago = -1.000M + ${fClp(BN1)} × ${fmtDec(fa10,4)}`, res: maxPago < 0 ? `Paga $0 (pide subsidio ${fClp(-maxPago)})` : `Máx. ${fClp(maxPago)}` }
    ]);

    renderFormulaStrip("g03-e1-fstrip", [
      { step: "PASO 1", lbl: "Nuevo Flujo (Elasticidad)", col: "#1D4ED8", eq: `ΔQ = Q<sub>0</sub> · ε · (ΔP / P<sub>0</sub>)`, sub: `70.000 × (−1,43) × (−0,30) = +${fmtInt(dQ)} ⇒ Q<sub>1</sub> = ${fmtInt(Q1)}`, plain: `Precios clave: P<sub>c</sub> baja $5.000→$3.500; P<sub>p</sub> baja $4.500→$3.000; Cmg<sub>S</sub> baja $${fmtInt(CmgS0)}→$${fmtInt(CmgS1)}.` },
      { step: "PASO 2", lbl: "VANS Perpetuo (Eficiencia)", col: "#059669", eq: `VANS = −I<sub>S</sub> + BNS / r`, sub: `−$800M + ${fClp(BNS)} / ${fmtDec(rSoc*100,1)}% = ${rChip((VANS>=0?"+":"")+fClp(VANS), VANS < 0)}`, plain: `Verifica idéntico por Agencia: ΔEC + ΔOperador + ΔFisco + ΔVecinos = ${fClp(dEC+dBN+dFisco+dExt)}.` },
      { step: "PASO 3", lbl: "Licitación 10 años (Privado)", col: "#7C3AED", eq: `Pago<sub>máx</sub> = −I<sub>P</sub> + BN<sub>1</sub> · FA(r<sub>L</sub>, 10)`, sub: `−$1.000M + ${fClp(BN1)} × ${fmtDec(fa10,4)} = ${rChip(fClp(maxPago), maxPago < 0)}`, plain: `Un concesionario nuevo evalúa todo BN<sub>1</sub> (no el incremental), porque si no gana la licitación obtiene $0.` }
    ]);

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
      const M = { l: 55, r: 22, t: 22, b: 40 }, W = 500, H = 300;
      const sx = q => M.l + (q / 125000) * (W - M.l - M.r);
      const sy = p => H - M.b - (p / 6200) * (H - M.t - M.b);
      drawAxesPizarra(svg, M.l, M.t, W - M.r, H - M.b, "Tarifa / Costo ($)", "Pasajeros / año");

      el("rect", { x: sx(0), y: sy(CmgS0), width: sx(Q0) - sx(0), height: sy(CmgS1) - sy(CmgS0), fill: "rgba(5,150,105,0.22)", stroke: "#059669" }, svg);
      el("polygon", { points: `${sx(Q0)},${sy(CmgS1)} ${sx(Q1)},${sy(CmgS1)} ${sx(Q1)},${sy(Pc1)} ${sx(Q0)},${sy(Pc0)}`, fill: "rgba(29,78,216,0.20)", stroke: "#1D4ED8" }, svg);
      const mPend = (Pc0 - Pc1) / (Q1 - Q0);
      const pInt = Pc0 + mPend * Q0;
      el("line", { x1: sx(20000), y1: sy(Math.min(6100, pInt - mPend * 20000)), x2: sx(120000), y2: sy(Math.max(0, pInt - mPend * 120000)), stroke: "#0F172A", "stroke-width": "2.4" }, svg);
      el("line", { x1: M.l, y1: sy(CmgS0), x2: sx(Q0), y2: sy(CmgS0), stroke: "#DC2626", "stroke-width": "2" }, svg);
      el("line", { x1: M.l, y1: sy(CmgS1), x2: sx(120000), y2: sy(CmgS1), stroke: "#059669", "stroke-width": "2" }, svg);
      el("line", { x1: sx(Q0), y1: sy(Pc0), x2: sx(Q0), y2: H - M.b, stroke: "#64748B", "stroke-dasharray": "4,3" }, svg);
      el("line", { x1: sx(Q1), y1: sy(Pc1), x2: sx(Q1), y2: H - M.b, stroke: "#1D4ED8", "stroke-dasharray": "4,3" }, svg);
      drawPill(svg, sx(Q0 * 0.5), sy((CmgS0 + CmgS1) / 2), "Ahorro Q0", "#059669", "#ECFDF5", "middle", "9.5");
      drawPill(svg, sx((Q0 + Q1) / 2), sy(2600), "AD − Costo ΔQ", "#1D4ED8", "#EFF6FF", "middle", "9.5");
      const t1 = el("text", { x: sx(Q0), y: H - M.b + 15, fill: "#334155", "font-size": "9.5", "font-weight": "800", "text-anchor": "middle" }, svg); t1.textContent = "70k";
      const t2 = el("text", { x: sx(Q1), y: H - M.b + 15, fill: "#1D4ED8", "font-size": "9.5", "font-weight": "800", "text-anchor": "middle" }, svg); t2.textContent = fmtInt(Q1/1000) + "k";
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

    renderCuaderno("ej2", "Ejercicio 2 (Puente vs. Barcaza)", [
      { tit: "Saca tus 2 factores base", desc: "Anota en una esquina del cuaderno los factores que se repiten en ambas tablas (Depreciación e Intereses = 0).", eq: "F_imp = 1,06 / (1,19 × 1,11) = 0,8025 | F_nac = 1 / 1,19 = 0,8403 | MOC=1 | MOSC=0,8 | MONC=0,7", res: "Factores listos" },
      { tit: "Corrige la Inversión del Puente ($2.000M)", desc: "Multiplica cada porcentaje por $2.000M y por su factor social (7% MOC, 9% MOSC, 17% MONC, 25% Imp, 27% Nac).", eq: "Is = 140M + 144M + 238M + 401,24M + 453,78M", res: `Is = ${fClp(invS)}` },
      { tit: "Corrige el Costo Marginal de la Barcaza ($1.000/u)", desc: "Misma receta sobre $1.000: 8% MOC, 10% MOSC, 5% MONC, 47% Imp (Comb 35 + Rep 12), 22% Nac (Rep 15 + Var 7).", eq: "CmgS = 80 + 80 + 35 + 377,17 + 184,87", res: `CmgS = ${fClp(cmgS,2)}/pax` },
      { tit: "Calcula Beneficio Anual (LR + AD) y rescate barcazas", desc: "Ahorras CmgS en los 100k viajes antiguos (LR) y ganas el trapecio de 150k viajes nuevos (AD). Suma +$50M de barcazas en t=0.", eq: `VSP = ${fClp(LR)} + ${fClp(AD)} = ${fClp(VSP)}${esPeaje ? "" : " | BNS = VSP − $25M"}`, res: `BNS = ${fClp(BNS)}/año` },
      { tit: "Trae a Valor Presente y saca el VANS", desc: `Usa FA(${fmtDec(r*100,1)}%, ${g03H2} años) = ${fmtDec(fa,4)}, resta la inversión y suma las embarcaciones liberadas.`, eq: `VANS = -${fClp(invS)} + ${fClp(emb)} + ${fClp(BNS)} × ${fmtDec(fa,4)}`, res: `VANS = ${(VANS>=0?"+":"")+fClp(VANS)}` }
    ]);

    renderFormulaStrip("g03-e2-fstrip", [
      { step: "PASO 1", lbl: "Factores Sociales", col: "#1D4ED8", eq: `F<sub>imp</sub> = 1,06 / (1,19·1,11) = 0,8025`, sub: `F<sub>nac</sub> = 1/1,19 = 0,8403 · MOC 1,0 · MOSC 0,8 · MONC 0,7 · Dep/Int = 0`, plain: `Las embarcaciones liberadas aportan +$40M × 1,25 = +$50.000.000 en t=0.` },
      { step: "PASO 2", lbl: "VANS Finito", col: "#059669", eq: `VANS = −I<sub>S</sub> + Emb + BNS · FA(r, n)`, sub: `−${fClp(invS)} + ${fClp(emb)} + ${fClp(BNS)} × ${fmtDec(fa,4)} = ${rChip((VANS>=0?"+":"")+fClp(VANS), VANS < 0)}`, plain: `Nota: en tu cuaderno anotaste 6%; en la guía PDF oficial la tasa social es 12% y vida útil 50 años.` }
    ]);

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

    renderCuaderno("ej3", "Ejercicio 3 (Economía Abierta 5 años)", [
      { tit: "Calcula FCSD y Factor de Anualidad (5 años)", desc: "Divide el tipo de cambio social por el privado y saca el FA para 5 años al " + fmtDec(r*100,1) + "%.", eq: `FCSD = ${tcs} / ${tcp} = ${fmtDec(fcsd,4)} | FA = [1 − (1+${fmtDec(r,3)})^(-5)] / ${fmtDec(r,3)}`, res: `FA = ${fmtDec(fa,6)}` },
      { tit: "Haz primero la columna Privada (fácil)", desc: "Pasa los US$100.000 de inversión a pesos con TC=$" + tcp + ", suma ingresos ($150M) y resta costos ($100M).", eq: `InvP = $20M + 100k×${tcp} = ${fClp(invP)} | BN = $50M | VANp = -${fClp(invP)} + $50M × ${fmtDec(fa,4)}`, res: `VANp = ${fClp(vanP)}` },
      { tit: "Corrige inversión y costos sociales", desc: "Solo los bienes internacionales y los insumos exportables llevan × FCSD; los no transables quedan igual.", eq: `InvS = $20M + 100k×${tcs} = ${fClp(invS)} | CosS = $50M×${fmtDec(fcsd,2)} + $50M = ${fClp(cosS)}`, res: `InvS=${fClp(invS)} · CosS=${fClp(cosS)}` },
      { tit: "Calcula Ingresos Sociales (y revisa consumo interno)", desc: "Exp + Sust = $100M × " + fmtDec(fcsd,2) + " = " + fClp(expSust) + ". Para el consumo interno ($50M a US$8 = " + fmtInt(qCons) + " u), el precio promedio entre US$10 y US$8 es US$9.", eq: `Var B (US$9×$${tcp}): Ing=${fClp(expSust+cB)}, BN=${fClp(expSust+cB-cosS)} | Var C (US$9×$${tcs}): BN=${fClp(expSust+cC-cosS)}`, res: `VANS B = ${fClp(vB)}` }
    ]);

    renderFormulaStrip("g03-e3-fstrip", [
      { step: "PASO 1", lbl: "Factor Divisa y Anualidad", col: "#1D4ED8", eq: `FCSD = TC* / TC &nbsp;|&nbsp; FA = [1 − (1+r)<sup>−5</sup>] / r`, sub: `FCSD = ${tcs}/${tcp} = ${fmtDec(fcsd,4)} · FA = ${fmtDec(fa,6)}`, plain: `Bienes no transables ($20M inv. y $50M costos) quedan iguales sin multiplicar por FCSD.` },
      { step: "PASO 2", lbl: "Consumo Interno (US$10 → US$8)", col: "#059669", eq: `P<sub>prom</sub> = (10 + 8)/2 = US$9`, sub: `Q = $50M / (8·${tcp}) = ${fmtInt(qCons)} u · VSP<sub>cons</sub> = ${fClp(cB)} (TC) ó ${fClp(cC)} (TC*)`, plain: `Revisa las 3 variantes en la tabla inferior según el criterio exacto que cierre la profesora.` }
    ]);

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

    renderCuaderno("ej2b", "Ejercicio 2-bis (Muebles Zona del Carbón)", [
      { tit: "Calcula el VAN Privado (con escudo fiscal de depreciación 20a)", desc: "Inv = US$1.180k; Ing = US$2.400k; CT = US$1.938k ⇒ EBITDA = US$462k. Dep = (580k+500k)/20 = US$54k/a (escudo 15% = US$8.100/a por 20 años).", eq: `VANp = -1.180.000 + (462.000×0,85)/${fmtDec(r,3)} + 8.100×${fmtDec(fa20,4)}`, res: `VANp = +${fUsd(vanP,2)}` },
      { tit: "Corrige la Inversión Social", desc: "Limpia arancel 10% en maquinaria y aplica FCSD " + fmtDec(fcsd,2) + "; en oficinas aplica FC MONC 0,5.", eq: `InvS = 100k + 300k + (200k×0,5) + 80k + (500k/1,10)×${fmtDec(fcsd,2)}`, res: `InvS = ${fUsd(invS,2)}` },
      { tit: "Resuelve el mercado de la Madera (4.800 m³) con subsidio", desc: "Nueva oferta = +3.000 m³ valorados a Pp promedio (" + (Pp0+Pp1)/2 + "); menor consumo otros = 1.800 m³ valorados a Pc promedio (155).", eq: `CS_mad = 3.000×${(Pp0+Pp1)/2} + 1.800×155 = ${fUsd(csMadProd,0)} + ${fUsd(csMadCons,0)}`, res: `CS_mad = ${fUsd(csMad,0)}/año` },
      { tit: "Saca VSP, Costo Social Total y VANS perpetuo", desc: "VSP = 2.400k × " + fmtDec(fcsd,2) + " = " + fUsd(vsp,0) + ". CT_S = CS_mad + 100k(MONC) + 364k(MOSC) + 200k(Mat) + 200k(CF 80%).", eq: `BNS = ${fUsd(vsp,0)} - ${fUsd(ctS,0)} = ${fUsd(bns,0)} | VANS = -${fUsd(invS,2)} + BNS/${fmtDec(r,3)}`, res: `VANS = +${fUsd(vans,2)}` },
      { tit: "Cuadra Ganadores y Perdedores (c)", desc: "Suma los 5 actores en Valor Presente (tabla inferior derecha) y comprueba que coincide al centavo con el VANS.", eq: `Priv + Trab + Prod.Mad + Cons.Mad + Fisco/Div`, res: `Suma = +${fUsd(vans,2)} (Exacto)` }
    ]);

    renderFormulaStrip("g03-e2b-fstrip", [
      { step: "PASO 1", lbl: "Costo Social Madera (Con Subsidio)", col: "#DC2626", eq: `CS<sub>mad</sub> = ΔQ<sub>O</sub>·P̄<sub>p</sub> + ΔQ<sub>D</sub>·P̄<sub>c</sub>`, sub: `3.000·(${(Pp0+Pp1)/2}) + 1.800·(155) = ${fUsd(csMadProd,0)} + ${fUsd(csMadCons,0)} = ${rChip(fUsd(csMad,0))}`, plain: `Por culpa del subsidio de US$${sub}/m³, la madera cuesta socialmente ${fUsd(csMad-768000,0)} más que lo que paga la empresa ($768k).` },
      { step: "PASO 2", lbl: "VANS Perpetuo (Eficiencia)", col: "#059669", eq: `VANS = −I<sub>S</sub> + (VSP − CT<sub>S</sub>) / r`, sub: `−${fUsd(invS,2)} + ${fUsd(bns,0)} / ${fmtDec(r*100,1)}% = ${rChip(fUsd(vans,2))}`, plain: `Inversión social limpia arancel 10% de maquinaria y aplica FCSD ${fmtDec(fcsd,2)} y MONC 0,5.` }
    ]);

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
      const M = { l: 52, r: 22, t: 22, b: 40 }, W = 500, H = 300;
      const sx = q => M.l + ((q - 45000) / 10500) * (W - M.l - M.r);
      const sy = p => H - M.b - ((p - 120) / 115) * (H - M.t - M.b);
      drawAxesPizarra(svg, M.l, M.t, W - M.r, H - M.b, "Precio US$/m³", "Madera (m³/año)");

      el("polygon", { points: `${sx(48200)},${H-M.b} ${sx(50000)},${H-M.b} ${sx(50000)},${sy(150)} ${sx(48200)},${sy(160)}`, fill: "rgba(29,78,216,0.22)", stroke: "#1D4ED8" }, svg);
      el("polygon", { points: `${sx(50000)},${H-M.b} ${sx(53000)},${H-M.b} ${sx(53000)},${sy(Pp1)} ${sx(50000)},${sy(Pp0)}`, fill: "rgba(220,38,38,0.22)", stroke: "#DC2626" }, svg);
      el("line", { x1: sx(47000), y1: sy(Pp0 - 10), x2: sx(54500), y2: sy(Pp1 + 5), stroke: "#DC2626", "stroke-width": "2.3" }, svg);
      el("line", { x1: sx(46500), y1: sy(169.4), x2: sx(52000), y2: sy(138.9), stroke: "#1D4ED8", "stroke-width": "2.2" }, svg);
      el("line", { x1: sx(51300), y1: sy(169.4), x2: sx(54800), y2: sy(150), stroke: "#1D4ED8", "stroke-width": "2.2", "stroke-dasharray": "5,3" }, svg);
      drawPill(svg, sx(49100), sy(137), "Cons $279k", "#1D4ED8", "#EFF6FF", "middle", "9.2");
      drawPill(svg, sx(51500), sy(158), "Prod " + fUsd(csMadProd/1000,0) + "k", "#DC2626", "#FEF2F2", "middle", "9.2");
      drawPill(svg, sx(53000), sy(Pp1) - 12, "Pp1=$" + Pp1, "#DC2626", "#FFFFFF", "middle", "9.0");
      [[48200,"48,2k"],[50000,"50k"],[53000,"53k"]].forEach(([qv, lb]) => {
        const tx = el("text", { x: sx(qv), y: H - M.b + 15, fill: "#334155", "font-size": "9.3", "font-weight": "800", "text-anchor": "middle" }, svg);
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

    renderCuaderno("ej4", "Ejercicio 4 (Artesanos Exportadores 5 años)", [
      { tit: "Calcula la Inversión Social (t=0)", desc: "De los $10M: 40% equipos importados (×1,10), 20% CT (×1), 20% equipos nac. (×1), 20% MONC (×0,7). Ignora el crédito al 10%.", eq: "InvS = 4M×1,10 + 2M + 2M + 2M×0,7 = 4,4M + 2M + 2M + 1,4M", res: "InvS = $9.800.000" },
      { tit: "Saca Costos Sociales Fijos y Variables anuales (120.000 u)", desc: "CF = 120k × (5 + 5×0,7 + 5) = $1,62M. CV/u = 100×1,10 (MP imp) + " + g03Mp4 + " (MP nac Pprom) + 30 (MOC) + 120×0,7 (MONC).", eq: `CT_S = $1.620.000 + 120.000 × ${224 + g03Mp4}`, res: `CT_S = ${fClp(ctS)}/año` },
      { tit: "Calcula el precio social de venta (exportación vs. nacional)", desc: "Exportado: $580 × 1,10 = $638/u. Mercado interno (baja de $600 a $580): promedio = $590/u.", eq: "VSP_t = Q_exp × $638 + Q_nac × $590 (Año 1: 80k/40k → Año 5: 120k/0)", res: "Año 1: $74.640.000 → Año 5: $76.560.000" },
      { tit: "Arma la tabla de 5 años y descuenta al 12%", desc: "Cada año: Flujo = VSP_t + $1.000.000 (externalidad MIDEPLAN) − CT_S" + (recCt ? " (+$2.000.000 recuperación CT en Año 5)." : "."), eq: `VANS = -$9.800.000 + ∑ Flujo_t / (1,12)^t`, res: `VANS = +${fClp(vans)}` }
    ]);

    renderFormulaStrip("g03-e4-fstrip", [
      { step: "PASO 1", lbl: "Valor Social Unitario Ventas", col: "#1D4ED8", eq: `P*<sub>exp</sub> = 580·1,10 = $638 &nbsp;|&nbsp; P*<sub>nac</sub> = (600+580)/2 = $590`, sub: `Externalidad positiva MIDEPLAN: +$1.000.000/año`, plain: `Como la MP nacional no tiene distorsión, se valora a su precio promedio ($${g03Mp4}/u).` },
      { step: "PASO 2", lbl: "VANS a 5 años (12%)", col: "#059669", eq: `VANS = −9,8M + ∑ Flujo<sub>t</sub> / (1,12)<sup>t</sup>`, sub: `VANS = ${rChip("+"+fClp(vans))}`, plain: `${recCt ? "Incluye recuperación del Capital de Trabajo (+$2.000.000) en el Año 5." : "Sin recuperación de Capital de Trabajo en el Año 5."}` }
    ]);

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
          <span class="g03-badge-prueba">Prueba Mañana · Jue 3 Dic</span>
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
        badge.textContent = "Prueba Mañana: Jue 3 Dic · Guía 5 Ejercicios";
        badge.style.background = "#DC2626";
      }
    }

    if (Array.isArray(LEARN_TOPICS) && !LEARN_TOPICS.some(t => t.id === "t_guia_03dic")) {
      LEARN_TOPICS.push({
        id: "t_guia_03dic",
        tab: "guia_03dic",
        sub: null,
        retoIdx: 12,
        title: "12. [03 Dic · PRUEBA] Guía Completa: Modo Cuaderno + Teoría + 5 Ejercicios y VET",
        s1: "<b>Paso 1 — Planteamiento, Teoría y Gráfico:</b> Lee el planteamiento completo (no necesitas el PDF), revisa el bloque verde de 'Por qué se hace así' e interactúa con el gráfico.",
        s2: "<b>Paso 2 — Modo Cuaderno en Papel:</b> Activa <b>Modo Ciego</b> en la hoja paso a paso para ir resolviendo en papel y haciendo clic en cada resultado solo para comprobar.",
        s3: "<b>Paso 3 — Teoría VET y Autoevaluación:</b> Revisa el bloque teórico y contesta las 4 preguntas rápidas en la pestaña <b>Teoría: VET y Turismo</b>."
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
    return html_out
