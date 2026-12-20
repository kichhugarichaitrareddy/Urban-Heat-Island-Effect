const sample = [
{Date:"2024-05-01",Location:"Hyderabad Urban",Area_Type:"Urban",Temperature_C:42.5,Vegetation_Index:.20},
{Date:"2024-05-01",Location:"Hyderabad Rural",Area_Type:"Rural",Temperature_C:36.2,Vegetation_Index:.75},
{Date:"2024-05-02",Location:"Hyderabad Urban",Area_Type:"Urban",Temperature_C:43.1,Vegetation_Index:.18},
{Date:"2024-05-02",Location:"Hyderabad Rural",Area_Type:"Rural",Temperature_C:35.8,Vegetation_Index:.80},
{Date:"2024-05-03",Location:"Hyderabad Urban",Area_Type:"Urban",Temperature_C:41.8,Vegetation_Index:.25},
{Date:"2024-05-03",Location:"Hyderabad Rural",Area_Type:"Rural",Temperature_C:36.5,Vegetation_Index:.72},
{Date:"2024-05-04",Location:"Hyderabad Urban",Area_Type:"Urban",Temperature_C:44.0,Vegetation_Index:.15},
{Date:"2024-05-04",Location:"Hyderabad Rural",Area_Type:"Rural",Temperature_C:37.0,Vegetation_Index:.70}
];
let data=[...sample], charts={};
const avg=a=>a.length?a.reduce((s,x)=>s+x,0)/a.length:0;
const fmt=n=>Number(n).toFixed(2);
function chart(id,config){if(charts[id])charts[id].destroy();charts[id]=new Chart(document.getElementById(id),config)}
function render(){
 const urban=data.filter(x=>String(x.Area_Type).toLowerCase()==="urban"), rural=data.filter(x=>String(x.Area_Type).toLowerCase()==="rural");
 const u=avg(urban.map(x=>+x.Temperature_C)),r=avg(rural.map(x=>+x.Temperature_C)),uhi=u-r;
 document.getElementById('urbanKpi').textContent=fmt(u)+'°C';document.getElementById('ruralKpi').textContent=fmt(r)+'°C';document.getElementById('uhiKpi').textContent=fmt(uhi)+'°C';document.getElementById('countKpi').textContent=data.length;
 const common={responsive:true,maintainAspectRatio:false,plugins:{legend:{labels:{usePointStyle:true,boxWidth:7,font:{size:10}}}},scales:{x:{grid:{display:false},ticks:{font:{size:9}}},y:{grid:{color:'#edf1f4'},ticks:{font:{size:9}}}}};
 chart('barChart',{type:'bar',data:{labels:['Urban','Rural'],datasets:[{data:[u,r],backgroundColor:['#ed875f','#36a69d'],borderRadius:6,barThickness:55}]},options:{...common,plugins:{legend:{display:false}},scales:{...common.scales,y:{...common.scales.y,title:{display:true,text:'Temperature (°C)'}}}}});
 const dates=[...new Set(data.map(x=>x.Date))].sort();
 chart('lineChart',{type:'line',data:{labels:dates,datasets:[{label:'Urban',data:dates.map(d=>avg(urban.filter(x=>x.Date===d).map(x=>+x.Temperature_C))),borderColor:'#ed875f',backgroundColor:'#ed875f',tension:.3,spanGaps:true},{label:'Rural',data:dates.map(d=>avg(rural.filter(x=>x.Date===d).map(x=>+x.Temperature_C))),borderColor:'#36a69d',backgroundColor:'#36a69d',tension:.3,spanGaps:true}]},options:common});
 chart('scatterChart',{type:'scatter',data:{datasets:[{label:'Urban',data:urban.map(x=>({x:+x.Vegetation_Index,y:+x.Temperature_C})),backgroundColor:'#ed875f'},{label:'Rural',data:rural.map(x=>({x:+x.Vegetation_Index,y:+x.Temperature_C})),backgroundColor:'#36a69d'}]},options:{...common,scales:{x:{title:{display:true,text:'Vegetation index'},grid:{color:'#edf1f4'}},y:{title:{display:true,text:'Temperature (°C)'},grid:{color:'#edf1f4'}}}}});
 const max=Math.max(...data.map(x=>+x.Temperature_C),1);
 document.getElementById('distribution').innerHTML=[{name:'Urban',v:u,c:'#ed875f'},{name:'Rural',v:r,c:'#36a69d'}].map(x=>`<div class="dist-col"><div class="dist-bar" style="height:${Math.max(8,x.v/max*135)}px;background:${x.c}"></div><label>${x.name}<br>${fmt(x.v)}°C</label></div>`).join('');
 const locations=[...new Set(data.map(x=>x.Location))], heat=document.getElementById('heatmap');
 heat.innerHTML=locations.map(loc=>data.filter(x=>x.Location===loc).sort((a,b)=>a.Date.localeCompare(b.Date)).map(x=>{let t=+x.Temperature_C;let intensity=Math.max(0,Math.min(1,(t-30)/20));return `<div class="heat-cell" title="${loc} · ${x.Date}" style="background:rgba(237,135,95,${.12+intensity*.55})">${fmt(t)}°</div>`}).join('')).join('');
 document.getElementById('insight').textContent=`In the current dataset, average urban temperature is ${fmt(u)}°C and average rural temperature is ${fmt(r)}°C. The calculated Urban Heat Island Intensity is ${fmt(uhi)}°C (urban mean − rural mean). These results describe the uploaded dataset and are not a live weather forecast.`;
 document.getElementById('dataRows').innerHTML=data.map(x=>`<tr><td>${x.Date}</td><td>${x.Location}</td><td><span class="area ${x.Area_Type}">${x.Area_Type}</span></td><td>${fmt(+x.Temperature_C)}°C</td><td>${fmt(+x.Vegetation_Index)}</td></tr>`).join('');
 document.getElementById('tableCaption').textContent=`Showing ${data.length} observation records`;
}
document.getElementById('csvFile').addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;Papa.parse(f,{header:true,skipEmptyLines:true,complete:r=>{const required=['Date','Location','Area_Type','Temperature_C','Vegetation_Index'];if(!required.every(k=>r.meta.fields.includes(k))){document.getElementById('uploadStatus').textContent='CSV missing one or more required columns.';return}const parsed=r.data.filter(x=>required.every(k=>x[k]!==undefined&&x[k]!=='')).map(x=>({...x,Temperature_C:+x.Temperature_C,Vegetation_Index:+x.Vegetation_Index})).filter(x=>Number.isFinite(x.Temperature_C)&&Number.isFinite(x.Vegetation_Index));if(!parsed.length){document.getElementById('uploadStatus').textContent='No valid records found.';return}data=parsed;render();document.getElementById('uploadStatus').textContent=`Loaded ${data.length} records from ${f.name}.`}})});
document.getElementById('resetBtn').addEventListener('click',()=>{data=[...sample];document.getElementById('csvFile').value='';document.getElementById('uploadStatus').textContent='Using the included sample dataset.';render()});
render();