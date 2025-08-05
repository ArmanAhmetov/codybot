import json
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import TYPES_ISSUE


def get_keyboard_type_issue():
    builder = InlineKeyboardBuilder()
    for k, v in TYPES_ISSUE.items():
        builder.button(text=v, callback_data=f'type_{k}_{v}')
    builder.adjust(1)

    return builder.as_markup()


def get_keyboard_mass_inc():
    builder = InlineKeyboardBuilder()
    builder.button(text='Да', callback_data=f'mass_Да')
    builder.button(text='Нет', callback_data=f'mass_Нет')
    builder.adjust(1)

    return builder.as_markup()


def open_file():
    with open('app/codybotdep/data/title_chats.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data


def get_keyboard_messagesource():
    title_chats = open_file()
    builder = InlineKeyboardBuilder()
    for k, v in sorted(title_chats.items(), key=lambda x: x[1].strip("[").lower()):
        ch = v.replace(" ", "")[:31]
        builder.button(text=v, callback_data=f'c_{ch}')
    builder.adjust(1)

    return builder.as_markup()
