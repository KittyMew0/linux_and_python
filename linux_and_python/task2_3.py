# checking if calculated hash with python equals to calculated hash with crc32

import subprocess
import zlib

def calculate_crc32(file_path):
    with open(file_path, "rb") as f:
        data = f.read()
        return zlib.crc32(data)

def test_crc32_command():
    file_path = "test_file.txt" 

    # calculating hash with python
    python_crc32 = calculate_crc32(file_path)

    # calculating hash with crc32
    result = subprocess.run(
        ["crc32", file_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    command_crc32 = int(result.stdout.strip().split()[0], 16)

    assert python_crc32 == command_crc32, f"Хеши не совпадают: {python_crc32} != {command_crc32}"
