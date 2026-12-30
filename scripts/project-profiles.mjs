// Dữ liệu riêng cho từng hồ sơ. Dựng HTML khi build để biểu đồ vẫn đọc được khi tắt JS.
const num=(v,d=0)=>v.toLocaleString('vi-VN',{minimumFractionDigits:d,maximumFractionDigits:3});
const labels=['Đến khi ký','Các đợt tiếp','Bàn giao','Nhận sổ'];
export function profileCalculator(p){
  const [calc,query]=p.calculator?.split('?')||[];
  return calc?'/assets/tools/'+calc+'-bang-tinh/'+(query?'?'+query:''):'/ban-tinh-tai-chinh/';
}
export function projectSummary(slug,p,esc,publicMap,assessment){
  const chart=(rows,unit)=>{
    if(!rows?.length)return '';
    const max=Math.max(...rows.map(r=>r.at(-1)));
    return rows.map(([label,a,b])=>{
      if(!label || !(a>0) || (b!=null && !(b>=a)) || !Number.isFinite(max))throw Error(slug+' · Sai khoảng số liệu');
      const low=b==null?0:a/max*100,high=(b??a)/max*100;
      const format=v=>num(v,unit==='tỷ'?2:0);
      return `<div class="np-bar"><span>${esc(label)}</span><b>${format(a)}${b==null?'':'–'+format(b)} ${esc(unit)}</b><i aria-hidden="true"><i style="margin-left:${low.toFixed(3)}%;width:${(high-low).toFixed(3)}%"></i></i></div>`;
    }).join('');
  };
  function stage([name,...values]){
    if(![2,4].includes(values.length)||values.some(v=>v<0)||values.reduce((a,b)=>a+b,0)!==100)throw Error(slug+' · Sai lịch thanh toán');
    const steps=p.paymentSteps?.length===values.length?p.paymentSteps:values.length===2?['Nhận nhà','Trong 36 tháng']:labels;
    return `<div class="np-method"><strong>${esc(name)}</strong><div class="np-track" aria-hidden="true">${values.map(v=>`<i style="width:${v}%"></i>`).join('')}</div><div class="np-steps">${steps.map((s,i)=>`<span><b>${values[i]}%</b>${s}</span>`).join('')}</div></div>`;
  }
  const calc=p.calculator,target=profileCalculator(p);
  const scene=publicMap&&p.scene?'/assets/tools/'+p.scene:'';
  const link=(href,title,attr='')=>`<a href="${esc(href)}" ${attr}>${esc(title)} <span aria-hidden="true">→</span></a>`;
  const extra=p.payments?.slice(1)||[];
  const date=p.period.split('-').reverse().join('/');
  return `<div class="np-detail hs-summary" data-hs="${slug}">
<p class="p-h2">Quy mô và cơ cấu sản phẩm</p>
<div class="np-chart"><h4>${esc(p.title)}</h4>
${p.rows?.some(r=>r.length===3)?'<p>Đoạn màu biểu thị khoảng giá trị. Thanh tô từ đầu biểu thị một giá trị đơn.</p>':''}
${chart(p.rows,p.unit)}${p.note?'<p>'+esc(p.note)+'</p>':''}</div>
<p class="p-h2">Giá và chính sách</p>
<div class="np-chart np-b2"><div class="np-label">Mốc dữ liệu ${date}</div>
<p>${esc(p.price)}</p>${p.prices?'<h4>Giá theo nhóm sản phẩm</h4>'+chart(p.prices,'tỷ'):''}</div>
${p.payments||p.mark?'<p class="p-h2">Phương thức thanh toán</p>':''}
${p.payments?stage(p.payments[0]):''}
${extra.length?'<details><summary>So sánh thêm '+extra.length+' phương thức</summary>'+extra.map(stage).join('')+'</details>':''}
${p.mark?'<p>'+esc(p.mark)+'</p>':''}
${scene&&p.stock?`<details class="hs-select" data-stock="${p.stock}" data-group="${p.group||''}" hidden><summary>Chọn mã căn trên sa bàn</summary><div class="hs-options"><label>Tháp hoặc dãy<select></select></label><label>Mã căn<select></select></label></div><p role="status"></p></details>`:''}
${(p.plan||p.staticPlan||p.layoutInline)?'':'<p>Chưa có bộ mặt bằng và bản tính riêng cho dự án này.</p>'}
<nav class="np-links" aria-label="Công cụ dự án">
${link(target,calc?'Bản tính mẫu':'Tính khoản vay chung',calc?'data-hs-calc':'')}
${(p.plan||p.staticPlan)?link('/assets/tools/'+(typeof p.staticPlan==='string'?p.staticPlan:slug)+'-mat-bang/','Xem mặt bằng & layout','data-hs-plan'):''}
</nav>
<nav class="np-links hs-extra" aria-label="Tra cứu thêm">
${p.jump?link('#'+p.jump,'Xem thông tin trong bài'):''}
${scene?link(scene,'Xem sa bàn 3D','data-hs-scene'):''}
${assessment?link('/danh-gia-du-an/?du-an='+slug,'Tự đánh giá'):''}
</nav>
</div>`;
}
