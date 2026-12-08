from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter

# Niveaux Eurocontrol (IN/25-019, 24/07/2025)
CDM = {"EBBR","EDDH","EDDL","EDDM","EDDS","EFHK","EGKK","EHAM","ENGM","EVRA","LEAL","LEMG","LEPA","LFLL",
       "LIME","LIML","LIPZ","LIRN","LKPR","LSZH"}
ANI = {"EDDB","EDDF","EGLL","EKCH","LEBL","LEMD","LFMN","LFPG","LFPO","LIMC","LIRF","LOWW","LPPT"}
ATWR = {"EGPH","GCLP","GCFV","GCRR","GCTS","LEBB","LEIB","LEMH","LEVC","LEZL","LFBO","LFML","LGAV","LGKO",
        "LGMK","LGPZ","LGRP","LGSA","LGSR","LGTS","ESPA"}
def level(icao):
    if icao in CDM: return "CDM airport"
    if icao in ANI: return "ANI airport"
    if icao in ATWR: return "Advanced ATC TWR"
    return "Non listé"

S="Saisonnier"
D = [
# (ICAO, IATA, Ville, Pays, Note)
("LFKJ","AJA","Ajaccio","France",""),("LFKB","BIA","Bastia","France",""),("LFKC","CLY","Calvi","France",""),
("LFKF","FSC","Figari","France",""),("LFBZ","BIQ","Biarritz","France",""),("LFBD","BOD","Bordeaux","France",""),
("LFRB","BES","Brest","France",""),("LFRK","CFR","Caen","France",""),("LFRG","DOL","Deauville","France",S),
("LFQQ","LIL","Lille","France",""),("LFLL","LYS","Lyon","France",""),("LFML","MRS","Marseille","France",""),
("LFMT","MPL","Montpellier","France",""),("LFRS","NTE","Nantes","France",""),("LFMN","NCE","Nice","France",""),
("LFPO","ORY","Paris (Orly)","France","Base principale"),("LFBP","PUF","Pau","France","Suspendu hiver 24/25 (Wikipédia), à vérifier"),
("LFMP","PGF","Perpignan","France",""),("LFRN","RNS","Rennes","France",""),("LFST","SXB","Strasbourg","France",""),
("LFTH","TLN","Toulon-Hyères","France",""),("LFBO","TLS","Toulouse","France",""),
("DAAG","ALG","Alger","Algérie",""),("DAOO","ORN","Oran","Algérie",""),("DABC","CZL","Constantine","Algérie",""),
("DAAS","QSF","Sétif","Algérie",""),("DAON","TLM","Tlemcen","Algérie",""),("DAAE","BJA","Béjaïa","Algérie",S),
("DABT","BLJ","Batna","Algérie",S),("DAUB","BSK","Biskra","Algérie",S),
("GMAD","AGA","Agadir","Maroc",""),("GMMN","CMN","Casablanca","Maroc",""),("GMMI","ESU","Essaouira","Maroc",""),
("GMFF","FEZ","Fès","Maroc",""),("GMMX","RAK","Marrakech","Maroc",""),("GMMW","NDR","Nador","Maroc",""),
("GMMZ","OZZ","Ouarzazate","Maroc",""),("GMFO","OUD","Oujda","Maroc",""),("GMME","RBA","Rabat","Maroc",""),
("GMTT","TNG","Tanger","Maroc",""),("GMMH","VIL","Dakhla","Maroc",S),("GMFK","ERH","Errachidia","Maroc",S),
("DTTJ","DJE","Djerba","Tunisie",""),("DTMB","MIR","Monastir","Tunisie",""),("DTTX","SFA","Sfax","Tunisie",""),
("DTTA","TUN","Tunis","Tunisie",""),("DTTZ","TOE","Tozeur","Tunisie",S),
("GOBD","DSS","Dakar","Sénégal",S),
("GVBA","BVC","Boa Vista","Cap-Vert",""),("GVNP","RAI","Praia","Cap-Vert",""),("GVAC","SID","Sal","Cap-Vert",""),
("GVSV","VXE","São Vicente","Cap-Vert","Nouveau hiver 2026-27"),
("HECA","CAI","Le Caire","Égypte","Nouveau hiver 2026-27"),("HEGN","HRG","Hurghada","Égypte",""),
("HELX","LXR","Louxor","Égypte",S),("HESH","SSH","Charm el-Cheikh","Égypte",S),
("LEAL","ALC","Alicante","Espagne",S),("LEAM","LEI","Almería","Espagne",""),("LEBL","BCN","Barcelone","Espagne",""),
("LEBB","BIO","Bilbao","Espagne",""),("GCFV","FUE","Fuerteventura","Espagne",""),("LEIB","IBZ","Ibiza","Espagne",""),
("GCRR","ACE","Lanzarote","Espagne",""),("GCLP","LPA","Grande Canarie (Las Palmas)","Espagne",""),
("LEMD","MAD","Madrid","Espagne",""),("LEMH","MAH","Minorque (Mahón)","Espagne",S),("LEMG","AGP","Malaga","Espagne",""),
("LEPA","PMI","Majorque (Palma)","Espagne",S),("LEST","SCQ","Saint-Jacques-de-Compostelle","Espagne",""),
("LEZL","SVQ","Séville","Espagne",""),("GCTS","TFS","Tenerife Sud","Espagne",""),("LEVC","VLC","Valence","Espagne",""),
("LPFR","FAO","Faro","Portugal",""),("LPMA","FNC","Funchal (Madère)","Portugal",""),("LPPT","LIS","Lisbonne","Portugal",""),
("LPPD","PDL","Ponta Delgada (Açores)","Portugal",""),("LPPR","OPO","Porto","Portugal",""),
("LIEA","AHO","Alghero","Italie",""),("LIPY","AOI","Ancône","Italie",""),("LIBD","BRI","Bari","Italie",""),
("LIBR","BDS","Brindisi","Italie",""),("LIEE","CAG","Cagliari","Italie",S),("LICC","CTA","Catane","Italie",""),
("LICB","CIY","Comiso","Italie",S),("LICA","SUF","Lamezia Terme","Italie",S),("LIRN","NAP","Naples","Italie",""),
("LIEO","OLB","Olbia","Italie",""),("LICJ","PMO","Palerme","Italie",""),("LIRP","PSA","Pise","Italie",""),
("LIRF","FCO","Rome (Fiumicino)","Italie",""),("LIPZ","VCE","Venise","Italie",S),("LIMC","MXP","Milan (Malpensa)","Italie","Cité sur la page officielle d'Orly"),
("LIRI","QSR","Salerne","Italie","Novembre 2026 uniquement"),("LIRQ","FLR","Florence","Italie","Nouveau à partir de mars 2027"),
("LGAV","ATH","Athènes","Grèce",""),("LGKF","EFL","Céphalonie","Grèce",""),("LGKR","CFU","Corfou","Grèce",S),
("LGIR","HER","Héraklion (Crète)","Grèce",""),("LGKL","KLX","Kalamata","Grèce",""),("LGKO","KGS","Kos","Grèce",""),
("LGSA","CHQ","La Canée (Crète)","Grèce",S),("LGMK","JMK","Mykonos","Grèce",S),("LGRX","GPA","Patras (Araxos)","Grèce","Cité sur la page officielle d'Orly"),
("LGPZ","PVK","Préveza (Lefkas)","Grèce",S),("LGRP","RHO","Rhodes","Grèce",S),("LGSR","JTR","Santorin","Grèce",""),
("LGSK","JSI","Skiathos","Grèce",S),("LGTS","SKG","Thessalonique","Grèce",""),("LGZA","ZTH","Zakynthos","Grèce",""),
("LATI","TIA","Tirana","Albanie",""),("LQSA","SJJ","Sarajevo","Bosnie-Herzégovine",""),
("LBBG","BOJ","Burgas","Bulgarie","Ouverture avril 2026"),("LBSF","SOF","Sofia","Bulgarie",S),("LBWN","VAR","Varna","Bulgarie",S),
("LDDU","DBV","Dubrovnik","Croatie",""),("LDPL","PUY","Pula","Croatie",""),("LDSP","SPU","Split","Croatie",""),
("LDZD","ZAD","Zadar","Croatie",S),("LYPG","TGD","Podgorica","Monténégro",""),("LJLJ","LJU","Ljubljana","Slovénie",""),
("LHBP","BUD","Budapest","Hongrie",""),("LKPR","PRG","Prague","République tchèque",""),
("EPKK","KRK","Cracovie","Pologne",""),("EPWR","WRO","Wrocław","Pologne",""),("EVRA","RIX","Riga","Lettonie",""),
("UDYZ","EVN","Erevan","Arménie",""),("UGTB","TBS","Tbilissi","Géorgie",""),("EETN","TLL","Tallinn","Estonie",""),
("LOWW","VIE","Vienne","Autriche",""),("EDDB","BER","Berlin","Allemagne",S),("EDDM","MUC","Munich","Allemagne",""),
("EHAM","AMS","Amsterdam","Pays-Bas",""),("ELLX","LUX","Luxembourg","Luxembourg",""),("EIDW","DUB","Dublin","Irlande",""),
("EGPH","EDI","Édimbourg","Écosse (Royaume-Uni)",""),("EKCH","CPH","Copenhague","Danemark",""),
("ENGM","OSL","Oslo","Norvège",""),("ENTC","TOS","Tromsø","Norvège",S),
("ESSA","ARN","Stockholm (Arlanda)","Suède",""),("ESGG","GOT","Göteborg","Suède",S),("ESPA","LLA","Luleå","Suède",S),
("BIKF","KEF","Reykjavik (Keflavík)","Islande",""),
("EFRO","RVN","Rovaniemi","Finlande",""),("EFKT","KTT","Kittilä","Finlande",""),("EFIV","IVL","Ivalo","Finlande",S),
("EFKI","KAJ","Kajaani","Finlande","Nouveau : 12/12/2026 au 20/03/2027"),
("LCLK","LCA","Larnaca","Chypre",""),("LCPH","PFO","Paphos","Chypre",S),("LMML","MLA","Malte","Malte",""),
("LTFM","IST","Istanbul (aéroport d'Istanbul)","Turquie",""),("LTAC","ESB","Ankara (Esenboğa)","Turquie",""),
("LTFE","BJV","Bodrum (Milas)","Turquie",S),
("OLBA","BEY","Beyrouth","Liban",""),("OJAI","AMM","Amman","Jordanie",""),("OJAQ","AQJ","Aqaba","Jordanie",""),
("LLBG","TLV","Tel Aviv","Israël","Desserte à vérifier (contexte sécuritaire)"),("LLER","ETM","Eilat (Ramon)","Israël",S),
("OEJN","JED","Djeddah","Arabie saoudite",""),("OMDB","DXB","Dubaï","Émirats arabes unis",S),
]
assert len({d[0] for d in D})==len(D), "doublon ICAO"
assert len({d[1] for d in D})==len(D), "doublon IATA"

