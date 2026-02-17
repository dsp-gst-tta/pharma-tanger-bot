# 🚀 DÉMARRAGE RAPIDE

## En 5 minutes chrono ⏱️

### Étape 1: Créer ton bot (2 min)

1. Ouvre Telegram
2. Cherche **@BotFather**
3. Envoie: `/newbot`
4. Nom: `Pharmacie Tanger`
5. Username: `PharmaTangerBot` (ou ce que tu veux)
6. **COPIE LE TOKEN** qu'il te donne

### Étape 2: Déployer (2 min)

**Option facile - Railway.app:**

1. Va sur https://railway.app
2. Connexion avec GitHub
3. "New Project" > "Deploy from GitHub"
4. Donne accès à ce repo
5. Dans "Variables", ajoute:
   - Nom: `TELEGRAM_BOT_TOKEN`
   - Valeur: colle ton token
6. Deploy automatique ✅

**Option alternative - Render.com:**

1. https://render.com
2. "New" > "Web Service"
3. Connect GitHub
4. Variable env: `TELEGRAM_BOT_TOKEN`
5. Deploy

### Étape 3: Tester (1 min)

1. Ouvre Telegram
2. Cherche ton bot
3. `/start`
4. Partage ta position
5. **Voilà !** 💊

---

## Flow d'utilisation

```
Toi: *ouvre le bot*
Toi: pharma open?
Bot: 📍 Partage ta position!
Toi: *partage position*
Bot: 💊 Pharmacie El Andalous
     📍 Avenue Mohammed VI
     📏 1.2 km
     🚗 4 min
     [🗺️ Itinéraire] [📞 Appeler]
```

---

## C'est tout !

**0 ligne de code à écrire**
**0 DH à payer**
**Forever gratuit**

Le bot tourne 24/7 sur le cloud.
Les données se mettent à jour automatiquement chaque nuit.

---

## Problème ?

**Le bot ne répond pas:**
- Vérifie que Railway/Render est bien "Running" (pas "Sleeping")
- Check le token dans les variables d'environnement
- Regarde les logs dans le dashboard

**La géoloc ne marche pas:**
- Active la localisation dans Telegram (Paramètres > Confidentialité)
- Autorise l'accès à ta position pour Telegram

**Les pharmacies ne sont pas à jour:**
- Le scraper tourne automatiquement chaque nuit
- Tu peux les modifier manuellement dans `bot.py`

---

**Des questions ?** Ouvre une issue sur GitHub ou DM sur Telegram 😉
