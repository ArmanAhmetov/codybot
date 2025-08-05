from aiogram.filters import BaseFilter
from aiogram.types import Message
from utils.check_users import check_user


class IsUserinDS(BaseFilter):

    async def __call__(self, message: Message):
        return check_user(message.from_user.username)

