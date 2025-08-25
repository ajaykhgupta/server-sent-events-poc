from faker import Faker
import random
import time
from datetime import datetime
import logging

fake = Faker()

log_levels = ['INFO', 'DEBUG', 'WARNING', 'ERROR', 'CRITICAL']

async def generate_log_line():
    level = random.choice(log_levels)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    user = fake.user_name()
    message = fake.sentence(nb_words=8)
    return f"{timestamp} [{level}] {user} - {message}"


