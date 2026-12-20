from user import User

from admin import Privileges,Admin

user_1 = Admin('mathew', 'sturjean', 'the_master', 16, 'princeton')
user_1.describe_user()
user_1.privileges.show_privileges()

