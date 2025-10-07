# conftest.py
import pytest
import time
import os
from config import CONFIG

@pytest.fixture(autouse=True)
def append_stats_to_file(request):
    # path to the statistic file
    stats_file = "stat.txt"

    # getting statistic
    def get_load_avg():
        with open("/proc/loadavg", "r") as f:
            return f.read().strip()

    # doing after each test
    yield
    # getting time
    current_time = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
    # getting data
    file_count = CONFIG["file_count"]
    file_size = CONFIG["file_size"]
    # getting statistic from processor
    load_avg = get_load_avg()

    stats_line = f"{current_time}, {file_count}, {file_size}, {load_avg}\n"

    with open(stats_file, "a") as f:
        f.write(stats_line)
