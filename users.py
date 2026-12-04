USERS = {1: "alice", 2: "bob"}


def find_user(user_id):
    return USERS.get(user_id)


def get_user_name(user_id):
    user = find_user(user_id)
    return user