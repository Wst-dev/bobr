from random import randint
from time import sleep


def task_proces(task_id: int) -> bool:
    """Якобы функция специальной синхроная типо выполняющая нагрузку, способная как выдавать удачу так и не удачу"""
    sleep_duration = randint(1, 5)
    sleep(sleep_duration)
    if sleep_duration == 3:
        return False
    return True
