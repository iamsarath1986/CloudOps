import sys
from shutil import disk_usage

arg = sys.argv

if len(arg) == 2:
    filesystem = arg[1]
else:
    filesystem = '/'

usage = disk_usage(filesystem)

percentage = (usage.used / usage.total) * 100

def classify_disk_usage(user_percent):
    if user_percent >= 90:
        return 'CRITICAL'
    elif user_percent >= 80:
        return 'WARNING'
    else:
        return 'OK'

result = classify_disk_usage(percentage)
print(f"{result} | {filesystem} | {percentage:.1f}%")

if result == 'OK':
    sys.exit(0)

if result == 'WARNING':
    sys.exit(1)

if result == 'CRITICAL':
    sys.exit(2)