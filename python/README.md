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

## Next exercise

- [ ] Handle a nonexistent path and verify the error message and exit code.

First, run the current script with a path that does not exist. Use a different name if the example path exists on your machine.

```bash
python3 disk_check.py /tmp/no-such-disk-check-path
echo $?
```

Look at the last line of the traceback. `FileNotFoundError` tells you that Python could not find the requested path. The current failure returns code 1, which the checker also uses for `WARNING`. Give the input error its own code so a caller can tell whether the disk was measured.

Try the change yourself. Put the `disk_usage(filesystem)` call inside a `try` block and catch `FileNotFoundError`. In that branch, print a short message containing the path to standard error. The `file=sys.stderr` argument to `print()` sends the message there. Exit with code 3.

Run the missing-path command again. It should show a message such as `ERROR | /tmp/no-such-disk-check-path | Path does not exist` and return 3. Then rerun the default and `/tmp` checks to confirm they still print the selected path and return the code for their status.

## Continue from here

Once the missing-path behavior passes, write repeatable checks for the 80% and 90% boundaries. Then apply the same pattern to a small HTTP uptime checker with a timeout. When resuming a lesson, keep your latest script and the command, output, and exit code from your most recent attempt together.
