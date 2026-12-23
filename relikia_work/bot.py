import os
import json
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("relikia")


class RelikiaBot:
    def __init__(self):
        self.config = self._load_config()

    def _load_config(self):
        with open("config.json", "r", encoding="utf-8") as f:
            return json.load(f)

    async def start(self):
        log.info("Iniciando Relikia...")
        await self._load_modules()

    async def _load_modules(self):
        log.info("Modulos carregados")


def main():
    bot = RelikiaBot()
    asyncio.run(bot.start())


if __name__ == "__main__":
    main()
