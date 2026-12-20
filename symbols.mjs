// Original 32-unit line symbols, generated from semantic names only.
import {writeFileSync,readdirSync} from "node:fs";
const badge="M2 22L16 4 30 22 16 16Z M9 25L16 22 23 25 M13 29H19";
const shapes=[
 [/light|lamp/, "M15 7Q0 7 6 24H15Z M20 10L29 6 M20 16H30 M20 22L29 26"],
 [/shield|security|law/, "M16 3L28 8V15Q28 23 16 29Q4 23 4 15V8Z M10 15L14 19 22 11"],
 [/power|engine/, "M16 2V16 M10 7A11 11 0 1 0 22 7"],
 [/door|lock/, "M5 28H27V6H5Z M16 7V27 M11 15V18 M21 15V18"],
 [/fuel|water|oxygen/, "M16 3Q6 15 6 19A10 10 0 0 0 26 19Q26 15 16 3Z M11 19Q11 23 15 24"],
 [/gear|landing/, "M6 5H26 M16 5V18 M10 22A6 6 0 1 0 22 22A6 6 0 1 0 10 22 M3 29H29"],
 [/weapon|aim|target/, "M6 16A10 10 0 1 0 26 16A10 10 0 1 0 6 16 M16 2V11 M16 21V30 M2 16H11 M21 16H30"],
 [/warning|hazard|alert|danger/, "M16 3L30 28H2Z M16 12V18 M16 23V24"],
 [/ping|scan|radar|comm/, "M4 16A12 12 0 1 0 16 4 M16 16L27 5 M10 16A6 6 0 1 0 16 10"],
 [/health|medic/, "M12 4H20V12H28V20H20V28H12V20H4V12H12Z"],
 [/emote|player|seat|pilot/, "M10 9A6 6 0 1 0 22 9A6 6 0 1 0 10 9 M4 29Q4 20 16 20T28 29"],
 [/speed|boost|thrust/, "M3 25L15 16 3 7 M15 25L27 16 15 7"],
 [/map|nav|location/, "M3 8L12 4 20 8 29 4V24L20 28 12 24 3 28Z M12 4V24 M20 8V28"],
 [/contract|mission/, "M6 4H26V28H6Z M11 10H21 M11 16H21 M11 22H16"],
 [/mine|mining|salvage/, "M3 14L10 5H22L29 14 16 28Z M3 14H29 M10 14L16 28 22 14"]
];
function draw(path,d){writeFileSync(path,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="${d}"/></svg>`)}
draw("tools/brand/stardeck_emblem.svg",badge);
for(const p of readdirSync("tools/sc-icons",{recursive:true})) if(p.endsWith(".svg"))draw("tools/sc-icons/"+p,shapes.find(([r])=>r.test(p.toLowerCase()))?.[1]??badge);
// Manufacturer codes in a small 3x5 face, replacing trademarks.
const letters={A:"25755",B:"65656",C:"34443",D:"65556",E:"74647",F:"74644",G:"34553",H:"55755",I:"72227",J:"11152",K:"55655",L:"44447",M:"57755",N:"57775",O:"25552",P:"65644",Q:"25573",R:"65655",S:"34216",T:"72222",U:"55557",V:"55552",W:"55775",X:"55255",Y:"55222",Z:"71247"};
for(const p of readdirSync("tools/sc-icons/11-makers")) if(p.endsWith(".svg")){
 const code=p.split("__")[0].toUpperCase();
 let body="";
 [...code].forEach((c,i)=>[...letters[c]].forEach((v,y)=>{for(let x=0;x<3;x++)if(v&(4>>x))body+=`M${i*4+x} ${y}h1v1h-1Z`}));
 writeFileSync("tools/sc-icons/11-makers/"+p,`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${4*code.length-1} 5"><path fill="#8fdaf0" d="${body}"/></svg>`)
}
writeFileSync("tools/sc-icons/3-ship/ship_status__ui_icon_vehicle_ship.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><polygon fill="#ffffff" points="32,2 60,54 37,44 32,59 27,44 4,54"/></svg>');
import {readFileSync} from "node:fs";
for(const p of readdirSync("tools/sc-icons/11-makers")){
 const f="tools/sc-icons/11-makers/"+p;
 let s=readFileSync(f,"utf8").replace('15 5"><path','15 10"><path transform="scale(1 2)"');
 if(p.startsWith('rsi__'))s=s.replace('M10 0h1v1','M10 0h1v1.5');
 writeFileSync(f,s);
}
writeFileSync("tools/sc-icons/9-law/crimestat__icon_common_status_widget_crime_advocacy.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><path fill="none" stroke="currentColor" stroke-width="4" d="M32 4L58 13V31Q58 44 32 60Q6 44 6 31V13Z"/></svg>');
