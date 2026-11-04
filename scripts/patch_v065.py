# v065 — correccions de seguretat (revisió OWASP Top 10)
src='Motor_integrat_v064.html'; dst='Motor_integrat_v065.html'
h=open(src,encoding='utf-8').read()
def rep(a,b,n=1):
    global h
    c=h.count(a); assert c==n,(a[:90],c); h=h.replace(a,b)

# ── 0. Capçalera: CSP + utilitats d'escapament + registres desactivats ──
CSP=("default-src 'self' data: blob:; "
     "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
     "style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; "
     "connect-src 'self' data: blob: https://raw.githubusercontent.com https://cdn.jsdelivr.net; "
     "object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'; worker-src 'self' blob:")
cap=f'''<meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="no-referrer">
<script>
/* ===== Seguretat (v065) ===== */
// Escapament per inserir text a HTML (contingut i atributs) i a XML de Word
window.escHTML = function (s) {{ return String(s ?? '').replace(/[&<>"'`]/g, function (c) {{ return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;','`':'&#96;'}}[c]; }}); }};
window.escXML = function (s) {{ return String(s ?? '').replace(/[&<>"']/g, function (c) {{ return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&apos;'}}[c]; }}).replace(/[\\u0000-\\u0008\\u000B\\u000C\\u000E-\\u001F]/g, ''); }};
// Registres de depuració desactivats (poden contenir dades personals). Per activar-los: localStorage.motorDebug = '1'
(function () {{ var dbg = false; try {{ dbg = localStorage.getItem('motorDebug') === '1'; }} catch (e) {{}}
  if (!dbg) {{ console.log = function () {{}}; console.info = function () {{}}; console.debug = function () {{}}; }} }})();
// Esborra les còpies antigues de contractes que es desaven al navegador
(function () {{ try {{ Object.keys(localStorage).forEach(function (k) {{ if (k.indexOf('contracte_backup_') === 0 || k === 'contractes_llistat') localStorage.removeItem(k); }}); }} catch (e) {{}} }})();
</script>'''
rep('<html lang="ca"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8">','<html lang="ca"><head>'+cap)

# ── 1. SRI a JSZip ──
rep('<script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js"></script>',
    '<script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js" integrity="sha384-+mbV2IY1Zk/X1p/nWllGySJSUN8uMs+gUAN10Or95UBH0fpj6GfKgPmgC5EXieXG" crossorigin="anonymous" referrerpolicy="no-referrer"></script>')

# ── 2. Escapament HTML (XSS) ──
rep('value="${proc.nom}" ${isFirst','value="${escHTML(proc.nom)}" ${isFirst')
rep('<span style="margin-left: 8px;">${proc.nom}</span>','<span style="margin-left: 8px;">${escHTML(proc.nom)}</span>')
rep('<span class="criteris-nom">${criterio.nom}</span>','<span class="criteris-nom">${escHTML(criterio.nom)}</span>',4)
rep("<td>${propo.nom || '-'}</td>","<td>${escHTML(propo.nom || '-')}</td>")
rep("<td>${propo.nif || '-'}</td>","<td>${escHTML(propo.nif || '-')}</td>")
rep("<td>${propo.correu || '-'}</td>","<td>${escHTML(propo.correu || '-')}</td>")
rep('☑ ${criteris.id}: ${criteris.nom}</li>','☑ ${escHTML(criteris.id)}: ${escHTML(criteris.nom)}</li>')
rep('☑ ${c.id}: ${c.nom}</li>','☑ ${escHTML(c.id)}: ${escHTML(c.nom)}</li>')
rep("${unitat.Codi || unitat.codiUnitat || '-'}</td>","${escHTML(unitat.Codi || unitat.codiUnitat || '-')}</td>")
rep("${unitat.Nom || unitat.nom || '-'}</td>","${escHTML(unitat.Nom || unitat.nom || '-')}</td>")
rep("${unitat.Tipus || unitat.tipus || '-'}</td>","${escHTML(unitat.Tipus || unitat.tipus || '-')}</td>")
rep("${contracte.numeroContracte || '-'}</td>","${escHTML(contracte.numeroContracte || '-')}</td>")
rep("${contracte.titol || '-'}</td>","${escHTML(contracte.titol || '-')}</td>")
rep("${contracte.unitat || '-'}</td>","${escHTML(contracte.unitat || '-')}</td>")
# número de contracte als botons: atribut data-num (escapat) en lloc d'interpolar-lo dins de l'onclick
rep('''const numEsc = String(contracte.numeroContracte).replace(/'/g, "\\\\'");''','''const numEsc = escHTML(contracte.numeroContracte);''')
rep('''onclick="obrirPanellUGA(this, '${numEsc}', 'validar')"''','''data-num="${numEsc}" onclick="obrirPanellUGA(this, this.dataset.num, 'validar')"''')
rep('''onclick="obrirPanellUGA(this, '${numEsc}', 'rebutjar')"''','''data-num="${numEsc}" onclick="obrirPanellUGA(this, this.dataset.num, 'rebutjar')"''')
rep('''onclick="obrirPanellUGA(this, '${numEsc}', 'eliminar')"''','''data-num="${numEsc}" onclick="obrirPanellUGA(this, this.dataset.num, 'eliminar')"''')
rep('''onclick="obrirPanellUGA(this, '${num.replace(/'/g, "\\\\'")}', 'eliminar')"''','''data-num="${escHTML(num)}" onclick="obrirPanellUGA(this, this.dataset.num, 'eliminar')"''')
rep('<p><strong>${t.titol} ${num}</strong></p>','<p><strong>${t.titol} ${escHTML(num)}</strong></p>')
rep("Retornat per la UGA: ${String(r.motiu).replace(/</g, '&lt;')}</small>`;","Retornat per la UGA: ${escHTML(r.motiu)}</small>`;")
rep("""        return `iniciat<br><small style="color:#c2185b;">""","""        return `iniciat<br><small style="color:#c2185b;">""")
rep("""      }
      return e;""","""      }
      return escHTML(e);""")
