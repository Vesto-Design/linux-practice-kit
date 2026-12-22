# Cheat sheet

This page grows every Monday, with the commands you have met so far.

## Commands so far

| Command | What it does | Example |
|---|---|---|
| `pwd` | Shows where you are | `pwd` |
| `ls` | Shows what is in this folder | `ls -a` |

## Installing software

On Ubuntu, Debian, Mint and Kali:

| Command | What it does |
|---|---|
| `sudo apt update` | Refreshes the list of software |
| `sudo apt install name` | Installs something |
| `sudo apt remove name` | Removes it |

On another Linux, change the first part. The rest of this page stays the same.

| Your Linux | Install | Remove |
|---|---|---|
| Ubuntu, Debian, Mint, Kali | `sudo apt install name` | `sudo apt remove name` |
| Fedora | `sudo dnf install name` | `sudo dnf remove name` |
| Arch, Manjaro | `sudo pacman -S name` | `sudo pacman -R name` |
| openSUSE | `sudo zypper install name` | `sudo zypper remove name` |

Not sure which one you have? Type `cat /etc/os-release` and read the first line or two.