F="Arial"
hdr_font=Font(name=F,bold=True,color="FFFFFF",size=10)
hdr_fill=PatternFill("solid",fgColor="1F3864")
body=Font(name=F,size=10)
thin=Side(style="thin",color="D9D9D9")
border=Border(top=thin,bottom=thin,left=thin,right=thin)

wb=Workbook()
ws=wb.active; ws.title="Terrains"
heads=["Code OACI","Code IATA","Ville","Type (CDM / Standard)","Niveau Eurocontrol","Pays","Remarques"]
ws.append(heads)
for icao,iata,ville,pays,note in D:
    r=ws.max_row+1
    ws.append([icao,iata,ville,None,level(icao),pays,note])
    ws.cell(r,4).value=f'=IF(OR(E{r}="CDM airport",E{r}="ANI airport"),"CDM","Standard")'
n=ws.max_row
for c in range(1,8):
    h=ws.cell(1,c); h.font=hdr_font; h.fill=hdr_fill
    h.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True); h.border=border
ws.row_dimensions[1].height=30
for row in ws.iter_rows(min_row=2,max_row=n):
    for cell in row:
        cell.font=body; cell.border=border
        cell.alignment=Alignment(horizontal="center" if cell.column in (1,2,4,5) else "left",vertical="center")
for col,w in zip("ABCDEFG",[11,11,32,20,20,24,48]): ws.column_dimensions[col].width=w
ws.freeze_panes="A2"
ws.auto_filter.ref=f"A1:G{n}"
green=PatternFill("solid",bgColor="C6EFCE"); gfont=Font(name=F,size=10,bold=True,color="006100")
ws.conditional_formatting.add(f"D2:D{n}",FormulaRule(formula=['$D2="CDM"'],fill=green,font=gfont))