rep("❌ Error carregant unitats: ' + error.message + '</p>'","❌ Error carregant unitats: ' + escHTML(error.message) + '</p>'")
rep("❌ Error carregant contractes: ' + error.message + '</p>'","❌ Error carregant contractes: ' + escHTML(error.message) + '</p>'",2)
rep('📦 Carregant contractes per ${unitatCodi}...</option>','📦 Carregant contractes per ${escHTML(unitatCodi)}...</option>')
rep('<option value="">❌ Error: ${error.message}</option>','<option value="">❌ Error: ${escHTML(error.message)}</option>')
rep('<option disabled style="color: red;">❌ ${data.message}</option>','<option disabled style="color: red;">❌ ${escHTML(data.message)}</option>')
rep('llista.map(a => `<option value="${a}">${a}</option>`)','llista.map(a => `<option value="${escHTML(a)}">${escHTML(a)}</option>`)')

# ── 3. Escapament XML als Word (Modificació, Certificació, Annex I) ──
rep("documentXml = documentXml.replace(new RegExp(placeholder.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&'), 'g'), value);",
    "documentXml = documentXml.split(placeholder).join(escXML(value));")
rep("docXML = docXML.replace(regex, value || '');","docXML = docXML.replace(regex, () => escXML(value || ''));",2)

# ── 4. No desar còpies de contractes al navegador ──
rep("localStorage.setItem('contracte_backup_' + numeroContracte, jsonString);","/* v065: ja no es desa còpia al navegador (dades personals) */",2)
rep("localStorage.setItem('contracte_backup_' + numeroContracteJSON, jsonStringJust);","/* v065: ja no es desa còpia al navegador (dades personals) */")
rep("localStorage.setItem('contracte_backup_' + numeroContracte, JSON.stringify(contracteActualitzat));","/* v065: ja no es desa còpia al navegador (dades personals) */")

# ── 5. Validació dels contractes llegits de la carpeta ──
rep("""      for (const c of llista) {
        const num = c?.metadata_contracte?.numerocontracte;
        if (!num) continue;
        const prev = perNum.get(num);""","""      for (const c of llista) {
        const num = c?.metadata_contracte?.numerocontracte;
        if (!contracteValid(c)) { if (num) console.warn(`Carpeta: contracte amb estructura no vàlida a ${nom}, s'ignora`); continue; }
        const prev = perNum.get(num);""")
rep("async function subcarpeta() {","""// v065: estructura mínima d'un contracte (es descarten fitxers manipulats o malmesos)
function contracteValid(c) {
  if (!c || typeof c !== 'object' || Array.isArray(c)) return false;
  const m = c.metadata_contracte, i = c.inici;
  if (!m || typeof m !== 'object' || typeof m.numerocontracte !== 'string') return false;
  if (!/^[A-Za-z0-9ÀÈÉÍÏÒÓÚÜÇàèéíïòóúüç._\\-\\/ ]{1,80}$/.test(m.numerocontracte)) return false;
  if (i !== undefined && (typeof i !== 'object' || i === null || Array.isArray(i))) return false;
  if (c.propostes !== undefined && !Array.isArray(c.propostes)) return false;
  return true;
}
async function subcarpeta() {""")

