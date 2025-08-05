from aiohttp import web
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiogram.types import FSInputFile
import logging
from misc.initial import dp, bot
import handlers.messages, handlers.callback_query
from aiogram import Bot
import config


async def on_startup(bot: Bot) -> None:
    await bot.set_webhook(f"{config.BASE_WEBHOOK_URL}{config.WEBHOOK_PATH}", secret_token=config.SECRET_TOKEN, certificate=FSInputFile('/etc/ssl/certs/YandexInternalRootCA.pem', 'rb'))


def main():
    dp.startup.register(on_startup)
    app = web.Application()
    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=config.SECRET_TOKEN
    )
    webhook_requests_handler.register(app, path=config.WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)

    web.run_app(app, host=config.WEB_SERVER_HOST, port=config.WEB_SERVER_PORT)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    main()
