from datetime import timedelta
from aiogram import Router, types, F
from aiogram.filters.command import Command, CommandObject
from aiogram.types import MessageEntity

import config
from Keyboards.keyboard import get_keyboard_type_issue
import misc.initial
import io
from handlers.filter_users import IsUserinDS
from utils import startrek_func
from misc.initial import client, bot, dp, users

router = Router()
dp.include_router(router)


def set_filename_object(message_object, name_date, type):
    if message_object.file_name is not None:
        return message_object.file_name
    else:
        return f'{type.split("/")[0]}_{name_date}.{type.split("/")[1]}'


def get_type_downloadable_object(message):
    if message.forward_date is not None:
        date = message.forward_date
    else:
        date = message.date
    name_date = (date + timedelta(hours=3)).strftime("%d-%m-%Y_%H-%M-%S")
    if message.photo is not None:
        return message.photo[-1], f'photo_{name_date}.jpg'
    if message.sticker is not None:
        return message.sticker, f'sticker_{name_date}.tgs'
    if message.voice is not None:
        return message.voice, f'voice_{name_date}.ogg'
    if message.animation is not None:
        return message.animation, set_filename_object(message.animation, name_date, 'animation/mp4')
    if message.audio is not None:
        return message.audio, set_filename_object(message.audio, name_date, 'audio/mp3')
    if message.video is not None:
        return message.video, set_filename_object(message.video, name_date, 'video/mp4')
    if message.document is not None:
        return message.document, set_filename_object(message.document, name_date, 'document/')


@router.message(IsUserinDS())
async def filter_user(message: types.Message):
    await message.answer(f'Сообщения пользователя {message.from_user.username} игнорируются')


@router.message(Command(commands=["new", "туц", "новый", "yjdsq"], ignore_case=True))
async def command_new(message: types.Message, command: CommandObject):
    if command.args is None:
        summary_issue = 'Новый тикет'
        await message.answer(f'Создается тикет с названием по умолчанию. Поменяй его в ручную')
    else:
        summary_issue = command.args

    current_issue = startrek_func.create_issue(summary_issue)
    users.set_prop(message.from_user.username, issue=current_issue)
    current_issue_key = f'{config.QUEUE}-{current_issue.key[len(config.QUEUE)+1:len(current_issue.key)]}'
    text_answer = 'Создан тикет: '
    entity = MessageEntity(type="text_link", offset=len(text_answer),
                           length=len(current_issue_key),
                           url=f'https://st.yandex-team.ru/{current_issue_key}')
    await message.answer(f'{text_answer}{current_issue_key}', entities=[entity])
    await message.answer(f'Выберите тип тикета', reply_markup=get_keyboard_type_issue())


@router.message(Command(commands=["тикет", "nbrtn", "текущий", "ntreobq", "current", "сгккуте"], ignore_case=True))
async def command_set_issue(message: types.Message, command: CommandObject):
    issue = f'{config.QUEUE}-{command.args}'
    try:
        current_issue = client.issues[issue]
        users.set_prop(message.from_user.username, issue=current_issue)
        text_answer = 'Текущий тикет: '
        entity = MessageEntity(type="text_link", offset=len(text_answer),
                               length=len(issue),
                               url=f'https://st.yandex-team.ru/{issue}')
        await message.answer(f'{text_answer}{issue}', entities=[entity], )
    except Exception:
        await message.answer(f'Не найден тикет {issue}')


@router.message(F.sticker | F.audio | F.video | F.animation | F.voice | F.document | F.photo)
async def echo_gif(message: types.Message):
    if users.get_current_issue(message.from_user.username) is not None:
        output = io.BytesIO()
        downloadable_object, file_name = get_type_downloadable_object(message)

        await (bot.download(
            downloadable_object,
            destination=output))

        startrek_func.update_comment(message, output, file_name)
    else:
        await message.answer(f'Не установлен активный тикет')


@router.message()
async def income_message(message: types.Message):
    if users.get_current_issue(message.from_user.username) is not None:
        startrek_func.update_comment(message, None, None)
    else:
        await message.answer(f'Не установлен активный тикет')
