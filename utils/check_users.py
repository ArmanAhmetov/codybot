import time
import requests
from misc.initial import users, clientTVM
from config import MAX_USER_TIME_RELEVANCE, SERVICE_ID


def check_user_in_abc(uid):
    try:
        headers = {'X-Ya-Service-Ticket': clientTVM.get_service_ticket_for("abc")}
        r = requests.get(url=f'https://abc-back.yandex-team.ru/api/v4/services/members/?person__uid={uid}',
                         headers=headers)
        if r.status_code == 200:
            if r.json()['results']:
                for item in r.json()['results']:
                    if item['service']['id'] == SERVICE_ID:
                        return True

    except Exception as e:
        print(e)
    return False


def find_person(username):
    try:
        headers = {'X-Ya-Service-Ticket': clientTVM.get_service_ticket_for("staff")}
        r = requests.post(url="https://staff-api.yandex-team.ru/v3/persons",
                          data={"telegram_accounts.value_lower": username},
                          headers=headers)
        if r.status_code == 200:
            return r.json()
    except Exception as e:
        print(e)
    return None


def check_user_in_service(username):
    r = find_person(username.lower())
    if r is not None:
        for person in r['result']:     
            if not person['official']['is_dismissed']:
                return check_user_in_abc(person['uid'])

    return False


def check_user(username):
    time_add = users.get_time_add(username)
    if time_add is None or (time.time() - time_add) > MAX_USER_TIME_RELEVANCE * 60:
        if check_user_in_service(username):
            users.set_prop(username, time=time.time())
            return False
        return True
    return False
