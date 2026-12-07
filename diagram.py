from pathlib import Path
import re, shutil, json
from html import escape
from datetime import datetime
ROOT=Path.cwd(); template=ROOT/'templates/index.html'
if not template.is_file() or not (ROOT/'app.py').is_file(): raise SystemExit('Run this script inside HR_Training.')
M=[('1. Recruitment','Tuyển dụng','#0754e8',[('Hồ sơ ứng viên','Khai báo và quản lý hồ sơ ứng viên.'),('Quản lý tuyển dụng','Theo dõi quá trình tuyển dụng.'),('Kế hoạch tuyển dụng','Lập kế hoạch theo nhu cầu nhân sự.')]),('2. Profile','Hồ sơ nhân sự','#079eb3',[('Hồ sơ nhân viên','Quản lý hồ sơ và thông tin cá nhân.'),('Thử việc và kiêm nhiệm','Theo dõi thử việc và vị trí kiêm nhiệm.'),('Điều chuyển nhân sự','Theo dõi điều chuyển nhân viên.')]),('3. Employees','Quản lý nhân viên','#079b51',[('Quỹ ngày và chế độ','Quản lý phép, ngày nghỉ và chế độ.'),('Thông tin nhân viên','Tra cứu thông tin nhân viên.'),('Theo dõi thời hạn','Theo dõi hợp đồng, visa và chứng chỉ.'),('Quản lý đào tạo','Quản lý lịch và kế hoạch đào tạo.')]),('4. TimeKeeping','Giờ vào ra','#e51d25',[('Lấy dữ liệu','Tiếp nhận dữ liệu giờ vào ra.'),('Kiểm tra chấm công','Kiểm tra đi muộn, về sớm và thiếu lượt chấm công.')]),('5. Roster','Phân ca','#df8000',[('Phân ca làm việc','Thiết lập lịch làm việc cho nhân viên.'),('Quản lý suất ăn','Lập kế hoạch và điều chỉnh suất ăn.')]),('6. Attendance Record','Tổng hợp bảng công','#008e80',[('Tính công','Tổng hợp dữ liệu phục vụ tính công.'),('Bảng công tổng hợp','Xem kết quả tổng hợp công.'),('Bảng công chi tiết','Kiểm tra công theo từng ngày.')]),('7. Salary','Tiền lương','#5138d8',[('Thu nhập và khấu trừ','Quản lý các khoản thu nhập và khấu trừ.'),('Tính lương','Tính lương theo dữ liệu và chế độ áp dụng.'),('Phiếu lương','Xem kết quả tiền lương.')]),('9. Reports','Báo cáo','#64748b',[('Báo cáo nhân sự','Tổng hợp thông tin nhân sự.'),('Báo cáo chấm công','Tổng hợp kết quả chấm công.'),('Báo cáo tiền lương','Tổng hợp kết quả tiền lương.')])]
def txt(x,y,s,size=24,color='white',bold=False,anchor='middle'):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(s)}</text>'
def path(d,c,w=4,extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'
def rect(x,y,w,h,c,r=15,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'
def group(s,title,note): return f'<g class="hot" tabindex="0" role="button" aria-label="{escape(title,quote=True)}" data-title="{escape(title,quote=True)}" data-note="{escape(note,quote=True)}">{s}</g>'
def mind():
 lines=[]; nodes=[]
 for i,(n,v,c,fs) in enumerate(M):
  left=i<4; y=[130,335,545,765][i%4]; x=410 if left else 1000; edge=x+290 if left else x; cx=780 if left else 920; cy=380 if i%4<2 else 530
  lines.append(path(f'M{edge} {y} C{edge+(65 if left else -65)} {y} {cx+( -35 if left else 35)} {cy} {cx} {cy}',c,6))
  nodes.append(group(rect(x,y-50,290,100,c)+txt(x+145,y-5,n,27 if i!=5 else 23,bold=True)+txt(x+145,y+30,v,24),n,'; '.join(a for a,b in fs)))
  for j,(a,b) in enumerate(fs):
   yy=y+(j-(len(fs)-1)/2)*49; xx=58 if left else 1325; end=xx+310 if left else xx; start=x if left else x+290; mid=(end+start)/2
   lines.append(path(f'M{end} {yy} C{mid} {yy} {mid} {y} {start} {y}',c,4))
   nodes.append(group(rect(xx,yy-21,310,42,c,12,'fill-opacity=".14" stroke="'+c+'" stroke-width="1.5"')+txt(xx+155,yy+7,a,21,'#17212b',True),a,b))
 nodes.append(group(rect(720,378,260,154,'#17365d',20,'stroke="#78b5e7" stroke-width="3"')+txt(850,437,'SMILE HR',39,bold=True)+txt(850,476,'HUMAN RESOURCE',23)+txt(850,505,'MANAGEMENT',23),'SMILE HR','Tổng quan 8 phân hệ quản lý nhân sự.'))
 return '<svg viewBox="0 0 1671 896">'+''.join(lines+nodes)+'</svg>'
def flow():
 coords=[(488,119),(488,264),(488,409),(99,600),(878,600),(488,798),(488,1003),(878,1003)]
 edges=[('M633 211 V264',650,241,'Ứng viên trúng tuyển',0),('M633 356 V409',650,388,'Hồ sơ nhân sự',0),('M488 455 H244 V600',250,525,'Thông tin nhân viên',0),('M778 455 H1023 V600',829,525,'Danh sách nhân viên',0),('M633 501 V798',646,656,'Phép, nghỉ bù, ngày nghỉ',0),('M244 693 V844 H488',260,775,'Giờ vào ra thực tế',0),('M1023 693 V844 H778',845,775,'Lịch phân ca',0),('M488 482 H59 V1049 H488',79,1023,'Thông tin và chế độ lương',0),('M633 891 V1003',649,946,'Ngày công, tăng ca',0),('M778 482 H1214 V1049 H1168',1202,548,'Dữ liệu nhân sự',1),('M778 871 H1023 V1003',897,905,'Dữ liệu bảng công',1),('M778 1049 H878',782,1029,'Kết quả lương',1)]
 s='<svg viewBox="0 0 1280 1214"><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8Z" fill="#64748b"/></marker></defs>'+txt(640,45,'SMILE HR – BUSINESS PROCESS',32,'#17365d',True)+txt(640,77,'SƠ ĐỒ LIÊN KẾT NGHIỆP VỤ',18,'#64748b')
 for i,(d,x,y,t,dash) in enumerate(edges):
  label=txt(x,y,t,14 if i==11 else 17,'#334155',False,'start'); label=f'<g transform="rotate(90 {x} {y})">{label}</g>' if i==9 else label
  s+=group(path(d,'#64748b',2.5,'marker-end="url(#arrow)" '+('stroke-dasharray="9 7"' if dash else ''))+path(d,'transparent',18)+label,t,'Quan hệ nghiệp vụ minh họa: '+t+'. Chưa xác minh cơ chế truyền tự động.')
 for i,(x,y) in enumerate(coords):
  n,v,c,fs=M[i]; s+=group(rect(x,y,290,92,c,17)+txt(x+145,y+38,n,22 if i==5 else 26,bold=True)+txt(x+145,y+67,v,20),n,'; '.join(a for a,b in fs))
 return s+path('M290 1155 H343','#64748b',3)+txt(356,1161,'Liên kết nghiệp vụ',18,'#334155',False,'start')+path('M686 1155 H739','#64748b',3,'stroke-dasharray="9 7"')+txt(752,1161,'Dữ liệu báo cáo',18,'#334155',False,'start')+'</svg>'
CSS='''body{margin:0;font-family:Segoe UI,Arial,sans-serif;background:white;color:#17365d}*{box-sizing:border-box}.bar{display:flex;justify-content:center;align-items:center;gap:10px;padding:8px;flex-wrap:wrap}button{background:#17365d;color:white;border:0;border-radius:6px;padding:8px 14px;cursor:pointer}#viewport{overflow:auto}svg{display:block;width:100%;height:auto}.hot{cursor:pointer;outline:none}.hot:hover rect,.hot:focus rect{stroke:#17365d;stroke-width:3}.tip{position:fixed;z-index:10;max-width:min(320px,90vw);background:#1e293b;color:white;padding:12px 16px;border-radius:8px;box-shadow:0 4px 18px #0003;pointer-events:none;font-size:14px;line-height:1.5}.tip strong{display:block;margin-bottom:5px;color:#bfdbfe}.note{padding:12px 16px;background:#f1f5f9;font-size:14px}.hot text{pointer-events:none}'''
JS='''const svg=document.querySelector('svg'),tip=document.querySelector('.tip'),detail=document.querySelector('.note');let zoom=100;function scale(n){zoom=Math.max(60,Math.min(300,n));svg.style.width=zoom+'%';document.querySelector('#level').textContent=zoom+'%';}function show(el,x,y){tip.replaceChildren();let b=document.createElement('strong');b.textContent=el.dataset.title;tip.append(b,document.createTextNode(el.dataset.note));tip.hidden=false;tip.style.left=Math.max(4,Math.min(x+12,innerWidth-tip.offsetWidth-4))+'px';tip.style.top=Math.max(4,Math.min(y+12,innerHeight-tip.offsetHeight-4))+'px';}function hide(){tip.hidden=true;}document.querySelectorAll('.hot').forEach(el=>{el.addEventListener('pointerenter',e=>show(el,e.clientX,e.clientY));el.addEventListener('pointermove',e=>show(el,e.clientX,e.clientY));el.addEventListener('pointerleave',hide);el.addEventListener('focus',()=>{let r=el.getBoundingClientRect();show(el,r.left,r.bottom);});el.addEventListener('blur',hide);function select(){detail.textContent=el.dataset.title+' — '+el.dataset.note;}el.addEventListener('click',select);el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();select();}if(e.key==='Escape')hide();});});document.querySelector('#minus').onclick=()=>scale(zoom-20);document.querySelector('#plus').onclick=()=>scale(zoom+20);document.querySelector('#reset').onclick=()=>{scale(100);document.querySelector('#viewport').scrollTo(0,0);};'''
def page(svg,title): return '<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+CSS+'</style><body><div class="bar"><button id="minus">−</button><span id="level">100%</span><button id="plus">+</button><button id="reset">Khôi phục</button><span>Di chuột hoặc nhấn để xem ghi chú</span></div><div id="viewport">'+svg+'</div><div class="note" aria-live="polite">Chọn một ô hoặc đường nối để xem giải thích.</div><div class="tip" hidden></div><script>'+JS+'</script></body></html>'
old=template.read_text(encoding='utf-8-sig'); new=old
for id,name,title,height in [('function-map','function_map','01. Sơ đồ chức năng SMILE HR',650),('business-flow','business_flow','02. Quy trình nghiệp vụ SMILE HR',1050)]:
 pattern=r'<section\b[^>]*\bid=["\']'+id+r'["\'][^>]*>.*?</section>'
 replacement=f'<section id="{id}" class="panel"><h2>{title}</h2><p>Di chuột hoặc nhấn vào từng ô để xem ghi chú.</p><iframe src="{name}.html" title="{title}" style="display:block;width:100%;height:{height}px;border:1px solid #e2e8f0;border-radius:10px;background:white" loading="lazy"></iframe><div class="diagram-actions"><a href="{name}.html" target="_blank" rel="noopener">Mở toàn màn hình</a></div></section>'
 new,count=re.subn(pattern,lambda _:replacement,new,flags=re.S)
 if count!=1: raise SystemExit('Cannot locate section '+id+'; no files changed.')
app=(ROOT/'app.py').read_text(encoding='utf-8-sig')
if re.search(r'^\s*create_(?:function_map|business_flow)\s*\(',app,re.M): raise SystemExit('Remove old create_function_map/create_business_flow calls in app.py first; no files changed.')
backup=ROOT/('diagram_backup_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'));backup.mkdir();shutil.copy2(template,backup/'index.html')
for name,svg in [('function_map',mind()),('business_flow',flow())]:
 p=ROOT/'docs'/f'{name}.html';p.parent.mkdir(exist_ok=True)
 if p.exists():shutil.copy2(p,backup/p.name)
 p.write_text(page(svg,name),encoding='utf-8')
template.write_text(new,encoding='utf-8');print('OK. Backup:',backup.name);print('Now run app.py and preview docs.')
