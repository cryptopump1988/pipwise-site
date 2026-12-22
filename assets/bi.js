
(function(){
var W=['W1','W2','W3','W4','W5','W6','W7','W8','W9','W10','W11','W12'];
var D={
store:{t:'Northfield Outdoor · online store',p:'Last 12 weeks · updated daily',
 k:[['Revenue','$48,210','▲ 12.4% vs prior 12 wks',1],['Orders','1,034','▲ 9.0%',1],['Avg order value','$46.60','▲ 3.1%',1],['Ad cost per order','$6.40','▼ 3.2% (better)',1]],
 l:{n:'Weekly revenue ($)',a:[3100,3300,3250,3600,3550,3900,3800,4200,4300,4500,4700,5010],b:[2900,2950,3000,3100,3050,3200,3150,3300,3350,3400,3450,3500],la:'This year',lb:'Last year'},
 bar:{n:'Profit by category ($)',x:['Jackets','Boots','Packs','Tents','Accessories'],v:[6200,4800,3900,2100,1700]},
 tb:{h:['Product','Units','Revenue','Margin'],r:[['Trail jacket','212','$12,720','41%'],['Hiking boot','168','$11,760','36%'],['35L pack','151','$7,550','44%'],['2-person tent','37','$5,180','29%']]},
 note:['Revenue is up 12.4%, driven by jackets (cold snap in weeks 9-12).','Tents earn the lowest margin (29%) but take 18% of ad spend: move budget to packs.','41% of customers bought again within 90 days; a win-back email to the other 59% is the cheapest growth lever.']},
clinic:{t:'Riverside Physio · 3 clinics',p:'Last 12 weeks · updated daily',
 k:[['Appointments','2,418','▲ 7.6%',1],['Utilisation','82%','▲ 4 pts',1],['No-show rate','6.1%','▼ 1.8 pts (better)',1],['New patients','312','▲ 11.0%',1]],
 l:{n:'Weekly appointments',a:[180,188,192,196,201,198,205,207,210,214,212,215],b:[176,180,178,184,186,185,190,188,192,194,193,196],la:'This year',lb:'Last year'},
 bar:{n:'Utilisation by clinic (%)',x:['Kilkenny','Carlow','Waterford'],v:[88,81,74]},
 tb:{h:['Clinician','Sessions','Rebook rate','Rating'],r:[['Clinician A','412','72%','4.9'],['Clinician B','388','68%','4.8'],['Clinician C','351','61%','4.7'],['Clinician D','296','58%','4.9']]},
 note:['Waterford runs at 74% utilisation: Tuesday and Thursday afternoons are the gap.','No-shows fell from 7.9% to 6.1% since deposits went live at booking.','Rebooking after the first session is the biggest lever: every 5 points adds about 40 appointments a month.']},
rest:{t:'Harbour Kitchen · 4 restaurants',p:'Last 12 weeks · updated daily',
 k:[['Sales','$186,400','▲ 5.2%',1],['Covers','9,870','▲ 3.9%',1],['Avg spend per cover','$18.90','▲ 1.3%',1],['Food cost','31.8%','▲ 1.1 pts (worse)',0]],
 l:{n:'Weekly sales ($)',a:[14200,14800,15100,15000,15600,15900,15400,16100,16300,16600,16800,16900],b:[14000,14300,14500,14600,14800,15000,14900,15200,15300,15500,15600,15700],la:'This year',lb:'Last year'},
 bar:{n:'Sales by site ($k)',x:['Quay St','Market Sq','Station Rd','Old Town'],v:[58,49,44,35]},
 tb:{h:['Dish','Sold','Sales','Food cost'],r:[['Fish & chips','2,140','$34,240','28%'],['Smash burger','1,860','$27,900','33%'],['Seafood chowder','1,210','$14,520','38%'],['Steak frites','640','$15,360','41%']]},
 note:['Food cost rose 1.1 points, mostly from the chowder and steak (38% and 41%).','Old Town sells 40% less than Quay St on the same menu; weekday lunch is the gap.','Delivery orders grew 18% but carry 30% platform fees: push direct online ordering.']},
agency:{t:'Client report · Bright Dental (prepared by your agency)',p:'Last 12 weeks · white-label',
 k:[['Leads','486','▲ 21.0%',1],['Cost per lead','$14.20','▼ 9.5% (better)',1],['Booked consults','173','▲ 16.0%',1],['Return on ad spend','4.6x','▲ 0.7x',1]],
 l:{n:'Weekly leads',a:[30,32,35,34,38,40,39,42,44,45,47,50],b:[26,27,28,29,30,31,30,32,33,34,35,36],la:'This period',lb:'Previous period'},
 bar:{n:'Leads by channel',x:['Google Ads','Meta','Organic','Referral'],v:[212,138,94,42]},
 tb:{h:['Campaign','Spend','Leads','Cost/lead'],r:[['Implants · search','$2,410','126','$19.13'],['Whitening · Meta','$1,380','118','$11.69'],['Emergency · search','$1,120','86','$13.02'],['Brand · search','$310','64','$4.84']]},
 note:['Leads up 21% with 9.5% lower cost per lead after the landing page change in week 6.','Implants bring the most valuable leads despite the highest cost per lead: keep budget.','Organic leads (94) are growing; two local blog posts a month would compound this.']}
};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(v){return v>=1000?(v/1000).toFixed(v>=10000?0:1)+'k':v}
function line(o){var w=640,h=220,pl=44,pb=26,pt=10,all=o.a.concat(o.b),mx=Math.max.apply(0,all)*1.05,mn=Math.min.apply(0,all)*.9;
 function X(i){return pl+i*(w-pl-10)/(o.a.length-1)}function Y(v){return pt+(h-pt-pb)*(1-(v-mn)/(mx-mn))}
 var g='';for(var t=0;t<=3;t++){var v=mn+(mx-mn)*t/3,y=Y(v);g+='<line x1="'+pl+'" x2="'+w+'" y1="'+y+'" y2="'+y+'" stroke="#232A33"/><text x="'+(pl-8)+'" y="'+(y+4)+'" fill="#848E9C" font-size="11" text-anchor="end">'+fmt(Math.round(v))+'</text>'}
 W.forEach(function(l,i){if(i%2==0)g+='<text x="'+X(i)+'" y="'+(h-6)+'" fill="#848E9C" font-size="11" text-anchor="middle">'+l+'</text>'});
 var pa=o.a.map(function(v,i){return X(i)+','+Y(v)}).join(' '),pb2=o.b.map(function(v,i){return X(i)+','+Y(v)}).join(' ');
 var area='M'+X(0)+','+(h-pb)+' L'+pa.split(' ').join(' L')+' L'+X(o.a.length-1)+','+(h-pb)+'Z';
 return '<svg viewBox="0 0 '+w+' '+h+'" role="img" aria-label="'+esc(o.n)+'">'+g+'<path d="'+area+'" fill="rgba(77,124,255,.12)"/><polyline points="'+pb2+'" fill="none" stroke="#7C818D" stroke-width="2" stroke-dasharray="5 4"/><polyline points="'+pa+'" fill="none" stroke="#4D7CFF" stroke-width="2.5"/></svg><div class="leg"><span><b style="background:#4D7CFF"></b>'+esc(o.la)+'</span><span><b style="background:#7C818D"></b>'+esc(o.lb)+'</span></div>'}
function bars(o){var w=420,rh=34,h=o.x.length*rh+6,mx=Math.max.apply(0,o.v),lw=96,s='';
 o.x.forEach(function(l,i){var bw=(w-lw-56)*o.v[i]/mx,y=i*rh+4;s+='<text x="0" y="'+(y+18)+'" fill="#A0A7B1" font-size="12.5">'+esc(l)+'</text><rect x="'+lw+'" y="'+(y+5)+'" width="'+bw+'" height="18" rx="4" fill="'+(i==0?'#4D7CFF':'#3A4350')+'"/><text x="'+(lw+bw+8)+'" y="'+(y+18)+'" fill="#EAECEF" font-size="12.5">'+o.v[i].toLocaleString('en-US')+'</text>'});
 return '<svg viewBox="0 0 '+w+' '+h+'" role="img" aria-label="'+esc(o.n)+'">'+s+'</svg>'}
function render(id){var d=D[id],h='<div class="dh"><h2>'+esc(d.t)+'</h2><span>'+esc(d.p)+'</span></div><div class="kpis">';
 d.k.forEach(function(k){h+='<div class="k"><small>'+esc(k[0])+'</small><b>'+esc(k[1])+'</b><em class="'+(k[3]?'up':'dn')+'">'+esc(k[2])+'</em></div>'});
 h+='</div><div class="grid2"><div class="cardx"><h3>'+esc(d.l.n)+'<i>12 weeks</i></h3>'+line(d.l)+'</div><div class="cardx"><h3>'+esc(d.bar.n)+'</h3>'+bars(d.bar)+'</div></div><div class="grid2"><div class="cardx" style="overflow-x:auto"><h3>Top lines</h3><table><thead><tr>';
 d.tb.h.forEach(function(c,i){h+='<th'+(i?' class="n"':'')+'>'+esc(c)+'</th>'});h+='</tr></thead><tbody>';
 d.tb.r.forEach(function(r){h+='<tr>'+r.map(function(c,i){return '<td'+(i?' class="n"':'')+'>'+esc(c)+'</td>'}).join('')+'</tr>'});
 h+='</tbody></table></div><div class="cardx notex"><h3>Analyst note</h3><ul>'+d.note.map(function(n){return '<li>'+esc(n)+'</li>'}).join('')+'</ul></div></div>';
 document.getElementById('dash').innerHTML=h}
var tb=document.querySelectorAll('#tabs button');
tb.forEach(function(b){b.addEventListener('click',function(){tb.forEach(function(x){x.setAttribute('aria-selected','false')});b.setAttribute('aria-selected','true');render(b.dataset.d);try{history.replaceState(null,'','#'+b.dataset.d)}catch(e){}})});
var start=(location.hash||'').slice(1);if(!D[start])start='store';
tb.forEach(function(b){b.setAttribute('aria-selected',b.dataset.d===start?'true':'false')});render(start);
})();
