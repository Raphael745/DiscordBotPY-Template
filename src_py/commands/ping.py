import discord
from discord import app_commands
from src_py.utils.logger import logger

async def ping_callback(interaction: discord.Interaction):
    logger.debug(f"Exécution de la commande 'ping' par {interaction.user.name}.")
    await interaction.response.send_message('Pong!', ephemeral=True)

ping_command = app_commands.Command(
    name="ping",
    description="Répond avec Pong !",
    callback=ping_callback
)

command_config = {
    "name": "ping",
    "command_object": ping_command
}