# ── 6. Contrasenya de la UGA: no en text pla al codi ──
rep("if (q('.uga-contrasenya').value !== 'UNGA') {","if (!(await ugaContrasenyaOk(q('.uga-contrasenya').value))) {")
rep("    // ===== ACCIONS DE LA UGA (contrasenya UNGA): validar/retornar adjudicació, eliminar =====",
"""    // ===== ACCIONS DE LA UGA: validar/retornar adjudicació, eliminar =====
    // v065: la contrasenya es compara per hash SHA-256 (no apareix en text pla al codi)
    const UGA_HASH = 'f08618da672faaecf3416f9f94f5bf5ba28213dedd2c097636a4f35fa06c2734';
    async function ugaContrasenyaOk(v) {
      try {
        const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode('DGPA-UGA-v1:' + String(v || '')));
        return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('') === UGA_HASH;
      } catch (e) { return false; }
    }""")

# ── 7. Esborranys: validació en importar ──
rep("""  if(!d||d.tipus!=='esborrany-contracte-inici'){ alert('Aquest fitxer no és un esborrany de contracte del Motor.'); return; }""",
"""  if(!esborranyValid(d)){ alert('Aquest fitxer no és un esborrany de contracte del Motor vàlid.'); return; }""")
rep("""function carrega(d,nom){""","""function esborranyValid(d){
  if(!d||typeof d!=='object'||d.tipus!=='esborrany-contracte-inici') return false;
  var obj=function(o){ return o&&typeof o==='object'&&!Array.isArray(o); };
  if(!obj(d.camps)||!obj(d.radios||{})||!obj(d.checks||{})) return false;
  var ok=function(o,tipus){ return Object.keys(o).every(function(k){ return k.length<=120 && /^[\\w\\-\\[\\]:.]+$/.test(k) && (tipus==='b'?typeof o[k]==='boolean':(typeof o[k]==='string'&&o[k].length<=20000)); }); };
  if(!ok(d.camps,'s')||!ok(d.radios||{},'s')||!ok(d.checks||{},'b')) return false;
  if(d.pas!==undefined && [1,2,3,4,5].indexOf(d.pas)<0) return false;
  if(d.propostes!==undefined && !(Number.isInteger(d.propostes)&&d.propostes>=0&&d.propostes<=50)) return false;
  return true;
}
function carrega(d,nom){""")
rep("""var e=$(k)||root.querySelector('[name="'+k+'"]'); if(!e||!root.contains(e)||e.type==='radio'||e.type==='checkbox') return;""",
    """var e=$(k)||root.querySelector('[name="'+CSS.escape(k)+'"]'); if(!e||!root.contains(e)||e.type==='radio'||e.type==='checkbox') return;""")
rep("""var e=$(k)||root.querySelector('[name="'+k+'"]'); if(e&&root.contains(e)) e.checked=!!d.checks[k];""",
    """var e=$(k)||root.querySelector('[name="'+CSS.escape(k)+'"]'); if(e&&root.contains(e)) e.checked=!!d.checks[k];""")
rep("""root.querySelectorAll('input[type=radio][name="'+n+'"]')""","""root.querySelectorAll('input[type=radio][name="'+CSS.escape(n)+'"]')""")
rep("""$('fitxerEsborrany').onchange=function(ev){ var f=ev.target.files[0]; if(!f) return; var r=new FileReader();""",
    """$('fitxerEsborrany').onchange=function(ev){ var f=ev.target.files[0]; if(!f) return; if(f.size>5*1024*1024){ alert('El fitxer és massa gran per ser un esborrany.'); ev.target.value=''; return; } var r=new FileReader();""")
# formData de l'esborrany: només objectes plans dels passos coneguts
rep("""    try{ Object.keys(d.formData||{}).forEach(function(p){ Object.assign(formDataInici[p]||(formDataInici[p]={}), d.formData[p]); }); }catch(e){}""",
    """    try{ ['paso1','paso2','paso3','paso4','paso5'].forEach(function(p){ var v=d.formData&&d.formData[p]; if(v&&typeof v==='object'&&!Array.isArray(v)) Object.assign(formDataInici[p]||(formDataInici[p]={}), JSON.parse(JSON.stringify(v))); }); }catch(e){}""")
open(dst,'w',encoding='utf-8').write(h); print('ok', len(h))
