import logging
import os
from datetime import datetime
from colorama import Fore, Style, init

init(autoreset=True)

class CustomFormatter(logging.Formatter):
    FORMATS = {
        logging.DEBUG: Fore.CYAN + "[DEBUG] %(asctime)s - %(message)s" + Style.RESET_ALL,
        logging.INFO: Fore.GREEN + "[INFO] %(asctime)s - %(message)s" + Style.RESET_ALL,
        logging.WARNING: Fore.YELLOW + "[WARN] %(asctime)s - %(message)s" + Style.RESET_ALL,
        logging.ERROR: Fore.RED + "[ERROR] %(asctime)s - %(message)s" + Style.RESET_ALL,
        logging.CRITICAL: Fore.RED + Style.BRIGHT + "[CRITICAL] %(asctime)s - %(message)s" + Style.RESET_ALL
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt, datefmt="%Y-%m-%d %H:%M:%S")
        return formatter.format(record)

class Logger:
    def __init__(self, name='bot_logger', debug_mode=False):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG if debug_mode else logging.INFO)

        # Empêche l'ajout multiple de handlers si le logger est déjà configuré
        if not self.logger.handlers:
            # Console handler
            ch = logging.StreamHandler()
            ch.setFormatter(CustomFormatter())
            self.logger.addHandler(ch)

            # File handler (optionnel, pour les logs persistants)
            if not os.path.exists('logs'):
                os.makedirs('logs')
            fh = logging.FileHandler(f'logs/{datetime.now().strftime("%Y-%m-%d")}.log')
            fh.setFormatter(logging.Formatter("[%(levelname)s] %(asctime)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S"))
            self.logger.addHandler(fh)

    def debug(self, message):
        self.logger.debug(message)

    def info(self, message):
        self.logger.info(message)

    def warn(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def critical(self, message):
        self.logger.critical(message)

    def logBotReady(self, client):
        self.info(f"Le bot '{client.user.tag}' est en ligne !")
        self.info(f"ID du bot : {client.user.id}")
        self.info(f"Nombre de serveurs : {len(client.guilds)}")

    def table(self, title, headers, data):
        self.info(f"--- {title} ---")
        # Calcul de la largeur des colonnes
        col_widths = [len(header) for header in headers]
        for row in data:
            for i, item in enumerate(row):
                if i < len(col_widths):
                    col_widths[i] = max(col_widths[i], len(str(item)))

        # Affichage des en-têtes
        header_line = " | ".join(header.ljust(col_widths[i]) for i, header in enumerate(headers))
        self.info(header_line)
        self.info("-+-".join("-" * col_widths[i] for i in range(len(headers))))

        # Affichage des données
        for row in data:
            data_line = " | ".join(str(item).ljust(col_widths[i]) for i, item in enumerate(row))
            self.info(data_line)
        self.info(f"--- {'-' * len(title)} ---")

# Initialisation du logger
# Pour l'instant, on met debug_mode à False, on pourra le récupérer depuis config.py plus tard
logger = Logger(debug_mode=False)
