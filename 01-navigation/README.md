# Module 01: Move around

**Commands so far:** `pwd` · `ls`

By the end you can walk through any folder on your computer without a mouse.

```text
01-navigation/
├── cities.txt          a list of cities
├── .secret-note.txt    a hidden file (you will find it in Exercise 2)
└── projects/           folders to walk through
    ├── start.sh        the file from Video 1
    ├── webapp/
    │   ├── src/
    │   └── public/
    └── api/
        └── routes/
```

## Follow a video

| Video | Command | What you learn | Do |
|---|---|---|---|
| 1 | `pwd` | Where am I? | Exercise 1 |
| 2 | `ls` | What is in here? | Exercise 2 |
| 3 | 🔒 | Opens Monday 11 January | |
| 4 | 🔒 | Opens Monday 11 January | |

## Exercise 1: Where am I? (`pwd`)

This is Video 1, step by step. Start in the `01-navigation` folder.

Try to run the file:

```sh
bash start.sh
```

```text
bash: start.sh: No such file or directory
```

That error is meant to happen. The file is not gone. You're just in the wrong folder. Ask the terminal where you are:

```bash
pwd
```

You should see something like:

```text
/home/yourname/linux-practice-kit/01-navigation
```

Read it from left to right. Each `/` takes you one folder deeper.

The video shows a shorter path, `/home/student`. Yours is longer because the kit has its own folder. That's fine.

The file is one folder deeper, inside `projects`. Go there and ask again:

```bash
cd projects
pwd
```

Now the path ends in `projects`. Run the same file again:

```bash
bash start.sh
```

```text
Starting...
Ready!
```

Same file, same command, right folder.

Go back one folder before the next exercise:

```bash
cd ..
```

## Exercise 2: What is in here? (`ls`)

```bash
ls
ls projects
ls -a
ls -lh
```

| Command | What it does |
|---|---|
| `ls` | Lists what is in this folder |
| `ls projects` | Looks inside `projects` without going in |
| `ls -a` | Shows hidden files too. Their names start with a dot. |
| `ls -lh` | Adds size, date and permissions, with easy-to-read sizes |

You found a hidden file. Read it:

```bash
cat .secret-note.txt
```

## If something goes wrong

| You see | What it means |
|---|---|
| `No such file or directory` | You may be in the wrong folder. Type `pwd` to check. Then check the spelling: `Projects` is not `projects`. |

## More exercises open on Monday 11 January

When they do, get them like this:

```sh
cd ~/linux-practice-kit
git pull
```

Your own files stay where they are.
