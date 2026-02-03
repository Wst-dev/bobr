from random import randint, choices
import string
from uuid import UUID
from time import sleep


def task_proces(task_id: UUID) -> str | None:
    print(task_id)
    """Якобы функция специальной синхроная типо выполняющая нагрузку, способная как выдавать ответ так и нечего"""
    sleep_duration = randint(1, 5)
    sleep(sleep_duration)
    if sleep_duration == 3:
        return None
    return "".join(choices(string.ascii_letters + string.digits, k=randint(4, 250)))
