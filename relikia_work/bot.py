import asyncio
import base64
import json
import os
import sys
import time

import aiohttp

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")
API_BASE = os.environ.get("DISCORD_API_BASE", "https://discord.com/api/v10")
ESPERA_FALHA_FATAL = int(os.environ.get("ESPERA_FALHA_FATAL", "300"))


class TokenRecusado(Exception):
    pass


def limpar_token(valor) -> str:
    t = str(valor or "").strip().strip("\"'").strip()
    if t.lower().startswith("bot "):
        t = t[4:].strip()
    return t
