// Genera sitio/img/og-imagen.jpg (vista previa al compartir en redes). Requiere Node y Playwright.
// Uso: node herramientas/generar_imagen_redes.js
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
await p.setContent(`<html><body style="margin:0;width:1200px;height:630px;display:flex;align-items:center;gap:60px;padding:0 90px;box-sizing:border-box;font-family:Segoe UI,Arial,sans-serif;background:radial-gradient(circle at 90% 10%,#75bce8 0,transparent 50%),#174c77;color:#fff">
<img src="data:image/png;base64,${require('fs').readFileSync(require('path').resolve(__dirname,'../sitio/img/logo-stm.png')).toString('base64')}" style="width:230px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.3))">
<div><div style="font-size:26px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:#cfe8f8">Trabajadores Municipales de Coronel Rosales</div>
<div style="font-size:92px;font-weight:800;line-height:1.05;margin:14px 0">STM Punta Alta</div>
<div style="font-size:36px;font-weight:600">En defensa de cada trabajador municipal</div></div></body></html>`,{waitUntil:'load'});
await p.screenshot({path:require('path').resolve(__dirname,'../sitio/img/og-imagen.jpg'),type:'jpeg',quality:85});await b.close();})();
