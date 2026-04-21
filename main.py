import asyncio
import logging
import os
from aiohttp import web
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from database.db import init_db

logging.basicConfig(level=logging.INFO)

async def handle(request):
    return web.Response(text="Bot is running!")

async def web_server():
    app = web.Application()
    app.router.add_get('/', handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()
    logging.info(f"Web server started on port {port}")

async def main():
    await init_db()
    
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    from handlers import registration, teacher, student, admin, groups, championship, statistics, manage_groups
    dp.include_router(registration.router)
    dp.include_router(teacher.router)
    dp.include_router(student.router)
    dp.include_router(admin.router)
    dp.include_router(groups.router)
    dp.include_router(championship.router)
    dp.include_router(statistics.router)
    dp.include_router(manage_groups.router)

    await bot.delete_webhook(drop_pending_updates=True)
    
    # Запускаем веб-сервер и бота параллельно
    asyncio.create_task(web_server())
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
