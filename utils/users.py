
class Users:

    def __init__(self):
        self.list_users = {}

    def set_prop(self, username, time=None, issue=None):
        if time is None:
            time = self.get_list_user(username, 0)
        if issue is None:
            issue = self.get_list_user(username, 1)
        self.list_users.update({username: [time, issue]})

    def get_time_add(self, username):
        return self.get_list_user(username, 0)

    def get_current_issue(self, username):
        return self.get_list_user(username, 1)

    def get_list_user(self, username, pos):
        if self.list_users.get(username) is None:
            return None
        return self.list_users.get(username)[pos]
