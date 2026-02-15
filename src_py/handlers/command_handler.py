import os
import importlib.util
from src_py.utils.logger import logger
import discord
from discord.ext import commands

async def load_commands(bot):
    logger.debug("Démarrage du gestionnaire de commandes Python.")
    commands_dir = os.path.join(os.path.dirname(__file__), '..', 'commands')
    command_files = [f for f in os.listdir(commands_dir) if f.endswith('.py') and not f.startswith('__')]
    logger.debug(f"Trouvé {len(command_files)} fichiers de commandes.")

    loaded_command_names = []
    
    for file_name in command_files:
        file_path = os.path.join(commands_dir, file_name)
        module_name = file_name[:-3]

        logger.debug(f"Tentative de chargement du fichier de commande : {file_path}")
        try:
            spec = importlib.util.spec_from_file_location(module_name, file_path)
            command_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(command_module)

            command_config = getattr(command_module, 'command_config', None)

            if command_config and isinstance(command_config, dict):
                command_name = command_config.get("name")
                command_object = command_config.get("command_object")

                if command_name and command_object and isinstance(command_object, discord.app_commands.Command):
                    bot.tree.add_command(command_object)
                    loaded_command_names.append([command_name, 'Chargée'])
                    logger.debug(f"Commande '{command_name}' ajoutée à l'arbre de commandes.")
                else:
                    logger.warn(f"Le fichier de commande {file_name} ne contient pas de configuration de commande valide ou l'objet de commande n'est pas un app_commands.Command.")
            else:
                logger.warn(f"Le fichier de commande {file_name} ne contient pas de dictionnaire 'command_config'.")

        except Exception as error:
            logger.error(f"Erreur lors du chargement de la commande depuis {file_name}: {error}")

    if loaded_command_names:
        logger.table("COMMANDES CHARGÉES", ['Nom de la Commande', 'Statut'], loaded_command_names)
        logger.debug(f"Total de {len(loaded_command_names)} commandes chargées.")
    else:
        logger.warn('Aucune commande trouvée à charger.')
        logger.debug('Aucune commande n\'a été chargée.')
    
    logger.info('Début du rafraîchissement des commandes slash (/) de l\'application...')
    try:
        await bot.tree.sync()
        logger.info('Commandes slash (/) de l\'application rechargées globalement.')
        logger.debug('Commandes globales enregistrées avec succès.')

        guild_id = os.getenv('GUILD_ID')
        if guild_id:
            guild = discord.Object(id=int(guild_id))
            await bot.tree.sync(guild=guild)
            logger.info(f'Commandes slash (/) de l\'application rechargées pour le serveur {guild_id}.')
            logger.debug('Commandes de guilde enregistrées avec succès.')

    except Exception as error:
        logger.error(f"Échec du rechargement des commandes slash (/) de l'application : {error}")
    logger.debug("Fin du gestionnaire de commandes Python.")
