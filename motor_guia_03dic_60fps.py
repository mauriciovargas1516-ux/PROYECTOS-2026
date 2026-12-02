# -*- coding: utf-8 -*-
"""
motor_guia_03dic_60fps.py — INTEGRACIÓN NATIVA 60 FPS DE LA GUÍA PRUEBA PROYECTOS (03 DIC 2026)
Se inyecta directamente dentro del ecosistema 60 FPS (Tab 13, Tema 12 en Aprender,
Cronograma FDIC26 y Reto 13 en Practicar) sin bloques sueltos arriba de la app.
"""

CSS_GUIA_03DIC_60FPS = r"""
<style id="css-guia-03dic-60fps">
  .g03-sub { display: none; }
  .g03-sub.active { display: block; }
  .g03-badge-prueba {
    font-size: 10.2px;
    font-weight: 800;
    color: #FFFFFF;
    background: #DC2626;
    padding: 2px 8px;
    border-radius: 10px;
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
  .wrap.mode-aprender.step-1 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-1 #panel-guia_03dic .tutor-box { display: none; }
  .wrap.mode-aprender.step-2 #panel-guia_03dic .g03-grid2,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .mt-box,
  .wrap.mode-aprender.step-2 #panel-guia_03dic .tutor-box { display: none; }
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-grid2,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .sliders-grid,
  .wrap.mode-aprender.step-3 #panel-guia_03dic .g03-toggle-row { display: none; }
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

  const PANEL_GUIA_03DIC_HTML = `
  <div id="panel-guia_03dic" class="panel">
    <div class="sec-title">
      <span>[03 Dic · Guía Prueba] Solucionario Interactivo 60 FPS: 5 Ejercicios + VET y Valor de Opción</span>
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
      <div id="g03-ej1-hilo" class="hilo-box"></div>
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
      <div id="g03-ej2-hilo" class="hilo-box"></div>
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
      <div id="g03-ej3-hilo" class="hilo-box"></div>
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
      <div id="g03-ej2b-hilo" class="hilo-box"></div>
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
      <div id="g03-ej4-hilo" class="hilo-box"></div>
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
        <div class="g03-box-tit">Taxonomía Exacta del Valor Económico Total (VET)</div>
        <table class="cl-tbl">
          <thead><tr><th>Rama del VET</th><th>Categoría</th><th>Qué mide (y ejemplo de prueba)</th></tr></thead>
          <tbody>
            <tr><td><b>Valor de Uso (VU)</b></td><td>Uso Directo (VUD)</td><td style="text-align:left;font-family:inherit;">Consumo o disfrute <b>HOY</b> (madera, agua, pesca, turismo/recreación en parque).</td></tr>
            <tr><td><b>Valor de Uso (VU)</b></td><td>Uso Indirecto (VUI)</td><td style="text-align:left;font-family:inherit;">Funciones ecosistémicas <b>HOY</b> (captura de CO₂, regulación hídrica, polinización).</td></tr>
            <tr class="ra2-highlight-row"><td><b>Valor de Uso (VU)</b></td><td>Valor de Opción (VO)</td><td style="text-align:left;font-family:inherit;"><b>Tercera categoría propia:</b> pagar hoy por mantener abierta la opción de uso potencial <b>FUTURO</b> (tanto directo como indirecto).</td></tr>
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

    document.getElementById("g03-ej1-hilo").innerHTML = `
      <div class="hilo-head"><span class="hilo-title">Hilo Conductor — Aeropuerto (Externalidad + Impuesto + Licitación)</span><span class="hilo-sub">Ejercicio 1 · Guía Prueba 03 Dic</span></div>
      <div class="hilo-steps">
        <div class="hilo-step hs-b"><span class="hilo-conn hc-b">1. Elasticidad</span>Bajar la tarifa 30% ($5.000 → $3.500) con ε = −1,43 sube los viajes en <b>+${fmtInt(dQ)}</b> hasta <b>Q<sub>1</sub> = ${fmtInt(Q1)}</b> (bajo la capacidad 120k).</div>
        <div class="hilo-step hs-g"><span class="hilo-conn hc-g">2. Eficiencia = Agencia</span>Sumando AD (${fClp(AD)}) + Ahorro Q<sub>0</sub> (${fClp(ahorQ0)}) − Costo nuevos (${fClp(cosDQ)}) − ΔCF ($20M) obtenemos <b>BNS = ${fClp(BNS)}/año</b>.</div>
        <div class="hilo-step ${VANS >= 0 ? 'hs-g' : 'hs-r'}"><span class="hilo-conn ${VANS >= 0 ? 'hc-g' : 'hc-r'}">3. Decisión</span><b>VAN Privado = ${fClp(VANp)}</b> (no conviene), pero <b>VANS = ${fClp(VANS)}</b> (sí conviene al país). En licitación 10a al ${fmtDec(rLic*100,1)}%, el privado exige subsidio de <b>${fClp(Math.max(0, -maxPago))}</b>.</div>
      </div>`;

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

    document.getElementById("g03-ej2-hilo").innerHTML = `
      <div class="hilo-head"><span class="hilo-title">Hilo Conductor — Puente vs. Barcaza (Guía Prueba 03 Dic)</span><span class="hilo-sub">Ojo con tasa 12% y rescate de barcazas (+$50M)</span></div>
      <div class="hilo-steps">
        <div class="hilo-step hs-b"><span class="hilo-conn hc-b">1. Corregimos costos</span>Eliminando IVA (19%), arancel (11%), depreciación ($0) e intereses ($0), el puente cuesta <b>${fClp(invS)}</b> y la barcaza <b>${fClp(cmgS,2)}/pax</b>.</div>
        <div class="hilo-step hs-p"><span class="hilo-conn hc-p">2. Liberación + Demanda</span>Ahorro en 100k viajes (LR = ${fClp(LR)}) + 150k viajes nuevos (AD = ${fClp(AD)}) ⇒ <b>BNS = ${fClp(BNS)}/año</b> + rescate embarcaciones (${fClp(emb)}).</div>
        <div class="hilo-step hs-g"><span class="hilo-conn hc-g">3. Resultado (${g03H2} años)</span>Descontando al ${fmtDec(r*100,1)}% (FA = ${fmtDec(fa,4)}), resulta <b>VANS = ${(VANS>=0?"+":"")+fClp(VANS)}</b>: conviene construir el puente.</div>
      </div>`;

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

    document.getElementById("g03-ej3-hilo").innerHTML = `
      <div class="hilo-head"><span class="hilo-title">Hilo Conductor — Economía Abierta (5 años, r = ${fmtDec(r*100,1)}%)</span><span class="hilo-sub">Ejercicio 3 · FCSD = ${fmtDec(fcsd,2)}</span></div>
      <div class="hilo-steps">
        <div class="hilo-step hs-b"><span class="hilo-conn hc-b">1. Todo lo transable × FCSD</span>Exportaciones ($50M), sustitución ($50M), insumos exportables ($50M) e inversión externa (US$100k) se multiplican por <b>${fmtDec(fcsd,2)}</b>.</div>
        <div class="hilo-step hs-p"><span class="hilo-conn hc-p">2. Detalle consumo interno</span>Al venderse a US$8 (vs. US$10 externo), hay <b>${fmtInt(qCons)} unidades</b> cuyo precio medio DAP es <b>US$9</b>.</div>
        <div class="hilo-step hs-g"><span class="hilo-conn hc-g">3. En cualquier variante</span>Tanto en Privado (${fClp(vanP)}) como en Social A/B/C (${fClp(vA)} a ${fClp(vC)}), el proyecto es altamente rentable (<b>VANS &gt; VAN</b>).</div>
      </div>`;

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

    document.getElementById("g03-ej2b-hilo").innerHTML = `
      <div class="hilo-head"><span class="hilo-title">Hilo Conductor — Muebles Zona del Carbón (Subsidio + Agencia Exacta)</span><span class="hilo-sub">Ejercicio 2-bis · Fontaine</span></div>
      <div class="hilo-steps">
        <div class="hilo-step hs-r"><span class="hilo-conn hc-r">1. Trampa de la madera</span>De los 4.800 m³, +3.000 m³ son nueva oferta (valorados a <b>Pp = US$${Pp0}→${Pp1}</b> por el subsidio) y 1.800 m³ son menor consumo (a <b>Pc = US$150→160</b>) ⇒ <b>CS = ${fUsd(csMad,0)}</b>.</div>
        <div class="hilo-step hs-g"><span class="hilo-conn hc-g">2. Exportación + MO barata</span>Las exportaciones ganan prima de divisa (${fUsd(vsp,0)}) y la MO deprimida (FC 0,5 y 0,7) baja fuertemente el costo social.</div>
        <div class="hilo-step hs-b"><span class="hilo-conn hc-b">3. Cuadre al centavo</span>Sumar Privado + Trabajadores + Prod. Madera + Cons. Madera + Fisco da exactamente <b>${fUsd(vans,2)} = VANS</b>.</div>
      </div>`;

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

    document.getElementById("g03-ej4-hilo").innerHTML = `
      <div class="hilo-head"><span class="hilo-title">Hilo Conductor — Artesanos Exportadores (5 años al 12%)</span><span class="hilo-sub">Ejercicio 4 · Crédito al 10% y depreciación NO entran</span></div>
      <div class="hilo-steps">
        <div class="hilo-step hs-b"><span class="hilo-conn hc-b">1. Regla social</span>Descartamos el crédito al 10% (financiamiento) y la depreciación; descontamos a la tasa social del <b>12%</b> con I<sub>S</sub> = <b>$9.800.000</b>.</div>
        <div class="hilo-step hs-p"><span class="hilo-conn hc-p">2. Mix creciente</span>Cada año pasan 10k u. desde mercado interno ($590 P<sub>prom</sub>) hacia exportación ($580 × 1,10 = $638) + <b>$1.000.000/año</b> externalidad MIDEPLAN.</div>
        <div class="hilo-step hs-g"><span class="hilo-conn hc-g">3. Resultado</span>Con MP nacional a P<sub>prom</sub> = $${g03Mp4}/u, el proyecto genera <b>VANS = +${fClp(vans)}</b>: altamente conveniente.</div>
      </div>`;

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
        title: "12. [03 Dic · PRUEBA] Guía Completa: Aeropuerto, Puente, Econ. Abierta, Muebles, Artesanos y VET",
        s1: "<b>Paso 1 — Explora los 5 Ejercicios:</b> Usa los 6 botones superiores (Aeropuerto, Puente, Economía Abierta, Muebles, Artesanos y VET) para interactuar con los gráficos y escenarios en vivo.",
        s2: "<b>Paso 2 — Fórmulas de la Prueba:</b> Revisa las tarjetas paso a paso y compara Eficiencia vs. Agencia en Aeropuerto y Muebles, más los factores de corrección en Puente y Economía Abierta.",
        s3: "<b>Paso 3 — Teoría VET y Autoevaluación:</b> Abre la pestaña <b>Teoría: VET y Turismo</b> para repasar Valor de Opción, la conexión Reciclaje↔Turismo y validar las 4 preguntas rápidas."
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
        enun: "Verifica los 4 puntos clave de la <b>Guía de Evaluación Integrada de Proyectos</b> que entran en la prueba de mañana:",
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