# Synthèse
s=wb.create_sheet("Synthese")
s["A1"]="Synthèse des terrains desservis par Transavia France"; s["A1"].font=Font(name=F,bold=True,size=13)
rows=[("Nombre total de terrains",f"=COUNTA(Terrains!A2:A{n})"),
      ("Terrains CDM (A-CDM + ANI)",f'=COUNTIF(Terrains!D2:D{n},"CDM")'),
      ("Terrains Standard",f'=COUNTIF(Terrains!D2:D{n},"Standard")'),
      ("   dont Advanced ATC TWR (Eurocontrol)",f'=COUNTIF(Terrains!E2:E{n},"Advanced ATC TWR")'),
      ("   dont non listés par Eurocontrol",f'=COUNTIF(Terrains!E2:E{n},"Non listé")'),
      ("Part de terrains CDM",f"=B4/B3")]
for i,(a,b) in enumerate(rows,start=3):
    s.cell(i,1,a).font=body; c=s.cell(i,2,b); c.font=Font(name=F,size=10,bold=True)
    s.cell(i,1).border=border; c.border=border; c.alignment=Alignment(horizontal="center")
s["B8"].number_format="0.0%"
s["A3"].font=Font(name=F,size=10,bold=True)
s.column_dimensions["A"].width=48; s.column_dimensions["B"].width=14

