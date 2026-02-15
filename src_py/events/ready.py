import discord
from src_py.utils.logger import logger

async def on_ready(client):
    logger.debug("Événement 'clientReady' déclenché.")
    logger.logBotReady(client)

event_config = {
    "name": "on_ready",
    "once": True,
    "execute": on_ready
}
