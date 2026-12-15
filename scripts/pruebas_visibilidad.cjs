// Regresión del código real de la demo, sin navegador ni dependencias.
"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),vm=require("node:vm");
const html=fs.readFileSync(path.join(__dirname,"../07-visualizaciones/prototipo.html"),"utf8");
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const marker='option($("category"),"","Selecciona categoría");';
assert.equal(script.split(marker).length,2);
function element(){return {children:[],textContent:"",value:"",append(...n){this.children.push(...n)},replaceChildren(...n){this.children=n},setAttribute(){}}}
const elements=new Map();
const context=vm.createContext({console,document:{getElementById(id){if(!elements.has(id))elements.set(id,element());return elements.get(id)},createElement:element}});
vm.runInContext(script.split(marker)[0],context);
const run=s=>vm.runInContext(s,context);
const catalog=JSON.parse(run("JSON.stringify(catalog)"));
assert.equal(catalog.length,10);
assert.equal(catalog.reduce((n,c)=>n+c.subs.length,0),49);
const reserved=new Set([
 "Alumbrado público|cables expuestos",
 "Medio ambiente|basureros clandestinos","Medio ambiente|quema de residuos","Medio ambiente|árboles caídos","Medio ambiente|contaminación de ríos o quebradas",
 "Espacios públicos|grafitis vandálicos",
 "Bienestar animal|Animales abandonados","Bienestar animal|maltrato animal","Bienestar animal|animales peligrosos en vía pública","Bienestar animal|necesidad de campañas de esterilización",
 "Seguridad ciudadana|Lotes baldíos inseguros","Seguridad ciudadana|alumbrado insuficiente en zonas de riesgo","Seguridad ciudadana|cámaras de vigilancia dañadas","Seguridad ciudadana|puntos con alta incidencia delictiva",
 "Transporte público|problemas de seguridad en estaciones"
]);
let tested=0;
catalog.forEach((c,ci)=>c.subs.forEach((s,si)=>{
 for(const kind of ["Incidencia","Denuncia","Propuesta ciudadana"]){
   assert.equal(run("sensitive("+JSON.stringify({kind,category:ci,sub:si})+")"),kind==="Denuncia"||reserved.has(c.name+"|"+s),c.name+"/"+s+"/"+kind);
   tested++;
 }
}));
for(const r of [null,{}, {kind:"Incidencia",category:-1,sub:0},{kind:"Incidencia",category:0,sub:-1},{kind:"Incidencia",category:999,sub:0},{kind:"Incidencia",category:0,sub:999},{kind:"Otro",category:0,sub:0},{kind:"Incidencia",category:"0",sub:0}]){
 assert.equal(run("sensitive("+JSON.stringify(r)+")"),true,"Valor desconocido o incompleto");tested++;
}
run('catalog[0].subs.push("Subcategoría futura sin autorización")');
assert.equal(run('sensitive({kind:"Incidencia",category:0,sub:6})'),true);
run("catalog[0].subs.pop()");tested++;
run("reports.clear();seq=0;seeds.forEach(r=>addReport(r));zone='B2'");
assert.equal(run("publicReports().length"),4);
const safe={category:1,sub:0,kind:"Incidencia",location:"B2",description:"Ejemplo ficticio",risk:1,impact:1,age:0,step:0};
const protectedRecords=[{...safe,category:3,sub:1},{...safe,category:3,sub:5,kind:"Propuesta ciudadana"},{...safe,category:8,sub:3},{...safe,category:4,sub:5},{...safe,kind:"Denuncia"}];
const ids=protectedRecords.map(r=>run("addReport("+JSON.stringify(r)+").code"));
const visible=run("addReport("+JSON.stringify(safe)+").code");
assert.equal(run("publicReports().length"),5);
for(const r of protectedRecords)assert.equal(run("matches("+JSON.stringify(r)+").length"),0);
assert.equal(run("matches("+JSON.stringify(safe)+").length"),2);
run("renderMap();stats()");
assert.equal(Number(elements.get("total").textContent),5);
assert.equal(Number(elements.get("open").textContent),4);
assert.equal(Number(elements.get("closed").textContent),1);
const mapText=elements.get("mapList").children.map(x=>x.textContent).join("\n");
assert.ok(mapText.includes(visible));
for(const id of ids)assert.ok(!mapText.includes(id),"Reservado no debe aparecer");
assert.ok(ids.every(id=>run("reports.has("+JSON.stringify(id)+")")));
console.log("Regresión OK: "+tested+" combinaciones y valores límite; mapa, conteos, coincidencias y consulta local con DOM mínimo.");
