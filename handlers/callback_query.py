import json
from aiogram import Router, F, types
from utils.startrek_func import update_local_fields, update_type, update_summary
from misc.initial import bot, dp
from Keyboards.keyboard import get_keyboard_mass_inc, get_keyboard_messagesource

router = Router()
dp.include_router(router)


def open_file():
    with open('app/codybotdep/data/title_chats.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data


@router.callback_query(F.data.startswith("type_"))
async def send_type(callback: types.CallbackQuery):
    type_issue = callback.data.split("_")[1]
    if type_issue != 'later':
        update_type(type_issue, callback.message)
    await bot.edit_message_text(f'Выбран тип тикета : {callback.data.split("_")[2]}', chat_id=callback.from_user.id,
                                message_id=callback.message.message_id)
    if type_issue == 'incident':
        await callback.message.answer('Инцидент массовый', reply_markup=get_keyboard_mass_inc())
    else:
        await callback.message.answer('Выберите чат', reply_markup=get_keyboard_messagesource())
    # await callback.message.answer('Выберите раздел', reply_markup=get_keyboard(None))


@router.callback_query(F.data.startswith("mass_"))
async def send_chat(callback: types.CallbackQuery):
    mass = callback.data.split("_")[1]
    data = {'65893e0d1fd30f208459c36f--mas_Inc': mass}
    answer = update_local_fields(data, callback.message)
    if answer is not None:
        await callback.message.answer(f'{answer}')
    await bot.edit_message_text(f'Инцидент массовый: {mass}', chat_id=callback.from_user.id,
                                message_id=callback.message.message_id)
    await callback.message.answer('Выберите чат', reply_markup=get_keyboard_messagesource())

"""
@router.callback_query(F.data.startswith("cat_"))
async def send_category(callback: types.CallbackQuery):
    category = callback.data.split("_")[1]
    update_tag(category, False)
    await bot.edit_message_text(f'Выбран раздел: {category}', chat_id=callback.from_user.id,
                                message_id=callback.message.message_id)
    await callback.message.answer('Выберите чат', reply_markup=get_keyboard(category))
"""


@router.callback_query(F.data.startswith("c_"))
async def send_chat(callback: types.CallbackQuery):
    chat = callback.data.split("_")[1]
    title_chats = open_file()
    t_chat = [v[1] for v in title_chats.items() if v[1].replace(' ','')[:31] == chat]
    data = {'65893e0d1fd30f208459c36f--kanal_dt': 'Telegram',
            '65893e0d1fd30f208459c36f--messageSource': t_chat[0]}
    update_summary(t_chat[0], callback.message)
    answer = update_local_fields(data, callback.message)
    if answer is not None:
        await callback.message.answer(f'{answer}')
    await bot.edit_message_text(f'Выбран чат: {t_chat[0]}', chat_id=callback.from_user.id,
                                message_id=callback.message.message_id)
    # else:
    # await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id)
    # await bot.delete_message(chat_id=callback.from_user.id, message_id=callback.message.message_id - 1)
    # await callback.message.answer('Выберите раздел', reply_markup=get_keyboard(None))