# Sources
t=wb.create_sheet("Sources_et_notes")
notes=[
("Sources et méthode",True),
("",False),
("Liste des terrains : destinations de Transavia France compilées au 07/12/2026 à partir de la page Wikipédia « List of Transavia France destinations » (mise à jour nov. 2026), de la page officielle Transavia (partenaires et départ Paris-Orly) et de la presse spécialisée (Air Journal, InfoTravel, Echo Touristique) pour les nouveautés hiver 2026-27 et été 2027.",False),
("Aucune liste officielle exhaustive et datée de Transavia France n'a pu être lue (site transavia.com bloquant l'accès automatisé). Une ville listée n'est pas forcément desservie à une date donnée : vérifier sur transavia.com.",False),
("",False),
("Statut CDM : EUROCONTROL Network Manager, Information Notice NOM-IN/25-019 du 24/07/2025 « Updated list of A-CDM, Advanced ATC TWR and ANI airports ». C'est la dernière version que j'ai pu consulter.",False),
("Règle appliquée : « CDM » = type « CDM airport » ou « ANI airport » (ANI = aéroports ayant pleinement adopté l'A-CDM avec une intégration réseau renforcée). « Standard » = tous les autres, y compris les « Advanced ATC TWR » (échanges de données partiels, pas un A-CDM complet).",False),
("",False),
("Limites",True),
("1. La liste EUROCONTROL ne couvre que la zone du Network Manager (Europe). Les aéroports hors Europe (Maghreb, Moyen-Orient, Cap-Vert, Sénégal…) sont marqués « Non listé » donc « Standard » par défaut : ils peuvent disposer d'un système CDM local non recensé ici (ex. Istanbul, Dubaï).",False),
("2. La notice de juillet 2025 ne mentionne plus Genève, ni Varsovie (classés CDM dans des versions antérieures), et ces aéroports ne sont de toute façon pas des destinations Transavia France de la liste. Le statut des aéroports peut avoir évolué depuis juillet 2025 : une notice plus récente peut exister sur le NOP Portal d'EUROCONTROL.",False),
("3. Les codes OACI/IATA ont été saisis de façon systématique et vérifiés contre les doublons, mais pas recoupés un par un avec une base officielle (ex. OACI DOC 7910) : à contrôler avant tout usage opérationnel.",False),
("4. Les remarques « Saisonnier » reprennent Wikipédia et peuvent être obsolètes.",False),
]
for i,(txt,b) in enumerate(notes,start=1):
    c=t.cell(i,1,txt); c.font=Font(name=F,size=11 if b else 10,bold=b); c.alignment=Alignment(wrap_text=True,vertical="top")
t.column_dimensions["A"].width=120
wb.save("donnees/terrains_transavia_france_CDM.xlsx")
print(n-1)
