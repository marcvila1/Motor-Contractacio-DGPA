# Seguretat del Motor — revisió OWASP Top 10 (v064 → v065)

Abast: el fitxer HTML (no s'ha avaluat el repositori de GitHub). Proves: anàlisi del codi i atacs simulats en un navegador sense interfície.

| # | Troballa (v064) | OWASP | Correcció v065 | Verificat |
|---|---|---|---|---|
| 1 | Codi injectat a la taula de contractes (títol, unitat, número, estat) i altres llistes | A03 | Escapament `escHTML()` a tots els punts; número de contracte via `data-num` | 20 execucions a v064 → 0 a v065 |
| 2 | Valors sense escapar als Word (Annex I, Certificació, Modificació) | A03 | `escXML()` a totes les substitucions | Funció provada; generació Word no provada de cap a cap |
| 3 | JSZip sense comprovació d'integritat | A08 | Atribut `integrity` (SRI sha384) | Còpia manipulada bloquejada |
| 4 | Sense política de contingut | A05 | CSP: connexions només a GitHub i jsDelivr; sense objectes, formularis ni marcs externs | Cap violació en l'ús normal |
| 5 | Còpies de contractes al navegador (`contracte_backup_*`) | A02/A04 | Ja no es desen; les existents s'esborren en obrir el Motor | ✔ |
| 6 | Registres amb dades personals | A09 | `console.log` desactivat (activar: `localStorage.motorDebug='1'`) | ✔ |
| 7 | Fitxers importats sense validar | A08 | Validació d'estructura dels contractes de la carpeta i dels esborranys | Esborrany manipulat rebutjat |
| 8 | Contrasenya UGA en text pla al codi | A07 | Comparació per hash SHA-256 | ✔ (cal canviar-la: vegeu sota) |

Limitacions inherents (sense servidor): no hi ha autenticació real ni control d'accés; el límit és el permís de la carpeta compartida. La contrasenya de la UGA només és un fre, no una protecció: qui tingui accés a la carpeta pot editar els JSON directament.
