import subprocess

API_KEY = "my-secret-api-key"

def divide(a, b):
    return a / b

def get_user(username):
    query = "SELECT * FROM users WHERE name = '" + username + "'"
    return query

def execute_command(command):
    subprocess.run(command, shell=True)
