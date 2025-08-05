import hashlib
import os
import socket

BOT_TOKEN = os.environ['BOT_TOKEN']

WEB_SERVER_PORT = 80 #os.environ['WEB_SERVER_PORT']
WEB_SERVER_HOST = socket.gethostname()
BASE_WEBHOOK_URL = os.environ['BASE_WEBHOOK_URL']
WEBHOOK_PATH = '/codybot/' + hashlib.sha256(BOT_TOKEN.encode('UTF-8')).hexdigest()
MAX_USER_TIME_RELEVANCE = 60
TYPES_ISSUE = {'incident': 'Инцидент', 'task': 'Задача', 'serviceRequest': 'Запрос на обслуживание',
               'later': 'Установлю позже'}
ROBOT_TOKEN = os.environ['ROBOT_TOKEN']
SERVICE_ID = 39402
SECRET_TOKEN = os.environ['SECRET_TOKEN']
SELF_SECRET = os.environ['SELF_SECRET']
QUEUE = os.environ['QUEUE']
UID = 1120000001058161