# Python for DevOps

Practice Python alongside Linux and AWS during the first six months. Start with small tools that solve an operations problem and have behavior you can verify yourself.

## Resume on another Ubuntu machine

Copy this guide and [disk_check.py](disk_check.py) into the same folder. From that folder, run the following in Bash. The script uses the Python 3 standard library.

```bash
python3 --version
python3 disk_check.py
echo $?
python3 disk_check.py /tmp
echo $?
```

The first run checks `/`. The second checks the filesystem that contains `/tmp`. Each run prints the status, the selected path, and the usage percentage. The percentages depend on the machine. Run `echo $?` immediately after Python to see that run’s exit code.

## Verified checkpoint · 30 December 2026

The disk checker uses `shutil.disk_usage()` to read used and total bytes. It calculates the percentage, passes it to `classify_disk_usage()`, and displays it to one decimal place. The classifier returns a status. The script prints the result before exiting so both a person and an automation job can use it.

| Usage | Status | Exit code |
|---|---|---:|
| Below 80% | `OK` | 0 |
| At least 80% and below 90% | `WARNING` | 1 |
| At least 90% | `CRITICAL` | 2 |

Live runs in the CloudOps workspace printed `OK | / | 42.6%` and `OK | /tmp | 1.0%`, both with exit code 0. Controlled readings verified both thresholds and all three codes. The classifier uses the full percentage, so 89.96% displays as 90.0% and still returns `WARNING`.

## Missing-path exercise

- [x] Handle a nonexistent path and verify the error message and exit code.

On 31 December 2026, a missing-path check in CloudOps wrote the expected message to standard error, left standard output empty, and exited with 3. Checks of `/` and `/tmp` still printed the measured usage. Controlled inputs also verified exit codes 0, 1, and 2 at and just below both thresholds.

To repeat the missing-path check, use a path that does not exist on your machine.

```bash
python3 disk_check.py /tmp/no-such-disk-check-path
echo $?
```

## Next exercise

- [ ] Write repeatable tests for the disk usage thresholds.

Move the command-line work into a `main()` function and use `if __name__ == "__main__":` to call it when you run the file. This lets a test import `classify_disk_usage()` on its own. In a separate test file, use `assert` to check that 79, 80, 89, and 90 return `OK`, `WARNING`, `WARNING`, and `CRITICAL`. Rerun the live and missing-path commands after the refactor.

## Continue from here

After the threshold tests pass, apply the same pattern to a small HTTP uptime checker with a timeout. When resuming a lesson, keep your latest script and the command, output, and exit code from your most recent attempt together.
