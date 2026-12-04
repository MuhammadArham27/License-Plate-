const $ = id => document.getElementById(id);
let selected = null, url = null, stream = null, busy = false, current = null, history = [];
function message(text) { $('message').textContent = text; }
function selectFile(file) {
  if (busy || !file) return;
  if (!['image/jpeg','image/png','image/webp'].includes(file.type) || file.size > 8*1024*1024) { message('Select a JPG, PNG or WebP image under 8 MB.'); return; }
  selected = file; if (url) URL.revokeObjectURL(url); url = URL.createObjectURL(file);
  $('inputPreview').src = url; $('inputPreview').hidden = false; $('placeholder').hidden = true;
  $('scan').disabled = false; message('Image ready. Click Scan number plate.');
}
$('choose').onclick = () => $('file').click(); $('drop').onclick = () => $('file').click();
$('drop').onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); $('file').click(); } };
$('file').onchange = e => { selectFile(e.target.files[0]); e.target.value = ''; };
$('drop').ondragover = e => { e.preventDefault(); $('drop').classList.add('drag'); };
$('drop').ondragleave = () => $('drop').classList.remove('drag');
$('drop').ondrop = e => { e.preventDefault(); $('drop').classList.remove('drag'); selectFile(e.dataTransfer.files[0]); };
$('demo').onclick = async () => { try { const r = await fetch('/static/demo.jpg'); if (!r.ok) throw Error(); selectFile(new File([await r.blob()], 'demo.jpg',{type:'image/jpeg'})); } catch { message('Demo image unavailable.'); } };
function stopCamera() { stream?.getTracks().forEach(t=>t.stop()); stream=null; $('camera').srcObject=null; $('camera').hidden=true; $('capture').hidden=true; $('stop').hidden=true; $('cam').hidden=false; }
$('cam').onclick = async () => { try { stream=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'},audio:false}); $('camera').srcObject=stream; $('camera').hidden=false; $('capture').hidden=false; $('stop').hidden=false; $('cam').hidden=true; message('Camera on. Capture a single authorized photo.'); } catch { message('Camera unavailable or permission denied. Use image upload instead.'); } };
$('stop').onclick = stopCamera;
$('capture').onclick = () => { const v=$('camera'); if(!v.videoWidth) {message('Camera is not ready.'); return;} const c=document.createElement('canvas'); c.width=v.videoWidth; c.height=v.videoHeight; c.getContext('2d').drawImage(v,0,0); c.toBlob(b=>{ if(b) selectFile(new File([b],'capture.jpg',{type:'image/jpeg'})); stopCamera(); },'image/jpeg',.9); };
window.addEventListener('pagehide',stopCamera);
function drawHistory() { const body=$('history'); body.replaceChildren(); if(!history.length){ const row=body.insertRow(); const cell=row.insertCell(); cell.colSpan=4; cell.textContent='No scans yet.'; return; } for(const item of history){const row=body.insertRow(); for(const val of [item.plate,item.confidence+'%',item.format,item.time]) row.insertCell().textContent=val; } }
$('scan').onclick=async()=>{ if(!selected||busy)return; busy=true; $('scan').disabled=true; $('scan').textContent='Scanning image…'; message('Detecting and reading the plate…'); try { const form=new FormData(); form.append('image',selected); const r=await fetch('/api/recognize',{method:'POST',body:form}); const d=await r.json(); if(!r.ok) throw Error(d.error||'Scan failed.'); current=d.plate; $('empty').hidden=true; $('results').hidden=false; $('output').src=d.preview; $('plate').textContent=d.plate||'Not detected'; $('conf').textContent=d.confidence===null?'—':d.confidence+'%'; $('elapsed').textContent=d.elapsed_ms+' ms'; $('format').textContent=d.format||'—'; $('cropBox').hidden=!d.crop; if(d.crop)$('crop').src=d.crop; $('copy').disabled=!d.plate; if(d.plate){ history.unshift({plate:d.plate,confidence:d.confidence,format:d.format,time:new Date().toLocaleTimeString()}); drawHistory(); message(d.raw_plate !== d.plate ? 'Suggested format correction: OCR read '+d.raw_plate+'. Verify manually.' : 'Scan complete. Verify the result against the image.'); } else message('No readable plate found. Try a closer or brighter image.'); } catch(e){message(e.message||'Unable to reach the server.');} finally{busy=false;$('scan').disabled=!selected;$('scan').textContent='Scan number plate →';} };
$('copy').onclick=async()=>{try{await navigator.clipboard.writeText(current);message('Plate copied.');}catch{message('Copy failed. Select the plate text manually.');}};
$('clear').onclick=()=>{history=[];drawHistory();};
$('export').onclick=()=>{if(!history.length){message('No recognition results to export.');return;}const csv=['Plate,Confidence,Format,Time',...history.map(x=>[x.plate,x.confidence,x.format,x.time].map(v=>'"'+String(v).replaceAll('"','""')+'"').join(','))].join('\n');const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='platevision-history.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000);};
fetch('/api/health').then(r=>r.json()).then(d=>{$('health').textContent=d.ready?'● OCR ready':'● OCR not configured';$('health').classList.toggle('error',!d.ready);if(!d.ready)message(d.message);}).catch(()=>{$('health').textContent='● Server unavailable';$('health').classList.add('error');});
