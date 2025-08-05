from aiogram import Bot, Dispatcher,Router
from startrek_client import Startrek
import tvmauth
import config
from utils.users import Users


bot = Bot(token=config.BOT_TOKEN)
dp = Dispatcher()

clientTVM = tvmauth.TvmClient(tvmauth.TvmApiClientSettings(self_tvm_id=2051785, self_secret=config.SELF_SECRET,
                                                           dsts={"abc": 2012190, "staff": 2001974}))
client = Startrek(useragent='python', base_url='Https://st-api.yandex-team.ru',
                  token=config.ROBOT_TOKEN)
users = Users()
