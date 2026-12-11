let tempChart, humidityChart;
const $ = id => document.getElementById(id);
async function getJSON(url, options){const r=await fetch(url,options);if(!r.ok)throw new Error((await r.json()).error||"Error de servidor");return r.json()}
function makeChart(id,label,color,labels,data){return new Chart($(id),{type:"line",data:{labels,datasets:[{label,data,borderColor:color,backgroundColor:color+"22",fill:true,tension:.3}]},options:{responsive:true,plugins:{legend:{labels:{color:"#dce8f5"}}},scales:{x:{ticks:{color:"#9eb2c8"}},y:{ticks:{color:"#9eb2c8"}}}}})}
async function refresh(){
 const rows=await getJSON("/api/measurements?limit=30"), stats=await getJSON("/api/statistics"), latest=rows[rows.length-1];
 $("count").textContent=stats.count;
 if(latest){$("temperature").textContent=latest.temperature+" °C";$("humidity").textContent=latest.humidity+" %";$("temp-state").textContent=latest.temperature>28?"Temperatura elevada":"Temperatura dentro del rango simulado";$("humidity-state").textContent=latest.humidity>65?"Humedad elevada":"Humedad dentro del rango simulado";$("updated").textContent="Última lectura: "+latest.measured_at}
 const labels=rows.map(x=>new Date(x.measured_at).toLocaleTimeString());
 const t=rows.map(x=>x.temperature),h=rows.map(x=>x.humidity);
 if(tempChart){tempChart.data.labels=labels;tempChart.data.datasets[0].data=t;tempChart.update()}else tempChart=makeChart("tempChart","Temperatura","#39cbb4",labels,t);
 if(humidityChart){humidityChart.data.labels=labels;humidityChart.data.datasets[0].data=h;humidityChart.update()}else humidityChart=makeChart("humidityChart","Humedad","#63a9f4",labels,h);
 $("history").innerHTML=rows.slice().reverse().map(x=>`<tr><td>${x.id}</td><td>${x.temperature} °C</td><td>${x.humidity} %</td><td>${x.measured_at}</td><td>${x.source}</td></tr>`).join("");
}
$("new-reading").addEventListener("click",async()=>{try{await getJSON("/api/measurements",{method:"POST",headers:{"Content-Type":"application/json"},body:"{}"});await refresh()}catch(e){alert(e.message)}});
refresh().catch(e=>console.error(e));
setInterval(()=>refresh().catch(console.error),10000);
