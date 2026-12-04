Я приехал
import platform
import os, random, sys, time
os.system('clear')
ai_a = ["I can't help with that.", "Hmm, I'm not sure I got it right. Can you say it in one short sentence", "I know that 2+2=4", "I know that 17+1*2=19", "I probably can't.", "I'm not AI, I'm an AI Pro Max"]
os_system = platform.system()
os_release = platform.release()
os_arch = platform.machine()

cpu_name = platform.processor()
if not cpu_name:
    cpu_name = "AArch64 (ARM)"

ram_total = 0
ram_available = 0

try:
    with open('/proc/meminfo', 'r') as f:
        for line in f:
            if 'MemTotal' in line:
                ram_total = int(line.split()[1]) // 1024
            elif 'MemAvailable' in line:
                ram_available = int(line.split()[1]) // 1024
except FileNotFoundError:
    pass

if ram_available > 600:
    components_ok = True
    print("help OS")
    while True:
        c = input("\033[93mOS-> \033[0m").lower().rstrip()

        if c == "help os":
            print("help os, cmd, AI, clear, game clicker")
        elif c == "cmd":
            while True:
                cmd = input("Input command or 'stop cmd': ")
                if cmd == "stop cmd":
                    break
                else:
                    os.system(cmd)
        elif c == "exit":
            print("Exit...")
            sys.exit(1)
        elif c == "ai":
            input("\033[90menter a question: \033[0m")
            print(random.choice(ai_a))
        elif c == "clear":
            os.system('clear')
        elif c == "game clicker":
            clc = 0; d = 0
            while True:
                m = input("1: clik, 2: exit: ").strip().lower()
                if m == "1":
                    clc += 1; d += 1 * clc
                    time.sleep(0.7)
                    print(f"money = {d}")
                elif m == "2":
                    break
        else:
            print("Not found command. input 'help os'")
else:
    print("There is no overlap in the components\n--stop entOS")
    components_ok = False