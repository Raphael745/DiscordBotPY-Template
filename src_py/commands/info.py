import discord
from discord import app_commands
from src_py.utils.logger import logger
import platform

async def info_callback(interaction: discord.Interaction):
    logger.debug(f"Exécution de la commande 'info' par {interaction.user.name}.")
    await interaction.response.send_message(f"Ce bot fonctionne avec Python {platform.python_version()} et discord.py v{discord.__version__}.", ephemeral=True)

info_command = app_commands.Command(
    name="info",
    description="Fournit des informations sur le bot.",
    callback=info_callback
)

command_config = {
    "name": "info",
    "command_object": info_command
}
