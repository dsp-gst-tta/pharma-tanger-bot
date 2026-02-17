import os
import math
from datetime import datetime, timedelta
from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Ton token Telegram (à obtenir via @BotFather)
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', 'TON_TOKEN_ICI')

# Base de données des pharmacies de garde à Tanger
# Structure: date, horaire (jour/nuit), liste de pharmacies
# À mettre à jour via scraping automatique
# 
# HORAIRES:
# - Jour: 8h00 → 20h00
# - Nuit: 20h00 → 8h00
PHARMACIES_DE_GARDE = {
    # Format: "YYYY-MM-DD"
    "2025-02-16": {
        "jour": [  # 8h-20h
            {
                "nom": "Pharmacie El Andalous",
                "adresse": "Avenue Mohammed VI, Tanger",
                "telephone": "0539942785",
                "lat": 35.7595,
                "lng": -5.8340
            },
            {
                "nom": "Pharmacie Atlas",
                "adresse": "Boulevard Pasteur, Tanger",
                "telephone": "0539931842",
                "lat": 35.7697,
                "lng": -5.8114
            }
        ],
        "nuit": [  # 20h-8h
            {
                "nom": "Pharmacie Centrale",
                "adresse": "Place du 9 Avril, Tanger",
                "telephone": "0539943291",
                "lat": 35.7665,
                "lng": -5.8037
            },
            {
                "nom": "Pharmacie La Perle",
                "adresse": "Rue de la Liberté, Tanger",
                "telephone": "0539327155",
                "lat": 35.7744,
                "lng": -5.8109
            }
        ]
    },
    "2025-02-17": {
        "jour": [
            {
                "nom": "Pharmacie Malabata",
                "adresse": "Route de Malabata, Tanger",
                "telephone": "0539349218",
                "lat": 35.7892,
                "lng": -5.7803
            }
        ],
        "nuit": [
            {
                "nom": "Pharmacie Gzenaya",
                "adresse": "Quartier Gzenaya, Tanger",
                "telephone": "0539318864",
                "lat": 35.7512,
                "lng": -5.8245
            }
        ]
    }
    # Le scraper ajoute automatiquement les jours suivants
}

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calcule la distance entre deux points GPS (formule Haversine)"""
    R = 6371  # Rayon de la Terre en km
    
    lat1_rad = math.radians(lat1)
    lat2_rad = math.radians(lat2)
    delta_lat = math.radians(lat2 - lat1)
    delta_lon = math.radians(lon2 - lon1)
    
    a = (math.sin(delta_lat / 2) ** 2 +
         math.cos(lat1_rad) * math.cos(lat2_rad) *
         math.sin(delta_lon / 2) ** 2)
    
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

def get_current_shift():
    """
    Détermine si on est en garde de jour ou de nuit
    Jour: 8h00 → 20h00
    Nuit: 20h00 → 8h00 (lendemain)
    """
    now = datetime.now()
    current_hour = now.hour
    
    if 8 <= current_hour < 20:
        return "jour", "☀️ Garde de jour (8h-20h)"
    else:
        return "nuit", "🌙 Garde de nuit (20h-8h)"

def get_pharmacies_for_today():
    """
    Récupère les pharmacies de garde selon la date et l'heure actuelles
    """
    now = datetime.now()
    today_key = now.strftime("%Y-%m-%d")
    
    # Si l'heure est entre minuit et 8h, on est encore sur la garde de nuit d'hier
    if now.hour < 8:
        yesterday = now - timedelta(days=1)
        date_key = yesterday.strftime("%Y-%m-%d")
        shift = "nuit"
    else:
        date_key = today_key
        shift, _ = get_current_shift()
    
    # Récupérer les pharmacies
    if date_key in PHARMACIES_DE_GARDE:
        pharmacies = PHARMACIES_DE_GARDE[date_key].get(shift, [])
        return pharmacies, shift
    else:
        # Si pas de données pour aujourd'hui, utiliser les données les plus récentes
        # (à améliorer avec un fallback ou une alerte)
        return [], shift

def find_nearest_pharmacy(user_lat, user_lng):
    """Trouve la pharmacie la plus proche parmi celles de garde actuellement"""
    pharmacies, shift = get_pharmacies_for_today()
    
    if not pharmacies:
        return None, shift
    
    nearest = None
    min_distance = float('inf')
    
    for pharmacy in pharmacies:
        distance = calculate_distance(user_lat, user_lng, pharmacy['lat'], pharmacy['lng'])
        if distance < min_distance:
            min_distance = distance
            nearest = pharmacy.copy()
            nearest['distance'] = distance
    
    return nearest, shift

def estimate_time(distance_km, mode='driving'):
    """Estime le temps de trajet"""
    if mode == 'walking':
        speed = 5  # km/h à pied
    else:
        speed = 30  # km/h en voiture en ville
    
    minutes = (distance_km / speed) * 60
    
    if minutes < 1:
        return "< 1 min"
    elif minutes < 60:
        return f"{int(minutes)} min"
    else:
        hours = int(minutes // 60)
        mins = int(minutes % 60)
        return f"{hours}h{mins:02d}"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler pour la commande /start"""
    keyboard = [[KeyboardButton("📍 Envoyer ma position", request_location=True)]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)
    
    message = (
        "💊 *Pharmacie de Garde - Tanger*\n\n"
        "Salut ! Je trouve la pharmacie de garde la plus proche de toi.\n\n"
        "📍 Clique sur le bouton ci-dessous pour partager ta position\n"
        "✍️ Ou écris n'importe quoi après avoir activé la géoloc"
    )
    
    await update.message.reply_text(
        message,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def handle_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler quand l'utilisateur envoie sa position"""
    location = update.message.location
    user_lat = location.latitude
    user_lng = location.longitude
    
    # Déterminer le shift actuel
    shift_key, shift_label = get_current_shift()
    
    # Trouver la pharmacie la plus proche
    nearest, shift = find_nearest_pharmacy(user_lat, user_lng)
    
    if not nearest:
        await update.message.reply_text(
            f"❌ Pas de données pour les pharmacies de garde aujourd'hui.\n\n"
            f"Les données sont mises à jour automatiquement chaque jour.\n"
            f"Réessaye dans quelques heures ou contacte l'admin du bot.",
            parse_mode='Markdown'
        )
        return
    
    distance_km = nearest['distance']
    time_walking = estimate_time(distance_km, 'walking')
    time_driving = estimate_time(distance_km, 'driving')
    
    # Créer le lien Google Maps
    maps_url = f"https://www.google.com/maps/dir/?api=1&origin={user_lat},{user_lng}&destination={nearest['lat']},{nearest['lng']}&travelmode=driving"
    
    # Emoji selon le shift
    shift_emoji = "☀️" if shift == "jour" else "🌙"
    shift_text = "Garde de jour (8h-20h)" if shift == "jour" else "Garde de nuit (20h-8h)"
    
    # Message de réponse
    response = (
        f"{shift_emoji} *{shift_text}*\n\n"
        f"💊 *{nearest['nom']}*\n\n"
        f"📍 {nearest['adresse']}\n"
        f"📞 `{nearest['telephone']}`\n\n"
        f"📏 Distance: *{distance_km:.2f} km*\n"
        f"🚶 À pied: {time_walking}\n"
        f"🚗 En voiture: {time_driving}\n\n"
        f"_Mise à jour: {datetime.now().strftime('%d/%m/%Y %H:%M')}_"
    )
    
    # Boutons d'action
    keyboard = [
        [
            InlineKeyboardButton("🗺️ Itinéraire", url=maps_url),
            InlineKeyboardButton("📞 Appeler", url=f"tel:{nearest['telephone']}")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        response,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handler pour n'importe quel message texte"""
    # Vérifier si l'utilisateur a partagé sa position récemment
    # Sinon, lui demander de le faire
    
    keyboard = [[KeyboardButton("📍 Envoyer ma position", request_location=True)]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        "📍 Partage ta position pour que je trouve la pharmacie la plus proche !",
        reply_markup=reply_markup
    )

def main():
    """Démarrer le bot"""
    # Créer l'application
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Ajouter les handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.LOCATION, handle_location))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    
    # Démarrer le bot
    print("🤖 Bot démarré...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
