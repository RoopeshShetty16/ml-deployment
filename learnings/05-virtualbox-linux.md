# VirtualBox & Ubuntu: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

VirtualBox runs another computer, called a virtual machine (VM), inside your Windows computer.
Ubuntu in the VM gives you a Linux environment for practicing deployment without replacing Windows.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A VM is a furnished room inside a house: it has its own space, but shares the building's resources.
- **Example:** Your Windows PC runs VirtualBox, while the Ubuntu VM runs Docker and the house-price API.

## 3. Prerequisites (Only What I Actually Need)

- **Operating system:** Windows is the host; Ubuntu is the guest inside the VM.
- **Terminal:** It lets you run Linux commands and see their output.
- **CPU, RAM and disk:** The VM uses part of your computer's resources.

## 4. Core Mechanics (How It Works Step-by-Step)

- Start VirtualBox on Windows and start the existing Ubuntu VM.
- Log in and copy the project to Ubuntu, for example under `~/projects/`.
- Install the tools needed for the stage you are working on.
- Run the API or containers inside Ubuntu; use networking to reach them from Windows.
- Stop the VM when you finish to return resources to Windows.

## 5. Minimal Working Example

In the Ubuntu VM terminal:

```bash
# See where you are and confirm the Linux environment.
pwd
cat /etc/os-release

# Make a place for projects and enter it.
mkdir -p ~/projects
cd ~/projects
pwd
```

The final path should be under your Ubuntu home directory. This does not copy your project yet.

## 6. Common Beginner Mistakes & Gotchas

- **Running Linux commands in Windows PowerShell:** Open the Ubuntu VM terminal first.
- **Project exists only on Windows:** Copy it or clone it into Ubuntu before using it there.
- **VM feels slow:** Your three CPU cores are a starting point; check available RAM and run fewer services at once.
- **Assuming the VM is a production server:** This is a local learning environment; it stops when the VM or host stops.

## 7. Going Deeper (Next Steps)

1. Learn Linux file permissions and why services should avoid running as root.
2. Learn how to inspect running processes and disk and memory use.
3. Explore VM snapshots and resource tuning before making larger environment changes.
