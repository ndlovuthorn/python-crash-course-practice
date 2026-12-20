current_users = ['raider','i√ory','agent47','fool♪','KingZ']
new_users = ['Raider','kingZ','willdi','man','heya!']
current_users_lower = [user.lower() for user in current_users]
for new_user in new_users:
    if new_user.lower() in current_users_lower:
        print(f'{new_user.title()} already exists,try a different username')
    else:
        print('Username is currently available')
