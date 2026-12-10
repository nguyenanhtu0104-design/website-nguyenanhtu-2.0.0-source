import { readFileSync, writeFileSync } from "node:fs";

function render(d){
const esc=x=>String(x).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
const n=new Intl.NumberFormat("vi-VN",{maximumFractionDigits:2});
const table=(label,cols,rows)=>{if(!rows.length||rows.some(r=>r.length!==cols.length+1||typeof r[0]!=="string"||r.slice(1).some(v=>v!==null&&!Number.isFinite(v)))||new Set(rows.map(r=>r[0])).size!==rows.length)throw Error(`Bảng thiếu hoặc trùng dữ liệu: ${label}`);return `<div class="scroll" role="region" aria-label="${esc(label)}" tabindex="0"><table><caption>${esc(label)}</caption><thead><tr><th scope="col">Nhóm</th>${cols.map(c=>`<th scope="col">${esc(c)}</th>`).join("")}</tr></thead><tbody>${rows.map(([k,...v])=>`<tr><th scope="row">${esc(k)}</th>${v.map(x=>`<td>${x===null?"—":n.format(x)}</td>`).join("")}</tr>`).join("\n")}</tbody></table></div>`;};
const a=(key,name,suffix="")=>`<a href="${esc(d.sources[key]+suffix)}">${esc(name)}</a>`;
if(!Number.isInteger(d.period)||!Number.isInteger(d.edition))throw Error("Thiếu năm dữ liệu hoặc năm ấn phẩm");
return `<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Thu nhập theo ngành và nhóm nghề tại Việt Nam, dữ liệu chính quy và khảo sát tuyển dụng."><title>Thu nhập và tiền lương ${d.period} | Atlas Việt Nam</title>
<style>
:root{color-scheme:light;--paper:#f7f5ee;--ink:#162c2c;--accent:#14645f;--line:#d8dfd6}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,sans-serif}main{max-width:1050px;margin:auto;padding:24px 18px 60px}a{color:var(--accent);text-underline-offset:3px}h1{font-size:clamp(2.1rem,7vw,4rem);line-height:1.05;margin:.3em 0}h2{margin:1.8em 0 .5em}nav{display:flex;gap:8px 18px;flex-wrap:wrap;margin:24px 0;padding:12px 0;border-block:1px solid var(--line)}.lead{max-width:72ch}.scroll{overflow:auto;margin:18px 0 24px;border:1px solid var(--line);border-radius:10px;background:white}table{border-collapse:collapse;width:100%;min-width:420px;font-variant-numeric:tabular-nums}caption{text-align:left;padding:12px;font-weight:700;background:#ecf1eb}th,td{padding:9px 12px;border-bottom:1px solid var(--line);text-align:right}th:first-child{text-align:left;min-width:160px}thead{background:#f4f6f3}tbody tr:nth-child(even){background:#fafbf9}td{white-space:nowrap}.note{font-size:.94rem;color:#405454}
</style></head><body><main>
<a href="/atlas-viet-nam/">Atlas Việt Nam</a>
<h1>Thu nhập và tiền lương</h1><p class="lead">Dữ liệu chính quy năm ${d.period} và tham chiếu tuyển dụng công nghệ. So sánh theo ngành kinh tế, nhóm nghề và kinh nghiệm.</p>
<nav aria-label="Nội dung"><a href="#doanh-nghiep">Theo ngành doanh nghiệp</a><a href="#lao-dong">Điều tra lao động</a><a href="#cong-nghe">Cấp bậc công nghệ</a><a href="#quoc-te">Nhân sự quốc tế</a></nav>
<section id="doanh-nghiep"><h2>Thu nhập theo ngành doanh nghiệp</h2>
<p class="lead">Sách trắng doanh nghiệp Việt Nam ${d.edition} tính thu nhập bình quân của lao động tại doanh nghiệp có kết quả sản xuất kinh doanh. Thu nhập gồm lương, thưởng, phụ cấp và các khoản liên quan. Các dòng tổng hợp bao gồm các dòng thành phần.</p>
${table("Biểu 9 · Nghìn đồng/người/tháng và chỉ số %",d.whiteColumns,d.white)}
<p>Nguồn: ${a("white","Sách trắng doanh nghiệp Việt Nam, trang 134","#page=134")}.</p>
${table("Phân ngành có số liệu riêng trong phần phân tích · Nghìn đồng/người/tháng",[String(d.period)],d.details)}
<p>Nguồn: ${a("white","Sách trắng doanh nghiệp Việt Nam, trang 93–94","#page=93")}. Các số giữ mức làm tròn của nguồn.</p></section>
<section id="lao-dong"><h2>Điều tra lao động và việc làm</h2>
<p class="lead">Thu nhập từ việc làm của lao động làm công ăn lương, theo mẫu điều tra. Đọc riêng với số liệu doanh nghiệp vì khác tổng thể và cách thu thập.</p>
${table("Biểu 3.4 · Ngành kinh tế · Nghìn đồng/người/tháng",["Tổng","Nam","Nữ"],d.lfsIndustry)}
<p class="note">(*) Nhóm tổ chức và cơ quan quốc tế có mẫu nhỏ, độ tin cậy thấp.</p>
${table("Biểu 3.5 · Nhóm nghề · Nghìn đồng/người/tháng",["Tổng","Nam","Nữ"],d.lfsJob)}
<p>Nguồn: ${a("lfs","Cục Thống kê, Điều tra lao động việc làm, Biểu 3.4–3.5","#page=38")}.</p></section>
<section id="cong-nghe"><h2>Lương công nghệ theo chức danh và kinh nghiệm</h2>
${table(`ITviec ${esc(d.techPeriod)} · Trung vị · Triệu đồng/tháng`,d.techColumns,d.tech)}
<p class="note">Dấu — là ô nguồn chưa công bố. Số năm kinh nghiệm và cấp bậc quản lý là hai thông tin khác nhau.</p>
<ul><li>${a("it","ITviec")} công bố trung vị theo chức danh và năm kinh nghiệm.</li><li>${a("adecco","Adecco 2026")} công bố dải gross theo chức danh tại TP.HCM và Hà Nội. ${a("persol","PERSOL Vietnam 2026")} có dữ liệu tuyển dụng và tham chiếu chuyên gia cho nhiều ngành.</li><li>${a("trs","Talentnet–Mercer Total Remuneration Survey")} thu thập số thực trả do doanh nghiệp cung cấp, từ lao động trực tiếp đến lãnh đạo. Dữ liệu chi tiết theo nhóm doanh nghiệp cần quyền truy cập và quyền sử dụng phù hợp.</li></ul></section>
<section id="quoc-te"><h2>Đãi ngộ nhân sự từ nước ngoài về Việt Nam</h2>
<p><strong>Người Việt hồi hương.</strong> Khảo sát Robert Walters 2023 ghi nhận 26% kỳ vọng lương theo thị trường Việt Nam và 22% muốn giữ mức đang nhận sau quy đổi. Đây là kỳ vọng, chưa có mức thực trả theo nghề trong nguồn này. ${a("returnee","Khảo sát Robert Walters")}.</p>
<p><strong>Chuyên gia nước ngoài.</strong> Theo dõi riêng hợp đồng Việt Nam, hợp đồng Việt Nam có phụ cấp và gói điều động quốc tế. Mỗi gói cần ghi lương gross, thưởng, cổ phần, nhà ở, học phí, bảo hiểm, vé về nước, hỗ trợ thuế và chi phí chuyển nơi ở. Nguồn đang dùng mô tả cơ cấu gói, chưa định lượng mức điển hình tại Việt Nam. ${a("mobility","Mercer Mobility")}.</p></section>
</main></body></html>\n`;
}

const folder = process.argv[2];
if (!folder) throw Error("Cách chạy: node scripts/build-atlas-thu-nhap.mjs <thu-muc-ky>");
const data = JSON.parse(readFileSync(`${folder}/income.json`, "utf8"));
writeFileSync(`${folder}/thu-nhap.html`, render(data));
