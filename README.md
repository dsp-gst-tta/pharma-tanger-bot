# 💊 Bot Telegram - Pharmacie de Garde Tanger

Bot Telegram qui trouve instantanément la pharmacie de garde la plus proche à Tanger.

## 🎯 Fonctionnalités

- 📍 Géolocalisation automatique
- 🎯 Trouve LA pharmacie la plus proche
- 📏 Distance exacte en km
- ⏱️ Temps estimé (à pied / en voiture)
- 🗺️ Lien Google Maps direct
- 📞 Bouton pour appeler la pharmacie
- 🔄 Mise à jour automatique quotidienne via scraping

## 🚀 Installation

### 1. Créer le Bot Telegram

1. Ouvre Telegram et cherche `@BotFather`
2. Envoie `/newbot`
3. Choisis un nom: `Pharmacie de Garde Tanger`
4. Choisis un username: `PharmaTangerBot` (ou autre)
5. Tu reçois ton **TOKEN** → garde-le précieusement !

### 2. Déployer sur Railway (GRATUIT)

#### Option A: Déploiement automatique via GitHub

1. **Fork ce repo** sur ton compte GitHub

2. Va sur [Railway.app](https://railway.app)
   - Créer un compte (connexion avec GitHub)
   - Clique "New Project"
   - Sélectionne "Deploy from GitHub repo"
   - Choisis ton fork

3. **Ajouter la variable d'environnement:**
   - Dans Railway, clique sur ton projet
   - Onglet "Variables"
   - Ajoute: `TELEGRAM_BOT_TOKEN` = `ton_token_ici`

4. **Déployer:**
   - Railway détecte automatiquement Python
   - Le bot se lance tout seul
   - ✅ C'est prêt !

#### Option B: Déploiement via Render.com (Alternative)

1. Va sur [Render.com](https://render.com)
2. New > Web Service
3. Connect GitHub repo
4. Ajoute la variable d'env `TELEGRAM_BOT_TOKEN`
5. Deploy

### 3. Activer le Scraping Automatique (GitHub Actions)

1. Dans ton repo GitHub, va dans **Settings > Actions > General**
2. Active "Allow all actions"
3. Le workflow tourne automatiquement tous les jours à 1h du matin

### 4. Tester le Bot

1. Ouvre Telegram
2. Cherche ton bot par son username
3. Envoie `/start`
4. Partage ta position
5. 💊 Boom ! La pharmacie la plus proche apparaît

## 📱 Utilisation

**Super simple:**
1. Active ta géoloc sur ton phone
2. Ouvre le bot
3. Envoie n'importe quoi (ou ta position directement)
4. Le bot te répond avec la pharmacie + boutons

**Commandes:**
- `/start` - Démarrer le bot
- Envoie ta position → Résultat instantané

## 🔧 Personnalisation

### Modifier les pharmacies manuellement

Édite `bot.py` ligne 10, section `PHARMACIES_DE_GARDE`:

```python
PHARMACIES_DE_GARDE = [
    {
        "nom": "Pharmacie X",
        "adresse": "Adresse complète",
        "telephone": "0539XXXXXX",
        "lat": 35.7595,
        "lng": -5.8340
    },
    # ...
]
```

### Adapter le scraper

Édite `scraper.py` pour changer la source de données:
- Modifier l'URL du site à scraper
- Adapter les sélecteurs CSS/XPath
- Ajouter géocodage si nécessaire

## 💰 Coûts

**TOUT EST GRATUIT:**
- ✅ Telegram Bot API: Gratuit forever
- ✅ Railway.app: 500h/mois gratuit (largement suffisant)
- ✅ GitHub Actions: 2000 min/mois gratuit
- ✅ OpenStreetMap/Nominatim: Gratuit
- ✅ Hébergement repo: Gratuit

**Total: 0 DH / mois** 🎉

## 🗺️ Sources de données

Actuellement configuré pour scraper:
- telecontact.ma
- annuaire-gratuit.ma
- (À adapter selon disponibilité)

Si tu trouves une meilleure source (RSS feed, API), modifie `scraper.py`.

## 🐛 Debug

Si le bot ne répond pas:
1. Vérifie que Railway/Render est bien déployé
2. Check les logs dans le dashboard
3. Vérifie que le TOKEN est correct
4. Test la géoloc sur Telegram (paramètres du téléphone)

## 📈 Améliorations futures

- [ ] Webhook au lieu de polling (plus efficace)
- [ ] Cache Redis pour performances
- [ ] Support multi-villes
- [ ] Notifications push quand nouvelle pharmacie
- [ ] Stats d'utilisation
- [ ] Mode offline avec dernières données

## 🤝 Contributing

Pull requests bienvenues ! Surtout pour:
- Améliorer le scraper
- Ajouter de nouvelles sources de données
- Optimisations

## 📄 License

MIT - Fais-en ce que tu veux

---

**Made with 💊 pour les urgences nocturnes à Tanger**

*Questions? Ouvre une issue sur GitHub*
