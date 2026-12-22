# 🐧 Linux Terminal Practice Kit

**A hands-on practice folder for complete beginners.**
It goes with the Linux terminal videos and carousels from [Vesto Design](https://www.instagram.com/vestodesign/).

You watch one command, then type it here with the same files. You don't need any experience or a powerful laptop. It's for anyone who uses Linux: for AI, data, web, robotics, or just to know your own computer.

**Not on Ubuntu?** That's fine. The videos use Ubuntu, but nearly every command is the same on Fedora, Debian, Mint, Arch and other Linux systems. Only installing software is different: [see the table](CHEATSHEET.md#installing-software).

## 1. Open a terminal

| Your computer | What to do |
|---|---|
| **Ubuntu** | Press `Ctrl + Alt + T` |
| **Another Linux** | Open your apps menu and search for **Terminal** |
| **Windows 10 or 11** | Open PowerShell as administrator, type `wsl --install`, restart, then open **Ubuntu** from the Start menu |
| **Mac** | Press `Cmd + Space`, type `Terminal`, press Enter. Most lessons work the same. |

## 2. Get the kit

Type these one line at a time:

```bash
cd ~
sudo apt update
sudo apt install git
git clone https://github.com/Vesto-Design/linux-practice-kit.git
```

`sudo` asks for your password. You may see nothing while you type it, or only stars. That's normal. On a Mac, skip the two `sudo apt` lines.

**On Fedora or Arch?** Use this in place of the two `sudo apt` lines: `sudo dnf install git` on Fedora, `sudo pacman -S git` on Arch.

**Prefer to download?** Click the green **Code** button, then **Download ZIP**. Unzip it in your home folder and rename it from `linux-practice-kit-main` to `linux-practice-kit`.

## 3. Start

```bash
cd ~/linux-practice-kit
cat START-HERE.md
```

Then open the topic for your video. Each topic folder has a `README.md` with the exercises, and the files you need.

## Which video are you watching?

| Video | Command | What you learn | Topic folder | Exercise |
|---|---|---|---|---|
| 1 | `pwd` | Where am I? | [01-navigation](01-navigation/) | 1 |
| 2 | `ls` | What is in here? | [01-navigation](01-navigation/) | 2 |
| 3 | 🔒 | Opens Monday 11 January | | |
| 4 | 🔒 | Opens Monday 11 January | | |
| 5 | 🔒 | Opens Monday 18 January | | |
| 6 | 🔒 | Opens Monday 18 January | | |
| 7 | 🔒 | Opens Monday 25 January | | |
| 8 | 🔒 | Opens Monday 25 January | | |
| 9 | 🔒 | Opens Monday 1 February | | |
| 10 | 🔒 | Opens Monday 1 February | | |
| 11 | 🔒 | Opens Monday 8 February | | |
| 12 | 🔒 | Opens Monday 8 February | | |
| 13 | 🔒 | Opens Monday 15 February | | |
| 14 | 🔒 | Opens Monday 15 February | | |
| 15 | 🔒 | Opens Monday 22 February | | |
| 16 | 🔒 | Opens Monday 22 February | | |

Topics are numbered in order, and so are the videos. New here? Start with Video 1.

More videos come after these.

## What is in the kit

```text
linux-practice-kit/
├── START-HERE.md        read this first
├── CHEATSHEET.md        every command on one page
├── 01-navigation/       move around
├── 02 🔒                opens Monday 18 January
├── 03 🔒                opens Monday 1 February
├── 04 🔒                opens Monday 8 February
├── 05 🔒                opens Monday 8 February
├── 06 🔒                opens Monday 15 February
└── 07 🔒                opens Monday 22 February
```

## Get the new lessons every Monday

New videos come out on Mondays and Thursdays, from 4 January 2027. Each Monday, that week's lessons open here. Type:

```bash
cd ~/linux-practice-kit
git pull
```

It adds the new lessons to the kit you already have. Files you made stay where they are, and so do the exercise files you changed.

| You see | What to do |
|---|---|
| `already exists and is not an empty directory` | You already have the kit. Use the two lines above, not `git clone` |
| `Your local changes would be overwritten` | You changed a lesson page. Type `git restore '*.md'`, then `git pull` again |

**You downloaded the ZIP?** Download it again and unzip it in a new folder. Your old folder stays as it is.

## Follow and share

[Instagram](https://www.instagram.com/vestodesign/) · [LinkedIn](https://www.linkedin.com/in/vesto/)

The kit is free to use and share. If it helped you, give it a star so other beginners can find it.
