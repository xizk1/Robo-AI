import os
import asyncio
import sys
import aiohttp
from datetime import datetime
from typing import List, Dict

# цвет для логов
green = '\033[92m'
reset = '\033[0m'

def log(text):
    print(f"{green}{text}{reset}")

log("крытой228 бот старт")
log(f"время {datetime.now().strftime('%H:%M:%S')}")

# путь к пакетам
user_path = r'/usr/local/lib/python3.10/site-packages/'
if user_path not in sys.path:
    sys.path.insert(0, user_path)

try:
    from aiogram import Bot, Dispatcher, types
    from aiogram.filters import Command
    log("библиотеки загружены")
except ImportError as e:
    log(f"ошибка импорта {e}")
    sys.exit(1)

# токены
telegram_token = "8264374692:AAGpJlKSqrhYVELECT3k_DwndVQ-vJi04pM"
mistral_key = "r4BtmD15nJsMfB5pPiE1dBcntrfKjDCB"

log(f"токен бота {telegram_token[:15]}...")

# обработчик mistral ai
class mistral_handler:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.api_url = "https://api.mistral.ai/v1/chat/completions"

    async def get_response(self, messages: List[Dict]) -> str:
        if not self.api_key:
            return "чё то не работает"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "mistral-small",
            "messages": messages,
            "temperature": 0.9,
            "max_tokens": 600
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url,
                    headers=headers,
                    json=payload,
                    timeout=30
                ) as response:

                    if response.status == 200:
                        data = await response.json()
                        return data["choices"][0]["message"]["content"]
                    else:
                        return "чё это"

        except Exception as e:
            return f"чё то {str(e)}"

