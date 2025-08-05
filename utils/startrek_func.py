import os
from datetime import timedelta, datetime
import requests
import config
from misc.initial import users, client
from utils.check_users import find_person

temp = {}


def save_file(data, file_name):
    with open(file_name, "wb") as file:
        file.write(data.getbuffer())


def update_local_fields(data, message):
    try:
        current_issue = users.get_current_issue(message.chat.username)
        headers = {'Authorization': f'OAuth {config.ROBOT_TOKEN}'}
        r = requests.patch(url=f'https://st-api.yandex-team.ru/v2/issues/{current_issue.key}', headers=headers,
                           json=data)
        if r.status_code != 200:
            return r.text
    except Exception as e:
        return e


def create_issue(name):
    issue = client.issues.create(queue=config.QUEUE, summary=name)
    return issue


def update_comment(message, output, file_name):
    current_issue = users.get_current_issue(message.from_user.username)
    comments = list(current_issue.comments)
    last_name = ''
    if message.forward_from is not None:
        if message.forward_from.last_name is not None:
            last_name = f' {message.forward_from.last_name}'
        forward_from_user = f'{message.forward_from.first_name}{last_name}'
        username = message.forward_from.username
    elif message.forward_sender_name is not None:
        forward_from_user = message.forward_sender_name
        username = ''
    else:
        if message.from_user.last_name is not None:
            last_name = f' {message.from_user.last_name}'
        forward_from_user = f'{message.from_user.first_name}{last_name} Отправленно через бот.'
        username = message.from_user.username

    if message.forward_date is not None:
        date = message.forward_date
    else:
        date = message.date
    login_staff = find_person(username.lower())
    if login_staff is not None and login_staff.json()['result'] != []:
        if username != 'DUTY_SERVICE':
            login_staff = login_staff.json()['result'][0]['login']
            forward_from_user = f'@{login_staff}'

    text_update = f'{forward_from_user} {username} [{(date + timedelta(hours=3)).strftime("%d-%m-%Y %H:%M:%S")}]'

    if current_issue.description is None:
        temp_copy = temp.copy()
        for k, v in temp_copy.items():
            if (message.date - v) > timedelta(minutes=1):
                temp.pop(k)
        time_first_message = message.date
        temp.update({current_issue: message.date})
        last_description = ''
    else:
        time_first_message = temp.get(current_issue)
        last_description = f'{current_issue.description}\n\n'

    add_text = form_text(current_issue, message, output, file_name)  # ХА-ХА

    if (time_first_message is not None) and ((message.date - time_first_message) < timedelta(seconds=2)):
        modified_description = sort_message(f'{last_description}{text_update}\n{add_text}\n\n')
        current_issue.update(description=modified_description,
                             ignore_version_change=True)
    else:
        if comments != [] and comments[-1].createdBy.passportUid == config.UID and comments[-1].text[:-3:-1] == '>}':
            modified_comments = sort_message(f'{comments[-1].text[:-2]}{text_update}\n{add_text}\n\n') + '}>'
            current_issue.comments[comments[-1].id].update(text=modified_comments)
        else:
            current_issue.comments.create(
                text=f'<{{Раскрыть переписку\n{text_update}\n{add_text}\n\n}}>')


def form_text(current_issue, message, output, file_name):
    full_file_name = f'app/codybotdep/data/{file_name}'
    if output is not None:
        save_file(output, full_file_name)
        comments = list(current_issue.comments)
        if comments != [] and comments[-1].createdBy.passportUid == config.UID and comments[-1].text[:-3:-1] == '>}':
            current_issue.comments[comments[-1].id].update(attachments=[full_file_name])
        else:
            current_issue.attachments.create(full_file_name)
        os.remove(full_file_name)

        if message.caption is not None:
            caption = message.caption
        else:
            caption = ''
        return f'![{file_name}](/{current_issue.key}/attachments/{list(current_issue.attachments)[-1].id} =200x)\n {caption}\n'
    else:
        return message.text


def update_summary(messageSource, message):
    current_issue = users.get_current_issue(message.chat.username)
    current_issue.update(
        summary=f'{messageSource}/{current_issue.summary}',
        ignore_version_change=True)  # , tags={'add': [tag]}, ignore_version_change=True)


def update_type(type_issue, message):
    current_issue = users.get_current_issue(message.chat.username)
    d = current_issue.update(type={'key': type_issue}, ignore_version_change=True)


def sort_message(str):
    go = True
    temp_lf_bracket_pos = 0
    old_separator_string_pos = 0
    old_time_string = datetime.strptime('01-01-1970 00:00:00', "%d-%m-%Y %H:%M:%S")
    temp_list = []

    while go:
        lf_bracket_pos = str.find('[', temp_lf_bracket_pos)
        rt_bracket_pos = str.find(']', lf_bracket_pos + 20, lf_bracket_pos + 21)
        if lf_bracket_pos != -1:
            if rt_bracket_pos != -1:
                try:
                    datetime.strptime(str[lf_bracket_pos + 1:rt_bracket_pos], "%d-%m-%Y %H:%M:%S")
                    time_string = datetime.strptime(str[lf_bracket_pos + 1:rt_bracket_pos], "%d-%m-%Y %H:%M:%S")
                    separator_string_pos = str.rfind('\n', None, lf_bracket_pos) + 1
                    if separator_string_pos != -1:
                        temp_list.append((old_time_string, str[old_separator_string_pos:separator_string_pos]))
                        old_separator_string_pos = separator_string_pos
                        temp_lf_bracket_pos = rt_bracket_pos + 1
                        old_time_string = time_string
                except Exception:
                    temp_lf_bracket_pos = lf_bracket_pos + 1
            else:
                temp_lf_bracket_pos = lf_bracket_pos + 1
        else:
            temp_list.append((old_time_string, f'{str[old_separator_string_pos:-2]}\n\n'))
            go = False

    temp_list.sort()
    return ''.join(x[1] for x in temp_list)
