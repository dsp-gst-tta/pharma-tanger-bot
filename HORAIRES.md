# ⏰ Gestion des Horaires Jour/Nuit

## Principe au Maroc

Les pharmacies de garde au Maroc fonctionnent en **2 rotations par jour** :

- **🌞 Garde de JOUR** : 8h00 → 20h00
- **🌙 Garde de NUIT** : 20h00 → 8h00 (lendemain)

## Comment ça marche dans le bot

### 1. Structure des données

```json
{
  "2025-02-16": {
    "jour": [
      { "nom": "Pharmacie A", ... },
      { "nom": "Pharmacie B", ... }
    ],
    "nuit": [
      { "nom": "Pharmacie C", ... }
    ]
  }
}
```

### 2. Logique de sélection

Le bot détermine automatiquement quelle rotation utiliser :

**Exemple à 15h (après-midi)**
- Heure: 15h → entre 8h et 20h
- ✅ Utilise les pharmacies de **"jour"**

**Exemple à 22h (soirée)**
- Heure: 22h → après 20h
- ✅ Utilise les pharmacies de **"nuit"**

**Exemple à 2h du matin**
- Heure: 2h → avant 8h
- ✅ Utilise les pharmacies de **"nuit" du jour PRÉCÉDENT**
- (Car la garde de nuit commence à 20h la veille)

### 3. Cas particuliers

#### Entre minuit et 8h du matin

Le bot est intelligent : si tu demandes à 3h du matin, il comprend que tu es encore sur la garde de nuit qui a commencé hier à 20h.

```python
if now.hour < 8:
    # On utilise la garde de nuit d'HIER
    date_key = hier
    shift = "nuit"
```

#### À exactement 20h

C'est le changement de garde. Le bot bascule automatiquement sur la garde de nuit.

## Affichage pour l'utilisateur

Le bot affiche clairement le shift actuel :

```
☀️ Garde de jour (8h-20h)
💊 Pharmacie El Andalous
📍 Avenue Mohammed VI
...
```

ou

```
🌙 Garde de nuit (20h-8h)
💊 Pharmacie Centrale
📍 Place du 9 Avril
...
```

## Mise à jour des données

### Scraping quotidien

Le scraper GitHub Actions tourne **1 fois par jour à 1h du matin**.

Il récupère :
- Les pharmacies de garde pour **aujourd'hui** (jour + nuit)
- Les **7 prochains jours** (si dispo sur le site source)

### Format attendu du site source

La plupart des sites marocains organisent les données comme ça :

```html
<div class="date-section">
  <h2>Dimanche 16 Février 2025</h2>
  
  <div class="garde-jour">
    <h3>Garde de jour (8h-20h)</h3>
    <div class="pharmacy-item">...</div>
    <div class="pharmacy-item">...</div>
  </div>
  
  <div class="garde-nuit">
    <h3>Garde de nuit (20h-8h)</h3>
    <div class="pharmacy-item">...</div>
  </div>
</div>
```

Le scraper adapte automatiquement selon la structure du site.

## Fallback

Si **aucune donnée** n'est disponible (site down, scraping échoué), le bot :

1. Génère des données de test pour 7 jours
2. Fait une rotation automatique des pharmacies
3. Affiche quand même un résultat (mieux que rien)

## Pour l'admin du bot

### Vérifier les données actuelles

```bash
# Se connecter au serveur (Railway/Render)
cat pharmacies_data.json
```

Tu verras :
```json
{
  "last_update": "2025-02-16T14:30:00",
  "data": {
    "2025-02-16": {
      "jour": [...],
      "nuit": [...]
    }
  }
}
```

### Forcer une mise à jour manuelle

Sur Railway/Render :
```bash
python scraper.py
```

Ou via GitHub Actions :
- Va sur le repo GitHub
- Actions → Update Pharmacies
- "Run workflow"

### Ajouter manuellement des pharmacies

Édite `bot.py` et modifie le dictionnaire `PHARMACIES_DE_GARDE` :

```python
PHARMACIES_DE_GARDE = {
    "2025-02-16": {
        "jour": [
            {
                "nom": "Nouvelle Pharmacie",
                "adresse": "Adresse exacte",
                "telephone": "0539XXXXXX",
                "lat": 35.7XXX,
                "lng": -5.8XXX
            }
        ],
        "nuit": [...]
    }
}
```

Redéploie le bot.

## Timezone

Le bot utilise l'heure **locale du serveur**. 

Si Railway/Render est en UTC, configure la timezone :
```bash
# Dans Railway/Render : Variables d'environnement
TZ=Africa/Casablanca
```

---

**Résumé simplifié pour les utilisateurs :**

*"Le bot sait automatiquement si c'est le jour ou la nuit. Tu n'as rien à faire, envoie juste ta position."* 🎯