# основной бот
class krytoi_bot:
    def __init__(self):
        log("инициализация крытой228 бот")
        self.bot = Bot(token=telegram_token)
        self.dp = Dispatcher()

        log("ключ mistral ai есть")
        self.ai = mistral_handler(mistral_key)

        # история
        self.user_history = {}
        self.max_history = 8

        self.setup_handlers()
        log("крытой228 бот готов")

    def setup_handlers(self):
        @self.dp.message(Command("start"))
        async def cmd_start(message: types.Message):
            user_id = message.from_user.id
            username = message.from_user.username or f"юзер_{user_id}"
            log(f"новый юзер айди{user_id} никнейм{username}")

            await message.answer("крытой228 бот запущен\nпиши сообщения")

        @self.dp.message(Command("help"))
        async def cmd_help(message: types.Message):
            log(f"хелп от {message.from_user.id}")
            await message.answer(
                "commands:\n"
                "/start - bot info\n"
                "/help - this help\n"
                "/clear - clear history\n"
                "/status - bot status\n"
                "/ru - russian mode\n"
                "/krytoi - about bot\n"
                "/посхалко - okakvid video\n"
                "/smeshariki - smeshariki video"
            )

        @self.dp.message(Command("clear"))
        async def cmd_clear(message: types.Message):
            user_id = message.from_user.id
            if user_id in self.user_history:
                self.user_history[user_id] = []
            log(f"очистка истории для {user_id}")
            await message.answer("история очищена")

        @self.dp.message(Command("status"))
        async def cmd_status(message: types.Message):
            user_id = message.from_user.id
            history_len = len(self.user_history.get(user_id, []))
            log(f"статус запрос от {user_id} история {history_len}")
            await message.answer(f"статус крытой228\nистория {history_len} сообщений\nбот работает")

        @self.dp.message(Command("krytoi"))
        async def cmd_krytoi(message: types.Message):
            log(f"крытой команда от {message.from_user.id}")
            await message.answer("крытой228 на месте\nкрутой бот с ai")

        @self.dp.message(Command("ru"))
        async def cmd_ru(message: types.Message):
            user_id = message.from_user.id
            log(f"режим ру от {user_id}")
            # очищаем историю для русского режима
            if user_id in self.user_history:
                self.user_history[user_id] = []

            # устанавливаем русский промпт
            self.user_history[user_id].append({
                "role": "system",
                "content": ("Представь, ты тот самый друг из школы, ты чуть чуть туповат, пиши с маленькой буквы всегда, отвечай кратко, не умничай, используй молодежный сленг, ты русский подросток, не улыбайся вот так ), ты можешь чуть чуть матерится, не зацикливайся, ты сидишь дома, тебе 11 лет.")
            })

            await message.answer("режим русский включен\nпиши сообщения\nследующий ответ снова на якутском")

        @self.dp.message(Command("посхалко"))
        async def cmd_poshalko(message: types.Message):
            user_id = message.from_user.id
            log(f"посхалко команда от {user_id}")

            # путь к видео в папке documents
            video_path = r"/home/xizkes/Documents/okakvid.mp4"

            if os.path.exists(video_path):
                try:
                    log(f"видео найдено {video_path}")

                    # читаем файл
                    with open(video_path, 'rb') as f:
                        video_data = f.read()

                    # отправляем видео
                    await message.answer_video(
                        types.BufferedInputFile(
                            video_data,
                            filename="okakvid.mp4"
                        )
                    )

                    log("видео отправлено успешно")

                except Exception as e:
                    log(f"ошибка отправки видео {e}")
                    await message.answer(f"ошибка отправки видео {str(e)}")

            else:
                log("видео не найдено в documents")
                await message.answer("видео okakvid.mp4 не найдено\nположи видео в папку C:\\Users\\Слава\\Documents\\")

        @self.dp.message(Command("smeshariki"))
        async def cmd_smeshariki(message: types.Message):
            user_id = message.from_user.id
            log(f"smeshariki команда от {user_id}")

            # путь к видео смешарики в папке documents
            video_path = r"/home/xizkes/Documents/smesh.mp4"

            if os.path.exists(video_path):
                try:
                    log(f"видео смешарики найдено {video_path}")

                    # читаем файл
                    with open(video_path, 'rb') as f:
                        video_data = f.read()

                    # отправляем видео
                    await message.answer_video(
                        types.BufferedInputFile(
                            video_data,
                            filename="smesh.mp4"
                        )
                    )

                    log("видео смешарики отправлено успешно")

                except Exception as e:
                    log(f"ошибка отправки видео смешарики {e}")
                    await message.answer(f"ошибка отправки видео смешарики {str(e)}")

            else:
                log("видео смешарики не найдено в documents")
                await message.answer("видео смешарики smesh.mp4 не найдено\nположи видео в папку C:\\Users\\Слава\\Documents\\")

        @self.dp.message()
        async def handle_message(message: types.Message):
            if not message.text or message.text.startswith('/'):
                return

            user_id = message.from_user.id
            username = message.from_user.username or f"юзер_{user_id}"
            user_text = message.text

            # логируем сообщение пользователя
            if len(user_text) > 50:
                log_text = user_text[:50]
            else:
                log_text = user_text

            log(f"юзер {username} {log_text}")

            # создаем историю
            if user_id not in self.user_history:
                self.user_history[user_id] = []

            # проверяем какой промпт установлен
            has_system_prompt = False
            current_prompt = ""
            for msg in self.user_history[user_id]:
                if msg.get("role") == "system":
                    has_system_prompt = True
                    current_prompt = msg.get("content", "")
                    break

            # если нет системного промпта, добавляем якутский
            if not has_system_prompt:
                self.user_history[user_id].append({
                    "role": "system",
                    "content": ("Представь, ты тот самый друг из школы, ты чуть чуть туповат, пиши с маленькой буквы всегда, отвечай кратко, не умничай, используй молодежный сленг, ты русский подросток, не улыбайся вот так ), ты можешь чуть чуть матерится, не зацикливайся, ты сидишь дома, тебе 11 лет.")
                })

            # добавляем сообщение
            self.user_history[user_id].append({
                "role": "user",
                "content": user_text
            })

            # ограничиваем историю
            if len(self.user_history[user_id]) > self.max_history * 2:
                self.user_history[user_id] = self.user_history[user_id][-(self.max_history * 2):]

            # показываем печатает
            try:
                await message.bot.send_chat_action(
                    chat_id=message.chat.id,
                    action="typing"
                )
            except:
                pass

            # получаем ответ
            log("получение ответа от mistral ai")
            response = await self.ai.get_response(self.user_history[user_id])

            # логируем ответ бота
            if len(response) > 50:
                log_response = response[:50]
            else:
                log_response = response
            log(f"бот ответ {log_response}")

            # отправляем
            await message.answer(response[:4000])

            # сохраняем в историю
            self.user_history[user_id].append({
                "role": "assistant",
                "content": response[:1000]
            })

    async def run(self):
        log("коннект к телеграм апи")

        try:
            bot_info = await self.bot.get_me()
            log(f"бот авторизован @{bot_info.username}")
            log(f"бот айди {bot_info.id}")
            log("бот стартовал")
            log("ожидание сообщений")
            log("ctrl+c чтобы остановить")

            await self.dp.start_polling(self.bot)

        except Exception as e:
            log(f"ошибка коннекта {e}")

async def main():
    bot = krytoi_bot()
    await bot.run()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log("\nбот остановлен")
