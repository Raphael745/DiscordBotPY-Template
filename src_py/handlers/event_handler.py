import os
import importlib.util
from src_py.utils.logger import logger
import discord

async def load_events(bot):
    logger.debug("Démarrage du gestionnaire d'événements Python.")
    events_dir = os.path.join(os.path.dirname(__file__), '..', 'events')
    event_files = [f for f in os.listdir(events_dir) if f.endswith('.py') and not f.startswith('__')]
    logger.debug(f"Trouvé {len(event_files)} fichiers d'événements.")

    loaded_event_names = []

    for file_name in event_files:
        file_path = os.path.join(events_dir, file_name)
        module_name = file_name[:-3]
        
        logger.debug(f"Tentative de chargement du fichier d'événement : {file_path}")
        try:
            spec = importlib.util.spec_from_file_location(module_name, file_path)
            event_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(event_module)
            
            event_config = getattr(event_module, 'event_config', None)

            if event_config and isinstance(event_config, dict):
                event_name = event_config.get("name")
                event_execute = event_config.get("execute")
                event_once = event_config.get("once", False)

                if event_name and event_execute:
                    if event_once:
                        async def once_wrapper(*args, **kwargs):
                            bot.remove_listener(once_wrapper, event_name)
                            await event_execute(*args, **kwargs)
                        bot.add_listener(once_wrapper, event_name)
                        logger.debug(f"Événement '{event_name}' enregistré comme 'once'.")
                    else:
                        bot.add_listener(event_execute, event_name)
                        logger.debug(f"Événement '{event_name}' enregistré comme 'on'.")
                    
                    loaded_event_names.append([event_name, 'Une fois' if event_once else 'Toujours'])
                else:
                    logger.warn(f"Le fichier d'événement {file_name} ne contient pas de configuration d'événement valide.")
            else:
                logger.warn(f"Le fichier d'événement {file_name} ne contient pas de dictionnaire 'event_config'.")

        except Exception as error:
            logger.error(f"Erreur lors du chargement de l'événement depuis {file_name}: {error}")

    if loaded_event_names:
        logger.table("ÉVÉNEMENTS CHARGÉS", ['Nom de l\'Événement', 'Type'], loaded_event_names)
        logger.debug(f"Total de {len(loaded_event_names)} événements chargés.")
    else:
        logger.warn('Aucun événement trouvé à charger.')
        logger.debug('Aucun événement n\'a été chargé.')
    logger.debug("Fin du gestionnaire d'événements Python.")
