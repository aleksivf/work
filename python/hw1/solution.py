class User:

    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name 
        self.email = email
        self.friends_count = 0
        self.friends = []
    
    def get_profile(self):
    # """Возвращает словарь с профилем: id, name, email, type, friends_count."""
        return { 
            "id" : self.user_id,
            "name" : self.name,
            "email" : self.email,
            "type" : self.type,
            "friends_count" : self.friends_count
                }

    def add_friend(self, other_user):
    # """Добавить друга (взаимно). У обоих friends_count растёт."""
        if self.user_id != other_user.user_id:
            for i in self.friends:
                if other.user_id == i.user_id:
                    return 1
            self.friends.append(other_user)
            self.friends_count += 1
            other_user.friends.append(self)
            other_user.friends_count += 1
            return 0

    def remove_friend(self, other_user):
    # """Удалить друга (взаимно)."""
        if (self.user_id != other_user.user_id):
            for i in self.friends:
                if other.user_id == i.user_id:
                    self.friends.remove(other_user)
                    self.friends_count -= 1
                    other_user.friends.remove(self)
                    other_user.friends_count -= 1
                    return 0
            return 1

    def can_post(self):
    # """Может ли пользователь публиковать контент. Базовый — всегда True."""
        return True 

    def __repr__(self):
        return f"User({self.name})"


class Student(User):

    def __init__(self, user_id, name, email, group, gpa=0):
        super().__init__(self, user_id, name, email, friends_count)
        self.group = group
        self.gpa = gpa
        self.type = "student"
        self.grades = dict()
    
    def can_post(self):
        return self.gpa >= 2.0


class Teacher(User):

    def __init__(self, user_id, name, email, department, courses=None):
        super().__init__(self, user_id, name, email, friends_count)
        self.department = department 
        self.courses = courses if courses is not None else []
        self.type = "teacher"
    
    def assign_grade(self, student, course, grade):
        student.grades.setdefault(course, []).append(grade)


class Admin(User):

    banned_users = []

    def __init__(self, user_id, name, email, permissions=None):
        super().__init__(self, user_id, name, email, friends_count)
        self.permissions = permissions if permissions is not None else []
        self.type = "admin"

    def ban_user(self, user):
        for i in self.banned_users:
            if user.user_id == i.user_id:
                return 1
        self.banned_users.append(user)
        return 0
    def unban_user(self, user):
        for i in self.banned_users:
            if user.user_id == i.user_id:
                self.banned_users.remove(user)
                return 0
        return 1

class Notification:
    
    def __init__(self, notif_type, text, recipient):
# """notif_type: "friend_request", "grade", "message", "ban", "event"."""
        self.notif_type = notif_type
        self.text = text 
        self.recipient = recipient

    def render(self):
        """Возвращает строку с отформатированным уведомлением.
Формат зависит от типа (см. вариант)."""
        prefixes = {
            "friend_request" : "[ЗАЯВКА В ДРУЗЬЯ]",
            "grade" : "[ОЦЕНКА]",
            "message" : "[СООБЩЕНИЕ]",
            "ban" : "[БЛОКИРОВКА]", 
            "event" : "[СОБЫТИЕ]"
        }
        prefix = prefixes.get(self.notif_type, "[УВЕДОМЛЕНИЕ]")
        return f"{prefix} {self.text}"

    def is_urgent(self):
    # """True для ban и grade, False для остальных."""
        return self.notif_type in ("ban", "grade")
    

class Feed:

    def __init__(self):
        self.events = []

    def add_event(self, event_type, user, details=""):
# """Добавить событие. event_type: "post", "friend", "grade", "ban"."""
        self.events.append({
            "type" : event_type,
            "user" : user.name,
            "details" : details          
        })
    
    def get_timeline(self, limit=10):
# """Вернуть последние limit событий (новые первыми)."""
        return reversed(self.events[-limit:])

    def filter_by_user(self, user_name):
# """Вернуть события только указанного пользователя."""
        return [event for event in self.events if event["user"] == user_name]

    
class SocialNetwork:

    def __init__(self, name):
        self.name = name
        self.users = {}
        self.feed = Feed()
        self.notifications = []

    def register(self, user_type, user_id, name, email, **kwargs):
# """Создать и добавить пользователя нужного типа.
# user_type: "student", "teacher", "admin"
# kwargs — доп. параметры (group, gpa, department, permissions, ...).
# Возвращает созданного пользователя."""
        if user_type == "student":
            user = Student(user_id, name, email, kwargs.get("group"), kwargs.get("gpa"))
        elif user_type == "teacher":
            user = Teacher(user_id, name, email, kwargs.get("department"), kwargs.get("courses"))
        elif user_type == "admin":
            user = Admin(user_id, name, email, kwargs.get("permissions"))
        else:
            user = User(user_id, name, email)
        
        self.users[name_id] = user
        return user
    
    def get_user(self, user_id):
        return self.users.get(user_id)

    def send_notification(self, notif_type, text, recipient_id):
# """Создать и отправить уведомление пользователю."""
        recipient = self.get_user(recipient_id)
        if recipient in None:
            return None 
        notif = Notification(notif_type, text, recipient)
        self.notifications.append(notif)
        return notif
    
    def get_user_notifications(self, user_id, urgent_only=False):
# """Вернуть уведомления пользователя.
# Если urgent_only=True — только срочные."""
        user = self.get_user(user_id)
        if user is None :
            return []
        result = [n for n in self.notifications if n.recipient == user]
        if urgent_only:
            result = [n for n in result if n.is_urgent()]
        return result

    def feed_stats(self):
#         """Вернуть словарь со статистикой:
# {"total_users": int, "total_events": int, "total_notifications": int}."""
        return {
            "total_users" : len(self.users),
            "total.events" : len(self.feed.events),
            "total_notifications" : len(self.notifications)
        }