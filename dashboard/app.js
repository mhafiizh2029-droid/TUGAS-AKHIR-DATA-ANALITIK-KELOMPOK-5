(() => {
  const $ = (id) => document.getElementById(id);
  const fmt = new Intl.NumberFormat('id-ID');
  const colors = {'Relevan TI':'#3478f6','Tidak Relevan':'#f06464','Perlu Ditinjau':'#ff914d'};
  let allJobs = [], filtered = [], page = 1;
  const pageSize = 8;
  const esc = (v) => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const pct = (a,b) => b ? (a/b*100).toFixed(1).replace('.',',')+'%' : '0%';
  const finalLabel = j => j.final_label || j.audit_label || 'Perlu Ditinjau';
  function setStats(){
    const total=allJobs.length, counts={'Relevan TI':0,'Tidak Relevan':0,'Perlu Ditinjau':0};
    allJobs.forEach(j=>counts[finalLabel(j)]=(counts[finalLabel(j)]||0)+1);
    const reviewed=allJobs.filter(j=>j.reviewed).length, pending=total-reviewed;
    $('totalJobs').textContent=fmt.format(total);$('relevantJobs').textContent=fmt.format(counts['Relevan TI']);$('notRelevantJobs').textContent=fmt.format(counts['Tidak Relevan']);$('reviewedJobs').textContent=fmt.format(reviewed);
    $('relevantPct').textContent=pct(counts['Relevan TI'],total);$('notRelevantPct').textContent=pct(counts['Tidak Relevan'],total);$('reviewedPct').textContent=pct(reviewed,total);
    $('donutTotal').textContent=fmt.format(total);
    const entries=Object.entries(counts),sum=entries.reduce((a,[,v])=>a+v,0);let acc=0;
    const gradient=entries.map(([k,v])=>{const start=acc;acc+=sum?v/sum*100:0;return `${colors[k]} ${start}% ${acc}%`}).join(', ');
    $('donut').style.background=`conic-gradient(${gradient})`;
    $('legend').innerHTML=entries.map(([k,v])=>`<div class="legend-row"><i class="legend-dot" style="background:${colors[k]}"></i><span>${esc(k)}</span><b>${fmt.format(v)} <small style="font-weight:500;color:#9aa3b1">(${pct(v,total)})</small></b></div>`).join('');
    const progress=total?reviewed/total*100:0;$('progressPct').textContent=pct(reviewed,total);$('progressFill').style.width=progress+'%';$('reviewedCount').textContent=fmt.format(reviewed);$('pendingCount').textContent=fmt.format(pending);
  }
  function applyFilters(){
    const q=$('searchInput').value.trim().toLocaleLowerCase('id'), cat=$('categoryFilter').value, status=$('reviewFilter').value;
    filtered=allJobs.filter(j=>{
      const text=[j.position,j.company,j.location,j.tags].join(' ').toLocaleLowerCase('id');
      return (!q||text.includes(q))&&(cat==='all'||finalLabel(j)===cat)&&(status==='all'||(status==='reviewed'?j.reviewed:!j.reviewed));
    });page=1;renderTable();
  }
  function renderTable(){
    const totalPages=Math.max(1,Math.ceil(filtered.length/pageSize));page=Math.min(page,totalPages);
    const start=(page-1)*pageSize, rows=filtered.slice(start,start+pageSize);
    $('resultCount').textContent=`Menampilkan ${fmt.format(filtered.length)} dari ${fmt.format(allJobs.length)} lowongan`;
    $('pageInfo').textContent=filtered.length?`Halaman ${page} dari ${totalPages}`:'Tidak ada data yang cocok';
    $('prevPage').disabled=page<=1;$('nextPage').disabled=page>=totalPages;
    $('jobTable').innerHTML=rows.length?rows.map((j,i)=>{
      const label=finalLabel(j),cls=label==='Relevan TI'?'cat-relevant':label==='Tidak Relevan'?'cat-no':'cat-review';
      return `<tr><td><div class="job-title" title="${esc(j.position)}">${esc(j.position||'Tanpa judul')}</div><div class="job-company">${esc(j.company||'Perusahaan tidak dicantumkan')}</div></td><td>${esc(j.location||'—')}</td><td><span class="category ${cls}">${esc(label)}</span></td><td><span class="review-status ${j.reviewed?'done':'pending'}">${j.reviewed?'Sudah ditinjau':'Belum ditinjau'}</span></td><td><button class="detail-btn" data-index="${start+i}">Detail ↗</button></td></tr>`;
    }).join(''):'<tr><td colspan="5" class="empty">Tidak ada lowongan yang sesuai dengan filter.</td></tr>';
    document.querySelectorAll('.detail-btn').forEach(btn=>btn.addEventListener('click',()=>showDetail(rows[Number(btn.dataset.index)-start])));
  }
  function showDetail(j){
    if(!j)return;
    $('modalTitle').textContent=j.position||'Detail lowongan';
    const salary=(Number(j.salary_min)>0||Number(j.salary_max)>0)?`${Number(j.salary_min)>0?fmt.format(j.salary_min):'—'} – ${Number(j.salary_max)>0?fmt.format(j.salary_max):'—'}`:'Tidak dicantumkan';
    $('modalBody').innerHTML=`<div class="detail-grid"><div class="detail-field"><small>PERUSAHAAN</small><b>${esc(j.company||'—')}</b></div><div class="detail-field"><small>LOKASI</small><b>${esc(j.location||'—')}</b></div><div class="detail-field"><small>KATEGORI AKHIR</small><b>${esc(finalLabel(j))}</b></div><div class="detail-field"><small>STATUS PEMERIKSAAN</small><b>${j.reviewed?'Sudah ditinjau manual':'Mengikuti audit otomatis'}</b></div><div class="detail-field"><small>TANGGAL DATA</small><b>${esc(j.date||'—')}</b></div><div class="detail-field"><small>RENTANG GAJI (sesuai dataset)</small><b>${esc(salary)}</b></div></div>${j.manual_reason?`<div class="detail-block"><h3>Alasan keputusan manual</h3><p>${esc(j.manual_reason)}</p></div>`:''}<div class="detail-block"><h3>Deskripsi lowongan</h3><p>${esc(j.description||'Deskripsi tidak tersedia.')}</p></div>${j.tags?`<div class="detail-block"><h3>Tags</h3><p>${esc(j.tags)}</p></div>`:''}${j.job_url?`<a class="job-link" href="${esc(j.job_url)}" target="_blank" rel="noopener noreferrer">Buka lowongan asli ↗</a>`:''}`;
    $('detailModal').hidden=false;document.body.style.overflow='hidden';
  }
  function closeModal(){$('detailModal').hidden=true;document.body.style.overflow=''}
  function downloadCSV(rows,name){
    const cols=[['job_id','ID'],['date','Tanggal'],['position','Posisi'],['company','Perusahaan'],['location','Lokasi'],['tags','Tags'],['audit_label','Audit otomatis'],['manual_decision','Keputusan manual'],['final_label','Kategori akhir'],['reviewed','Sudah ditinjau'],['manual_reason','Alasan manual'],['job_url','URL lowongan']];
    const q=v=>'"'+String(v??'').replace(/"/g,'""')+'"';
    const csv='\ufeff'+cols.map(c=>q(c[1])).join(',')+'\r\n'+rows.map(r=>cols.map(c=>q(c[0]==='reviewed'?(r.reviewed?'Ya':'Tidak'):c[0]==='final_label'?finalLabel(r):r[c[0]])).join(',')).join('\r\n');
    const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8;'}));const a=document.createElement('a');a.href=url;a.download=name;a.click();URL.revokeObjectURL(url);
  }
  $('searchInput').addEventListener('input',applyFilters);$('categoryFilter').addEventListener('change',applyFilters);$('reviewFilter').addEventListener('change',applyFilters);
  $('resetFilters').addEventListener('click',()=>{$('searchInput').value='';$('categoryFilter').value='all';$('reviewFilter').value='all';applyFilters()});
  $('prevPage').addEventListener('click',()=>{page--;renderTable()});$('nextPage').addEventListener('click',()=>{page++;renderTable()});
  $('downloadAll').addEventListener('click',()=>downloadCSV(allJobs,'seluruh_data_lowongan_ti.csv'));$('downloadFiltered').addEventListener('click',()=>downloadCSV(filtered,'hasil_filter_lowongan_ti.csv'));
  $('closeModal').addEventListener('click',closeModal);$('detailModal').addEventListener('click',e=>{if(e.target===$('detailModal'))closeModal()});document.addEventListener('keydown',e=>{if(e.key==='Escape')closeModal()});
  fetch('data.json').then(r=>{if(!r.ok)throw Error('data.json tidak dapat dimuat');return r.json()}).then(data=>{allJobs=data;setStats();applyFilters()}).catch(err=>{$('loadError').hidden=false;$('jobTable').innerHTML=`<tr><td colspan="5" class="empty">${esc(err.message)}</td></tr>`;$('resultCount').textContent='Gagal memuat data'});
})();
