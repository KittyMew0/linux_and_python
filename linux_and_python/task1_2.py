import subprocess
import string

def check_command_output(command, text, mode="line"):
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        output = result.stdout

        if mode == "line":
            return text in output
        elif mode == "word":
            translator = str.maketrans('', '', string.punctuation)
            words = output.translate(translator).split()
            return text in words
        else:
            raise ValueError("Некорректный режим: 'line' или 'word'")
    except subprocess.CalledProcessError:
        return False
