import os
import discord
from discord.ext import commands
from dotenv import load_dotenv
from src_py.utils.logger import logger
from src_py.handlers.event_handler import load_events
from src_py.handlers.command_handler import load_commands
from config import DEBUG

load_dotenv()

logger.debug('Démarrage du script principal du bot Python.')
logger.debug(f'Mode débogage activé : {DEBUG}')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

logger.debug('Client Discord Python initialisé avec les intents spécifiés.')

@bot.event
async def on_ready():
    logger.debug("Événement 'on_ready' déclenché dans main.py.")
    
    logger.info('Démarrage du chargement des événements...')
    await load_events(bot)
    logger.info('Chargement des événements terminé.')
    
    logger.info('Démarrage du chargement des commandes...')
    await load_commands(bot)
    logger.info('Chargement des commandes terminé.')

def handle_unhandled_exceptions(loop, context):
    msg = context.get("exception", context["message"])
    logger.error(f"Exception non interceptée dans la boucle d'événements : {msg}")
    if "exception" in context:
        logger.debug(f"Détails de l'exception : {context['exception']}")

import asyncio
loop = asyncio.get_event_loop()
loop.set_exception_handler(handle_unhandled_exceptions)

logger.info('Tentative de connexion à Discord...')
token = os.getenv('TOKEN')
if token:
    try:
        bot.run(token)
        logger.info('Connexion à Discord réussie.')
    except discord.LoginFailure:
        logger.error("Échec de la connexion à Discord : Le TOKEN est invalide.")
    except Exception as e:
        logger.error(f"Échec de la connexion à Discord : {e}")
else:
    logger.error("Le TOKEN Discord n'est pas défini dans les variables d'environnement.")

logger.debug("Fin du script principal du bot Python.")
