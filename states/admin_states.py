from aiogram.fsm.state import State, StatesGroup


class AddCategory(StatesGroup):
    name = State()


class AddCourse(StatesGroup):
    category_id = State()
    name = State()


class AddLesson(StatesGroup):
    course_id = State()
    title = State()
    video = State()


class Broadcast(StatesGroup):
    message = State()


class SupportState(StatesGroup):
    waiting_message = State()
    admin_reply = State()