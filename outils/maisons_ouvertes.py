# Fabrique les pages des maisons ouvertes (src/<nom>.html) : python3 outils/maisons_ouvertes.py. Le moteur est dans src/scenes.js
import os;R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
HEAD='''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>%s</title><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="../commun/atelier.css"></head><body>
<script src="../commun/opentype.min.js"></script><script src="../commun/clipper.js"></script><script src="../commun/dessins.js"></script><script src="../commun/motifs.js"></script><script src="../commun/persos.js"></script><script src="../commun/polices.js"></script><script src="../commun/earcut.js"></script><script src="../commun/vue3d.js"></script><script src="lasers.js"></script><script src="matieres.js"></script><script src="atelier.js"></script><script src="scenes.js"></script>
<script>
SCENES.outil({id:'%s',titre:'%s',intro:'%s',
%s});
</script></body></html>
'''
import re
def q(s):return s.replace("'","\\'")
def figs(L):
    return 'figs:['+','.join("['%s','%s','%s',%s]"%(a,q(b),k,','.join(map(str,r))) for a,b,k,*r in L)+']'
AG,AMG,AMD,AD='Devant, à gauche','Devant, au milieu à gauche','Devant, au milieu à droite','Devant, à droite'
FG,FM,FD='Au fond, à gauche','Au fond, au milieu','Au fond, à droite'
BG,BD='Au balcon, à gauche','Au balcon, à droite'
M={}
def m(id,titre,intro,corps,F):M[id]=(titre,intro,corps+',\n'+figs(F))
m('boulangerie','Boulangerie du village','Une vitrine ouverte, le comptoir garni et les boulangers au travail. Votre nom sur l\'enseigne.',
"""ens:'Boulangerie',txt:'Au bon pain',pol:'classique',nom:'boulangerie',soc:'droit',tx:'brique',co:{m:'#e9d3a6',f:'#f2e4c4',t:'#7c4a34',s:'#c9c2b4',d:'#8d8578',b:'#8a5a34',p:'#8a6a48'},
plat:{h:150,face:({W,hw,k})=>A.union([A.box2(-W/2,0,W/2,hw+12*k)],[A.rr(0,hw+12*k,W*.5,30*k,14*k)],[A.box2(-W/2-3*k,hw+8*k,-W*.24,hw+16*k)],[A.box2(W*.24,hw+8*k,W/2+3*k,hw+16*k)])},
ouv:{f:'rect',w:.4,h:80},fenF:[['arc',-.3,104,26,36],['arc',0,104,26,36],['arc',.3,104,26,36]],tf:'lame',
fen:[['arc',-.36,60,26,40],['arc',.36,60,26,40]],fenM:['arc',30,26,44],deco:[['etagere',0,64,96],['n_pain',-.13,65,18,24],['n_croissant',0,65,16,24],['n_bretzel',.13,65,17,24],['etagere',0,90,96],['n_croissant',-.13,91,16,24],['n_pain',0,91,18,24],['n_cupcake',.13,91,17,24],['n_horloge',0,118,20]],
plus:[{k:'store',w:.86,h:20,z:72,co:'#b5352f'},{k:'enseigne',w:.62,h:18,z:98,p:2,f:'planche'},{k:'motif',des:'n_bretzel',h:22,z:166}]""",
[('p1',FM,'d_comptoirpain',0,.58,44,0,.5),('p2',FG,'p_boulanger',-.29,.62,62),('p3',FD,'p_boulangere',.29,.62,60),('p4',AG,'p_ecoliere',-.31,-.12,42),('p5',AD,'p_voyageur',.3,-.12,54)])
m('cafe','Café de la place','Un bistrot à deux étages : le comptoir en bas, une table au balcon et la terrasse devant.',
"""ens:'Café de la Place',txt:'À votre santé',pol:'classique',nom:'cafe',soc:'droit',tx:'lame',co:{m:'#3f7d74',f:'#ead9b4',t:'#4a4f56',s:'#b9b2a6',d:'#7d776c',b:'#8a5a34',b2:'#f3efe4',p:'#6b4632'},
plat:{h:156,face:({W,hw,k})=>A.union([A.box2(-W/2,0,W/2,hw+10*k)],[[[-W*.3,hw+9*k],[W*.3,hw+9*k],[W*.2,hw+24*k],[W*.08,hw+34*k],[-W*.08,hw+34*k],[-W*.2,hw+24*k]]],[A.box2(-W/2-3*k,hw+6*k,W/2+3*k,hw+13*k)])},
balcon:84,garde:'croix',ouv:{f:'ogive',w:.42,h:142,b:.62},fen:[['rect',-.3,30,34,44],['rect',.3,30,34,44],['arc',-.28,106,28,40],['arc',.28,106,28,40]],fenM:['arc',28,26,42],deco:[['etagere',0,50,60],['n_vin',-.08,51,17,10],['n_biere',0,51,15,16],['n_vin',.08,51,17,10],['n_cafe',0,112,28]],
plus:[{k:'enseigne',w:.66,h:19,z:156},{k:'guirlande',w:.8,z:142,n:4,c:7}]""",
[('p1',FM,'d_bar',0,.5,48,0,.5),('p2',FG,'p_serveur',-.29,.42,60),('p3',FD,'p_motarde',.29,.36,58),('p4',AG,'p_motard',-.3,-.12,58),('p5',AD,'n_velo',.27,-.12,42,0,.2),('p6',BG,'p_voyageur',-.16,0,50,1),('p7',BD,'p_marie',.16,0,52,1)])
m('fleuriste','Boutique de la fleuriste','Des bouquets plein les étagères, un store rayé et des jardinières fleuries.',
"""ens:'Fleurs',txt:'Dites-le avec des fleurs',pol:'plume',nom:'fleuriste',soc:'droit',tx:'lame',toit:'ecailles',des:'n_tulipe',co:{m:'#f0c9c4',f:'#f6ead6',t:'#5f7f6a',s:'#b7c9a2',d:'#6f8a5c',b:'#8a5a34',n:'#fbf7ee',p:'#8a6a48'},
pans:[[1,112],[0,206]],bord:'dentelle',ouv:{f:'rect',w:.38,h:86},fenF:[['rond',0,136,32]],fen:[['arc',-.3,34,38,58],['arc',.3,34,38,58],['rond',0,124,30]],fenM:['arc',28,28,46],deco:[['etagere',0,72,50],['n_tulipe',-.06,73,22,16],['n_marguerite',0,73,20,16],['n_tournesol',.06,73,22,16]],
plus:[{k:'store',w:.82,h:19,z:80,co:'#d9788a'},{k:'enseigne',w:.4,h:18,z:110,f:'ovale'},{k:'fleurs',w:42,h:15,x:-.31,z:102},{k:'fleurs',w:42,h:15,x:.31,z:102}]""",
[('p1',FM,'d_etalfleurs',0,.6,62,0,.44),('p2',FD,'p_fleuriste',.29,.45,58),('p3',FG,'n_tournesol',-.3,.55,54),('p4',AG,'p_marie',-.24,-.1,56),('p5',AD,'bouquet',.27,-.1,34)])
m('garage-moto','Garage de motos','L\'atelier ouvert, le mécano, une belle moto rouge et le panneau à outils. À votre nom.',
"""ens:'Garage Moto',txt:'Ici on roule',pol:'affiche',nom:'garage-moto',soc:'droit',tx:'brique',co:{m:'#9c4b3c',f:'#e3cfa6',t:'#4a4f56',s:'#a9a59c',d:'#5d5a54',b:'#8a5a34',p:'#55514a'},
plat:{h:112,face:({W,hw,k})=>A.union([A.box2(-W/2,0,W/2,hw+10*k)],[A.box2(-W*.36,hw+9*k,W*.36,hw+20*k)],[A.box2(-W*.22,hw+19*k,W*.22,hw+30*k)])},
ouv:{f:'rect',w:.41,h:84},tf:'brique',fen:[['rect',-.33,46,44,34],['rect',.33,46,44,34]],fenM:['rect',36,40,34],deco:[['n_cible',0,86,16],['n_horloge',.33,86,18],['n_trophee',-.33,86,16]],
plus:[{k:'enseigne',w:.6,h:20,z:102,co:'#f0c63a'},{k:'motif',des:'n_engrenage',h:21,z:127,co:'#e8e2d4'}]""",
[('p1',FM,'d_panneauoutils',0,.72,52,0,.3),('p2',FG,'d_etabli',-.27,.6,42,0,.27),('p3',FD,'n_caisse',.3,.62,26),('p4','Au milieu','d_vieillemoto',.02,.24,46,0,.36),('p5',AD,'p_mecano',.3,.24,60),('p6',AG,'p_motarde',-.28,-.13,56),('p7','Dehors, à droite','p_motard',.2,-.13,58)])
m('refuge','Refuge des motards','Un chalet au sommet du col : le panneau, les motos et la terrasse. Mettez le nom de votre col.',
"""ens:'Refuge du Col',txt:'Altitude 2 757 m',pol:'classique',nom:'refuge',tx:'planche',toit:'planches',des:'montagne',co:{m:'#b9814e',f:'#dcb27c',t:'#6b4632',s:'#b9c7a4',d:'#7e8f6a',b:'#8a5a34',b2:'#7a4a2c',n:'#f3ead6',p:'#7a5a3c'},
pans:[[1,86],[0,170]],ov:18,chem:.24,av:44,bord:'dentelle',balcon:82,garde:'coeurs',ouv:{f:'ogive',w:.4,h:150,b:.5},fen:[['rect',-.28,24,38,38],['rect',.28,24,38,38],['rect',0,98,30,32]],fenM:['rect',26,34,32],deco:[['n_ski',0,38,34]],
plus:[{k:'enseigne',w:.4,h:17,z:93,f:'planche',bal:1}]""",
[('p1',FG,'n_cafe',-.3,.6,24),('p2',FM,'p_serveur',0,.45,56),('p3',FD,'p_randonneur',.28,.42,56),('p4',AG,'d_vieillemoto',-.26,-.17,42,0,.32),('p5',AD,'d_borne',.32,-.2,46),('p6',AMD,'p_motard',.08,-.14,56),('p7',BG,'p_motarde',-.13,0,46,1),('p8',BD,'n_loup',.13,0,30,1)])
m('caserne','Caserne de pompiers','Une grande porte, une tour, le camion et l\'équipe prête à partir. Au nom de l\'enfant.',
"""ens:'Pompiers',txt:'La caserne de Lucas',pol:'affiche',nom:'caserne',soc:'droit',tx:'brique',co:{m:'#b5453a',f:'#e8d3a8',t:'#4a4f56',s:'#b3aea4',d:'#5d5a54',b:'#8a5a34',b2:'#f0c63a',p:'#55514a'},
plat:{h:154,face:({W,hw,k})=>A.union([A.box2(-W/2,0,W/2,hw+10*k)],[A.box2(W*.24,0,W/2,hw+48*k)],[[[W*.21,hw+47*k],[W/2+W*.03,hw+47*k],[W*.37,hw+76*k]]],[A.box2(-W/2-3*k,hw+6*k,W*.24,hw+13*k)])},
balcon:88,garde:'fuseaux',ouv:{f:'arc',w:.39,h:142},tf:'brique',fenF:[['arc',.37,166,20,26]],fen:[['rect',-.3,34,36,36],['rect',.3,34,36,36],['arc',-.24,108,28,36],['arc',.24,108,28,36]],fenM:['arc',28,28,42],deco:[['n_flamme',0,36,34],['n_horloge',0,118,24]],
plus:[{k:'enseigne',w:.52,h:19,z:155,co:'#f0c63a'},{k:'motif',des:'n_flamme',h:24,z:208,x:.37,co:'#f3ead6'}]""",
[('p1',FM,'n_pompiers',.02,.5,54,0,.4),('p2',AG,'p_pompier',-.29,.2,60),('p3',AD,'p_pompier',.3,.2,58),('p4','Dehors, à gauche','chiot',-.16,-.13,30),('p5','Dehors, à droite','p_ecolier',.18,-.13,44),('p6',BG,'p_pompier',-.15,0,50,1),('p7',BD,'n_echelle',.16,0,46,1)])
m('ecole','École du village','Le tableau, la maîtresse et les élèves devant leur école. Un cadeau de fin d\'année.',
"""ens:'École',txt:'Merci maîtresse',pol:'ronde',nom:'ecole',soc:'droit',tx:'lame',toit:'ardoises',des:'n_crayon',co:{m:'#efdca8',f:'#f6ead0',t:'#4f5c6c',s:'#b7c9a2',d:'#6f8a5c',b:'#8a5a34',n:'#fbf7ee',p:'#8a6a48'},
pans:[[1,112],[0,186]],bord:'dentelle',ouv:{f:'arc',w:.39,h:126},fen:[['rect',-.33,38,34,50],['rect',.33,38,34,50],['rond',0,132,26]],fenM:['rect',32,32,46],deco:[['n_globe',-.17,96,20],['n_horloge',.17,96,20]],
plus:[{k:'enseigne',w:.36,h:20,z:137},{k:'fanions',w:.74,z:112,n:9,c:6},{k:'motif',des:'n_pomme',h:19,z:163}]""",
[('p1',FM,'d_tableau',0,.66,72,0,.36),('p2',FG,'p_maitresse',-.29,.52,60),('p3',FD,'n_livres',.31,.55,28),('p4',AG,'p_ecoliere',-.15,.2,44),('p5',AD,'p_ecolier',.17,.2,45),('p6','Dehors, à gauche','p_ecolier',-.3,-.12,42),('p7','Dehors, à droite','n_ballon',.28,-.12,16)])
M['ecole']=tuple(x.replace("'n_ballon'","'ballon'") for x in M['ecole'])
m('chateau','Château de la princesse','Deux tours, des créneaux et un balcon : le trône, le trésor et un petit dragon.',
"""ens:'Château de Léa',txt:'Il était une fois',pol:'gothique',nom:'chateau',tx:'pierre',co:{m:'#cfc6d8',f:'#e2dae8',t:'#6b4a8a',s:'#b7c9a2',d:'#6f8a5c',b:'#8a5a34',b2:'#f3ead6',p:'#7a6a8a'},
plat:{h:152,face:({W,hw,k})=>{const o=[A.box2(-W/2,0,W/2,hw+8*k)];for(let i=-3;i<=3;i++)o.push(A.rect(i*W*.082,hw+13*k,W*.045,12*k));for(const g of[-1,1]){const x=g*W*.41;o.push(A.box2(x-W*.1,0,x+W*.1,hw+30*k));const c=[[x-W*.125,hw+29*k],[x+W*.125,hw+29*k],[x,hw+88*k]];o.push(c,A.circ(x,hw+88*k,3.4*k,24))}return A.union(...o.map(r=>[r]))}},
balcon:86,garde:'coeurs',ouv:{f:'gotique',w:.29,h:142},tf:'pierre',fenF:[['gotique',-.41,154,17,28],['gotique',.41,154,17,28]],fen:[['gotique',-.3,26,28,50],['gotique',.3,26,28,50],['gotique',-.25,106,24,40],['gotique',.25,106,24,40]],fenM:['gotique',26,26,48],deco:[['n_couronne',0,116,28]],
plus:[{k:'enseigne',w:.46,h:18,z:151,f:'planche'}]""",
[('p1',FM,'d_trone',0,.62,56),('p2',FG,'p_chevalier',-.29,.45,58),('p3',FD,'d_coffre',.3,.5,30),('p4',AG,'n_dragon',-.27,-.13,48,0,.24),('p5','Devant, au milieu','p_princesse',.06,-.13,60),('p6',AD,'p_chevalier',.3,-.13,54),('p7','Au balcon','n_licorne',0,0,42,1)])
m('hantee','Maison hantée','Un toit pointu, des planches usées et de drôles d\'habitants. Une guirlande orange, et elle fait peur.',
"""ens:'Entrez... si vous osez',txt:'Joyeux Halloween',pol:'gothique',nom:'maison-hantee',tx:'planche',toit:'ardoises',des:'n_crane',co:{m:'#5d5470',f:'#7a6f8c',t:'#2f2a38',s:'#6b7a5a',d:'#3f4a38',b:'#4a3a34',b2:'#8a7a5c',n:'#3a3346',p:'#3f3a34'},
pans:[[1,104],[.56,150],[0,250]],bord:'dentelle',ov:10,q:[.26,.7],balcon:88,garde:'croix',ouv:{f:'gotique',w:.37,h:176,m:18},tf:'planche',fen:[['gotique',-.3,28,28,50],['gotique',.3,28,28,50],['gotique',0,112,30,48],['rond',0,184,24]],fenM:['gotique',26,26,50],deco:[['n_toile',-.17,120,26],['n_araignee',.17,122,18],['chauve',0,66,14]],
plus:[{k:'enseigne',w:.44,h:15,z:98,f:'planche',co:'#c9a86a',bal:1}]""",
[('p1',FM,'n_cercueil',0,.62,54),('p2',FG,'p_vampire',-.27,.45,58),('p3',FD,'n_crane',.29,.5,28),('p4',AG,'citrouille',-.31,-.12,32),('p5',AMG,'p_sorciere',-.1,-.12,54),('p6',AD,'n_tombe',.29,-.12,36),('p7',BG,'fantome',-.12,0,42,1),('p8',BD,'n_zombie',.12,0,46,1)])
m('grange','Ferme et ses animaux','Une grange rouge à grand toit : la paille en haut, les animaux en bas, les fermiers devant.',
"""ens:'Ferme du Bonheur',txt:'La ferme de Louis',pol:'ronde',nom:'ferme-animaux',tx:'planche',toit:'planches',des:'n_coq',co:{m:'#a8443a',f:'#c98a5a',t:'#6b4632',s:'#a9bf86',d:'#6f8a5c',b:'#8a5a34',b2:'#f3efe4',n:'#f3efe4',p:'#6f7f4c'},
pans:[[1,92],[.68,156],[0,192]],bord:'lisse',ov:10,balcon:86,garde:'croix',ouv:{f:'ogive',w:.36,h:168,b:.66,m:18},tf:'planche',fen:[['rect',-.32,34,34,34],['rect',.32,34,34,34],['rect',0,108,30,32]],fenM:['rect',34,34,30],deco:[['n_tetecheval',0,34,34]],
plus:[{k:'enseigne',w:.42,h:16,z:96,bal:1},{k:'battants',w:36,h:72,x:-.462,co:'#8f362e'},{k:'battants',w:36,h:72,x:.462,co:'#8f362e'}],lb:60""",
[('p1',FG,'n_vache',-.24,.55,48),('p2',FD,'n_cheval',.22,.55,52),('p3',AG,'n_cochon',-.18,.18,30),('p4',AD,'mouton',.2,.18,32),('p5','Dehors, à gauche','p_fermiere',-.13,-.12,54),('p6','Dehors, à droite','p_fermier',.14,-.12,56),('p7',BG,'d_paille',-.1,0,34,1),('p8',BD,'n_coq',.15,0,28,1)])
m('chapelle','Chapelle des mariés','Une arche fleurie, les mariés et votre date. Un souvenir, ou le décor de la table.',
"""ens:'Emma et Thomas',txt:'12 juin 2027',nom:'chapelle',soc:'droit',tx:'pierre',toit:'ardoises',des:'coeur',co:{m:'#f1ede2',f:'#e9e2d2',t:'#6c7a86',s:'#c9d4b4',d:'#8fa07a',b:'#8a5a34',n:'#fdfbf5',p:'#9aa586'},
pans:[[1,96],[0,232]],bord:'dentelle',ov:10,ouv:{f:'gotique',w:.31,h:150},tf:'rien',fenF:[['rond',0,166,26]],fen:[['gotique',-.3,30,28,62],['gotique',.3,30,28,62],['gotique',0,60,38,84]],fenM:['gotique',28,26,52],
plus:[{k:'enseigne',w:.46,h:18,z:153,f:'ovale'},{k:'fleurs',w:42,h:15,x:-.38,z:62,co:'#e79a9a'},{k:'fleurs',w:42,h:15,x:.38,z:62,co:'#e79a9a'}]""",
[('p1',FM,'d_autel',0,.5,84),('p2','Le marié','p_marie',-.075,.24,58),('p3','La mariée','p_mariee',.09,.24,58),('p4',AG,'colombe',-.3,-.1,28),('p5',AD,'bouquet',.3,-.1,36)])
m('gare','Petite gare','Le quai, l\'horloge, le chef de gare et le train qui arrive. Au nom de votre village.',
"""ens:'Gare de Dinant',txt:'En voiture !',pol:'classique',nom:'gare',soc:'droit',tx:'brique',toit:'tuiles',des:'n_loco',co:{m:'#e3c48e',f:'#efdcb2',t:'#9a4634',s:'#b9b2a6',d:'#6d685e',b:'#8a5a34',b2:'#3f6a4c',n:'#3f6a4c',p:'#55514a'},
pans:[[1,118],[0,184]],bord:'dentelle',ov:16,av:62,ouv:{f:'arc',w:.4,h:112},fen:[['arc',-.3,26,34,60],['arc',.3,26,34,60],['rond',0,122,28]],fenM:['arc',28,30,54],deco:[['n_valise',0,96,18]],
plus:[{k:'enseigne',w:.52,h:20,z:124,co:'#a9c3d6'},{k:'motif',des:'n_horloge',h:28,z:157}]""",
[('p1',FM,'d_banc',0,.55,66,0,.32),('p2',FG,'n_valise',-.3,.5,24),('p3',AG,'p_voyageur',-.2,.18,56),('p4',AD,'p_garde',.25,.18,58),('p5','Sur la voie, à gauche','n_loco',-.24,-.3,50,0,.3),('p6','Sur la voie, à droite','n_bus',.2,-.3,40,0,.3)])
M['gare']=tuple(x.replace("'n_bus',0.2,-0.3,40,0,0.3","'p_ecoliere',0.26,-0.3,42") for x in M['gare'])
m('bricoleur','Atelier du bricoleur','L\'établi, les outils au mur et le papy au marteau. Le cadeau de fête des pères.',
"""ens:'Chez Papy',txt:'Ici, tout se répare',pol:'affiche',nom:'atelier-bricoleur',tx:'planche',toit:'planches',des:'n_marteau',co:{m:'#c79a5e',f:'#e2c08a',t:'#4f6a5a',s:'#b9c7a4',d:'#7e8f6a',b:'#8a5a34',n:'#f3ead6',p:'#7a5a3c'},
pans:[[1,100],[0,166]],bord:'lisse',chem:.22,ouv:{f:'rect',w:.39,h:94},tf:'planche',fen:[['rect',-.33,48,40,34],['rect',.33,48,40,34]],fenM:['rect',38,38,32],deco:[['n_cleplate',-.17,54,26],['n_scie',.17,54,26],['etagere',0,96,70],['n_ampoule',-.08,97,17,18],['n_bobine',.08,97,16,18]],
plus:[{k:'enseigne',w:.5,h:20,z:107,f:'planche'},{k:'motif',des:'n_engrenage',h:22,z:137}]""",
[('p1',FM,'d_panneauoutils',0,.74,52,0,.3),('p2',FG,'d_etabli',-.2,.42,46,0,.4),('p3',FD,'p_bricoleur',.2,.42,60),('p4',AG,'chiot',-.3,-.11,30),('p5',AD,'p_ecolier',.12,-.11,44),('p6','Dehors, à droite','n_caisse',.31,-.11,24)])
m('cabanejardin','Cabane du jardinier','Une cabane pleine de fleurs, les légumes et le chat au soleil.',
"""ens:'Le Potager',txt:'Un jardin, du soleil, la paix',pol:'main',nom:'cabane-jardin',tx:'planche',toit:'planches',des:'n_tournesol',co:{m:'#8fb09a',f:'#dcc69a',t:'#7a5236',s:'#a9bf86',d:'#6f8a5c',b:'#8a5a34',n:'#f6f0df',p:'#6f7f4c'},
pans:[[1,98],[0,178]],bord:'dentelle',av:44,ouv:{f:'arc',w:.38,h:112},tf:'planche',fen:[['rect',-.27,30,56,62],['rect',.27,30,56,62],['rond',0,122,26]],fenM:['rect',28,40,56],deco:[['etagere',0,96,64],['n_plante',-.08,97,18,18],['n_carotte',0,97,16,18],['n_plante',.08,97,18,18]],
plus:[{k:'enseigne',w:.44,h:19,z:119,f:'planche'},{k:'fleurs',w:26,h:14,x:-.43,z:42,co:'#d9788a'},{k:'fleurs',w:26,h:14,x:.43,z:42,co:'#d9788a'}]""",
[('p1',FM,'d_etalfleurs',0,.6,54,0,.38),('p2',AG,'p_jardinier',-.23,.2,58),('p3',AD,'n_tournesol',.29,.25,52),('p4','Dehors, à gauche','n_carotte',-.33,-.17,24),('p5','Dehors, au milieu','p_fermiere',.02,-.14,52),('p6','Dehors, à droite','chaton',.31,-.17,26)])
m('marche','Chalet du marché de Noël','Un chalet en bois avec son étal, du vin chaud et une guirlande. Faites-en un par métier pour avoir tout le marché.',
"""ens:'Vin chaud',txt:'Marché de Noël',pol:'noel',nom:'chalet-marche',tx:'planche',toit:'planches',des:'flocon',co:{m:'#a86f42',f:'#d2a56c',t:'#f4f6f5',s:'#dfe8ea',d:'#f7f8f6',b:'#8a5a34',n:'#f7f8f6',p:'#8a6a48'},
pans:[[1,102],[0,172]],bord:'dentelle',ov:18,ouv:{f:'rect',w:.4,h:88},tf:'lame',fen:[['rect',-.33,50,32,30],['rect',.33,50,32,30]],fenM:['rect',42,34,30],deco:[['etagere',0,72,90],['n_epicea',-.12,73,20,20],['n_bougie',0,73,20,20],['n_cloche',.12,73,18,20],['n_brillante',0,108,22]],
plus:[{k:'enseigne',w:.5,h:20,z:106,f:'planche'},{k:'guirlande',w:.78,z:90,n:4,c:8}]""",
[('p1',FM,'d_etalmarche',0,.32,46,0,.5),('p2',FG,'merep',-.13,.62,64),('p3',FD,'lutinep',.14,.62,60),('p4',AG,'sapin',-.33,-.12,60),('p5','Dehors, au milieu','p_randonneur',.14,-.13,54),('p6','Dehors, à droite','neige',.33,-.12,44)])
m('lapins','Maison des lapins de Pâques','Monsieur et Madame Lapin peignent les œufs. Un décor de Pâques pour la table.',
"""ens:'Famille Lapin',txt:'Joyeuses Pâques',pol:'ronde',nom:'maison-lapins',tx:'colombage',toit:'ecailles',des:'n_carotte',co:{m:'#f3e3a8',f:'#f8efd0',t:'#c97f7a',s:'#b7d09a',d:'#7fa06a',b:'#8a5a34',b2:'#fbf7ee',n:'#fbf7ee',p:'#7fa06a'},
pans:[[1,92],[0,190]],bord:'dentelle',ov:14,balcon:84,garde:'coeurs',ouv:{f:'ogive',w:.4,h:166,b:.52},fen:[['rond',-.3,30,36],['rond',.3,30,36],['rond',0,104,34]],fenM:['rond',28,34,34],deco:[['n_carotte',0,36,30]],
plus:[{k:'enseigne',w:.42,h:18,z:95,f:'ovale',bal:1}]""",
[('p1',FM,'panier',0,.55,46),('p2',AG,'p_lapin',-.24,.3,60),('p3',AD,'p_lapine',.24,.3,60),('p4','Dehors, à gauche','oeuf',-.31,-.12,26),('p5','Dehors, au milieu','poussin',.02,-.12,26),('p6','Dehors, à droite','n_tulipe',.31,-.12,36),('p7',BG,'lapin',-.12,0,42,1),('p8',BD,'n_nid',.13,0,28,1)])
m('theatre','Petit théâtre de figurines','Une vraie petite scène, avec des figurines à bouger. Les enfants racontent l\'histoire.',
"""ens:'Grand Théâtre',txt:'Le théâtre des enfants',pol:'plume',nom:'theatre',soc:'droit',tx:'rien',co:{m:'#a8322c',f:'#2c4468',t:'#6b2a28',s:'#8a5a34',d:'#4a3226',b:'#8a5a34',p:'#c98a4f'},d:130,
plat:{h:140,face:({W,hw,k})=>{const p=[[-W/2,hw+8*k]];for(let i=0;i<=24;i++){const u=i/24;p.push([-W/2+W*u,hw+10*k+34*k*Math.sin(u*Math.PI)**.7])}return A.union([A.box2(-W/2,0,W/2,hw+10*k)],[[...p,[W/2,hw+8*k]].reverse()],[A.box2(-W/2-4*k,0,-W/2+6*k,hw+16*k)],[A.box2(W/2-6*k,0,W/2+4*k,hw+16*k)])}},
ouv:{f:'ogive',w:.4,h:126,b:.72},fen:[['rond',.27,96,24]],deco:[['n_brillante',-.27,102,22],['etoile',-.1,112,12],['etoile',.08,96,10],['n_nuage',.02,120,18],['n_chapiteau',0,8,74]],
plus:[{k:'enseigne',w:.6,h:19,z:142,co:'#e0b040'},{k:'motif',des:'n_masques',h:24,z:168,co:'#f3ead6'},{k:'store',w:.84,h:17,z:112,co:'#d9a93a'}]""",
[('p1',FG,'n_arbre',-.3,.7,72),('p2',FD,'d_coffre',.27,.7,32),('p3','Sur scène, à gauche','p_pirate',-.2,.35,58),('p4','Sur scène, au milieu','p_princesse',.03,.42,58),('p5','Sur scène, à droite','p_chevalier',.26,.3,56),('p6','Devant, à gauche','n_violon',-.25,-.12,30),('p7',AD,'n_guitare',.22,-.12,32)])
if __name__=='__main__':
    for id,(t,i,c) in M.items():
        c=re.sub(r",'txt:","',txt:",c);open(R+'src/'+id+'.html','w').write(HEAD%(t,id,q(t),q(i),c))
    print(len(M))
