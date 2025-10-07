import subprocess

def test_ls_command():
    result = subprocess.run(
        ["ls", "-l"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    assert result.returncode == 0, "Команда ls -l завершилась с ошибкой"
    assert "total" in result.stdout, "В выводе отсутствует строка 'total'"
