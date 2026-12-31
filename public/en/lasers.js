// Lasers du commerce : marque, modèle, puissance optique (W), type, surface de travail (mm). Relevé en décembre 2026.
window.LASERS=[
['f2-12','Creality','Falcon2 12 W',12,'d',400,415],['f2-22','Creality','Falcon2 22 W',22,'d',400,415],['f2-40','Creality','Falcon2 40 W',40,'d',400,415],
['f2p-22','Creality','Falcon2 Pro 22 W',22,'d',400,415],['f2p-40','Creality','Falcon2 Pro 40 W',40,'d',400,415],['f2p-60','Creality','Falcon2 Pro 60 W',60,'d',400,400],
['fa1','Creality','Falcon A1 10 W',10,'d',381,305],['fa1p','Creality','Falcon A1 Pro 20 W',20,'d',358,268],
['xs1-10','xTool','S1 10 W',10,'d',498,319],['xs1-20','xTool','S1 20 W',20,'d',498,319],['xs1-40','xTool','S1 40 W',40,'d',498,319],
['xm2-10','xTool','M2 10 W',10,'d',426,320],['xm2-20','xTool','M2 20 W',20,'d',426,320],['xmu-10','xTool','M1 Ultra 10 W',10,'d',300,300],['xmu-20','xTool','M1 Ultra 20 W',20,'d',300,300],
['xd1-10','xTool','D1 Pro 10 W',10,'d',430,390],['xd1-20','xTool','D1 Pro 20 W',20,'d',430,390],
['xp2s','xTool','P2 / P2S 55 W CO2',55,'c',600,305],['xx1','xTool','X1 55 W CO2',55,'c',615,320],['xp3','xTool','P3 80 W CO2',80,'c',915,458],
['wvi-10','WeCreat','Vista 10 W',10,'d',414,290],['wv-20','WeCreat','Vision 20 W',20,'d',420,290],['wvp-45','WeCreat','Vision Pro 45 W',45,'d',500,320],
['ss-11','Sculpfun','S30 Ultra 11 W',11,'d',600,600],['ss-22','Sculpfun','S30 Ultra 22 W',22,'d',600,600],['ss-33','Sculpfun','S30 Ultra 33 W',33,'d',600,600],
['ol-10','Ortur','Laser Master 3 10 W',10,'d',400,400],['ol-20','Ortur','Laser Master 3 20 W',20,'d',400,380],['ol-40','Ortur','Laser Master 3 40 W',40,'d',400,380],
['as-20','Atomstack','A20 Pro V2 20 W',20,'d',400,365],['as-24','Atomstack','A24 Ultra 24 W',24,'d',365,305],['as-48','Atomstack','A40 Pro V2 48 W',48,'d',385,385],['as-k','Atomstack','Kraft 20 W',20,'d',498,320],['as-h','Atomstack','Hurricane 55 W CO2',55,'c',497,299],
['lr-10','Longer','Ray5 10 W',10,'d',400,400],['lr-20','Longer','Ray5 20 W',20,'d',375,365],['lb-20','Longer','B1 20 W',20,'d',450,440],['lb-30','Longer','B1 30 W',30,'d',450,440],
['ac2-10','Acmer','P2 10 W',10,'d',420,400],['ac2-20','Acmer','P2 20 W',20,'d',420,400],['ac2-33','Acmer','P2 33 W',33,'d',420,400],['ac3-24','Acmer','P3 24 W',24,'d',400,390],['ac3-48','Acmer','P3 48 W',48,'d',400,390],['acs2','Acmer','S2 12 W',12,'d',300,300],
['al-10','AlgoLaser','DIY Kit MK2 10 W',10,'d',400,400],['al-20','AlgoLaser','Alpha MK2 20 W',20,'d',400,410],['al-40','AlgoLaser','Alpha MK2 40 W',40,'d',400,386],
['ct1','Creality','Falcon T1 5 W UV',5,'u',175,175],['cmo-5','ComMarker','Omni 1 5 W UV',5,'u',150,150],['cmo-10','ComMarker','Omni 1 10 W UV',10,'u',150,150],['cmx-6','ComMarker','Omni X 6 W UV',6,'u',150,150],['cmx-12','ComMarker','Omni X 12 W UV',12,'u',150,150],['xf2u','xTool','F2 Ultra UV 5 W',5,'u',200,200,'non'],
['cmb4','ComMarker',"B4 20 W fiber",20,'f',110,110],['cmb6-20','ComMarker',"B6 MOPA 20 W fiber",20,'f',150,150],['cmb6-60','ComMarker',"B6 MOPA 60 W fiber",60,'f',150,150],['xf1u','xTool',"F1 Ultra, fiber 20 W",20,'f',220,220],['xf2m','xTool',"F2 Ultra, fiber MOPA 60 W",60,'f',220,220],['ssi','Sculpfun',"Iris MOPA 20 W fiber",20,'f',110,110],
['gw-g2-110','Gweike',"G2 20 W fiber, lentille 110",20,'f',110,110],['gw-g2-150','Gweike',"G2 20 W fiber, lentille 150",20,'f',150,150],['gw-g2p-110','Gweike',"G2 Pro 30 W fiber, lentille 110",30,'f',110,110],['gw-g2p-150','Gweike',"G2 Pro 30 W fiber, lentille 150",30,'f',150,150],['gw-g2m-150','Gweike',"G2 Max 50 W fiber, lentille 150",50,'f',150,150],['gw-g2m-110','Gweike',"G2 Max 50 W fiber, lentille 110",50,'f',110,110]];
// Réglages de départ en 3 mm. s : vitesse de gravure, m/p : puissance MDF/contreplaqué, l : traits, c : découpe [MDF, passages, contreplaqué, passages], cp : puissance de découpe [MDF, contreplaqué], max : épaisseur conseillée
window.PUISSANCES={d:[
{w:5,s:3000,m:60,p:55,l:[2000,50],c:[150,3,180,3],cp:[100,100],max:3},
{w:10,s:4000,m:45,p:40,l:[3000,45],c:[200,2,240,2],cp:[100,100],max:4},
{w:12,s:4000,m:40,p:35,l:[3000,40],c:[220,2,260,2],cp:[100,100],max:4},
{w:22,s:6000,m:40,p:35,l:[3000,30],c:[300,2,350,2],cp:[100,100],max:6},
{w:33,s:6000,m:30,p:25,l:[3000,22],c:[450,2,500,1],cp:[100,100],max:8},
{w:40,s:6000,m:22,p:20,l:[3000,17],c:[500,1,600,1],cp:[100,100],max:10},
{w:60,s:6000,m:15,p:13,l:[3000,12],c:[650,1,800,1],cp:[100,100],max:12}],
c:[{w:40,s:15000,m:28,p:25,l:[6000,15],c:[750,1,1000,1],cp:[75,70],max:6},
{w:55,s:18000,m:22,p:20,l:[6000,12],c:[1080,1,1500,1],cp:[65,55],max:10},
{w:80,s:18000,m:15,p:14,l:[6000,10],c:[1500,1,2000,1],cp:[65,55],max:12}],
u:[{w:5,max:99},{w:10,max:99}],f:[{w:20,max:99},{w:60,max:99}]};
