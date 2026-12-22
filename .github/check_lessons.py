"""Types every command in every lesson, in order, in a throwaway copy of the kit.
Blocks marked ```sh are left out: they need a person, a password, or are meant to fail."""
import os, pathlib, re, shutil, subprocess, sys, tempfile

kit = pathlib.Path(__file__).resolve().parent.parent
bad = 0

def bash(script, folder):
    home = {**os.environ, "HOME": str(copy.parent)}  # so ~/linux-practice-kit is the copy
    return subprocess.run(["bash", "-c", script], cwd=folder, env=home, capture_output=True, text=True, timeout=60)

with tempfile.TemporaryDirectory() as t:
    copy = pathlib.Path(t) / "linux-practice-kit"
    shutil.copytree(kit, copy, ignore=shutil.ignore_patterns(".git"))

    # Episode 1 (pwd): the same steps as the video
    r = bash("bash start.sh; pwd; cd projects; pwd; bash start.sh", copy / "01-navigation")
    ok = ("start.sh: No such file or directory" in r.stderr
          and r.stdout.splitlines()[-4:] == [str(copy / "01-navigation"), str(copy / "01-navigation/projects"), "Starting...", "Ready!"])
    print("Episode 1 video steps:", "OK" if ok else f"FAILED\n{r.stdout}\n{r.stderr}")
    bad += not ok

    for lesson in sorted(copy.glob("0*/README.md")):
        blocks = re.findall(r"```bash\n(.*?)```", lesson.read_text(encoding="utf8"), re.S)
        cmds = [c for b in blocks for c in b.splitlines() if c.strip() and c.strip() not in ("cd ~", "cd -")]
        script = "set -o history\n" + "\n".join(f"{c}\nr=$?; [ $r -ne 0 ] && echo '@@FAIL {i}' $r" for i, c in enumerate(cmds))
        r = bash(script, lesson.parent)
        fails = [(cmds[int(i)], code) for i, code in re.findall(r"@@FAIL (\d+) (\d+)", r.stdout)]
        fails = [f for f in fails if not f[0].startswith("diff ")]  # diff answers 1 when files differ
        print(lesson.parent.name, len(cmds), "commands", "OK" if not fails else fails)
        bad += len(fails)
sys.exit(bool(bad))
