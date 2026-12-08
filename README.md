# Planisphère des escales Transavia France (CDM / Advanced / Standard)

## Contenu
- generer_excel.py : crée donnees/terrains_transavia_france_CDM.xlsx (codes OACI/IATA, ville, type CDM/Standard)
- pts.py : lit l'Excel, ajoute les coordonnées GPS (saisies à la main, approximatives) -> donnees/pts.json
- build.mjs : projette la carte (Natural Earth 1) et génère sortie/planisphere_escales_transavia_france.html
- sortie/ : page HTML autonome (ouvrable directement dans un navigateur)

## Utilisation
    pip install -r requirements.txt
    npm install
    python generer_excel.py      # optionnel : régénère l'Excel
    python pts.py                # Excel -> donnees/pts.json
    node build.mjs               # -> sortie/planisphere_escales_transavia_france.html

## Sources et limites
- Statut CDM : EUROCONTROL NOM-IN/25-019 (24/07/2025). CDM = "CDM airport" + "ANI airport" ; Advanced = "Advanced ATC TWR" ; Standard = le reste (dont hors zone Eurocontrol).
- Liste des escales compilée le 07/12/2026 (Wikipédia, site Transavia, presse) : à vérifier sur transavia.com.
- Codes et coordonnées saisis de mémoire : à contrôler avant usage opérationnel.
