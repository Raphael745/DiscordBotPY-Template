import discord
from src_py.utils.logger import logger

async def on_interaction(interaction: discord.Interaction):
    logger.debug(f"Interaction reçue : {interaction.id}, type : {interaction.type}")

    if interaction.type == discord.InteractionType.application_command:
        logger.debug(f"Interaction de commande d'application '{interaction.command.name}' détectée. La gestion est déléguée à l'arbre de commandes.")
        pass
    elif interaction.type == discord.InteractionType.component:
        logger.info(f"Interaction de composant détectée : {interaction.data['custom_id']}")
        pass
    elif interaction.type == discord.ModalSubmitInteraction:
        logger.info(f"Soumission de modal détectée : {interaction.custom_id}")
        pass
    else:
        logger.debug(f"Type d'interaction non géré explicitement ici : {interaction.type}")


event_config = {
    "name": "on_interaction",
    "once": False,
    "execute": on_interaction
}
