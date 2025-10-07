import subprocess # starting the shell

def check_command_output(command, text):
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE, # grabbing comand output
            stderr=subprocess.PIPE,
            text=True
        )
        return text in result.stdout
    except subprocess.CalledProcessError:
        return False
