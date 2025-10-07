import os
import subprocess

def test_unzip_command():
    # creating test archive
    archive_path = "test.zip"
    extract_path = "extracted"

    # checking that archive exists
    assert os.path.exists(archive_path), "Архив не найден"

    # unarchive start
    result = subprocess.run(
        ["unzip", archive_path, "-d", extract_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # checking if successful
    assert result.returncode == 0, "Команда unzip завершилась с ошибкой"

    # it should exist
    assert os.path.exists(extract_path), "Папка с разархивированными файлами не создана"
