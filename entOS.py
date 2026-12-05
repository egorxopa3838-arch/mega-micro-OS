import platform, random, sys, time

ai_a = [
    "I can't help with that.",
    "Hmm, I'm not sure I got it right.",
    "I know that 2+2=4",
    "I know that 17+1*2=19",
    "I probably can't.",
    "I'm not AI, I'm an AI Pro Max"
]

sys_name = platform.system()
sys_arch = platform.machine()
cpu = platform.processor() or "AArch64 (ARM)"
ram_total, ram_free = 4096, 1024

try:
    with open("/proc/meminfo", "r") as f:
        for line in f:
            if "MemTotal" in line:
                ram_total = int(line.split()[1]) // 1024
            elif "MemAvailable" in line:
                ram_free = int(line.split()[1]) // 1024
except Exception:
    pass

print("entSystem BIOS v1.0")
print(f"Memory Test: {ram_free}MB OK\n")

if ram_free <= 600:
    print("Low memory. System halted.")
    sys.exit(1)

vfs = {"C:": {"readme.txt": "Welcome to entSystem DOS!"}}
path = ["C:"]

def get_dir():
    cur = vfs
    for p in path:
        cur = cur[p]
    return cur

print("Type 'help' for commands.")

while True:
    prompt = "\\".join(path) + "> "
    raw = input(f"\033[93m{prompt}\033[0m").strip()
    if not raw:
        continue
    parts = raw.split(" ", 1)
    cmd = parts[0].lower()
    arg = parts[1].strip() if len(parts) > 1 else ""

    if cmd == "help":
        print("Commands: help, ver, dir, mkdir, cd, write, type, rm, echo, cls, ai, clicker, exit")

    elif cmd == "ver":
        print(f"System: {sys_name} | Arch: {sys_arch} | CPU: {cpu}")
        print(f"RAM: {ram_free} MB free / {ram_total} MB total")

    elif cmd == "dir":
        cur = get_dir()
        for name, val in cur.items():
            tag = "<DIR>" if isinstance(val, dict) else f"{len(val)} B"
            print(f" {name:<15} {tag}")

    elif cmd == "mkdir" and arg:
        cur = get_dir()
        if arg not in cur:
            cur[arg] = {}
            print(f"Directory '{arg}' created.")

    elif cmd == "cd":
        if arg == "..":
            if len(path) > 1:
                path.pop()
        elif arg in get_dir() and isinstance(get_dir()[arg], dict):
            path.append(arg)
        else:
            print("Directory not found.")

    elif cmd == "write" and arg:
        text = input("Text: ")
        get_dir()[arg] = text
        print("Saved.")

    elif cmd == "type" and arg:
        cur = get_dir()
        if arg in cur and isinstance(cur[arg], str):
            print(cur[arg])
        else:
            print("File not found.")

    elif cmd == "rm" and arg:
        cur = get_dir()
        if arg in cur:
            del cur[arg]
            print("Removed.")
        else:
            print("Not found.")

    elif cmd == "echo":
        print(arg)

    elif cmd in ("cls", "clear"):
        print("\033[2J\033[H", end="")

    elif cmd == "ai":
        input("\033[90mQuestion: \033[0m")
        print(random.choice(ai_a))

    elif cmd == "clicker":
        clicks, coins = 0, 0
        while True:
            m = input("1: click, 2: exit -> ").strip()
            if m == "1":
                clicks += 1
                coins += clicks
                time.sleep(0.3)
                print(f"Coins = {coins}")
            elif m == "2":
                break

    elif cmd == "exit":
        print("Shutting down...")
        break

    else:
        print("Bad command or file name.")
