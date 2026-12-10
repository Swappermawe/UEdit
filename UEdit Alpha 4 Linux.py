from colorama import init, Fore, Back, Style
from pathlib import Path
import configparser
import os
import shutil
import json
import pyxdelta

init()
file_req_u = 0
default_steam_path = os.path.expanduser("~/.local/share/Steam/steamapps/common/Undertale")
path_steam = default_steam_path
save_dir = os.path.expanduser("~/.config/UNDERTALE")


def modlist(path):
    return [f.name for f in Path(path).glob("*.xdelta")]


def plist(path):
    return [f.name for f in Path(path).iterdir() if f.is_dir()]


def apply_xdelta_patch(source_path, xdelta_path, output_path) -> None:
    temp_out = output_path + ".tmp"
    try:
        pyxdelta.decode(source_path, xdelta_path, temp_out)
        os.replace(temp_out, output_path)
        print(Fore.GREEN + "\nSuccess!\n" + Style.RESET_ALL)
    except Exception as e:
        if os.path.exists(temp_out):
            os.remove(temp_out)
        print(Fore.RED + "\nError! Reason:", e, "\n" + Style.RESET_ALL)

def Main():
    global path_steam, file_req_u, save_dir

    def file0():
        file0_path = os.path.join(save_dir, "file0")
        with open(file0_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        while True:
            ch = input(f"Select line (1-{len(lines)}, 3 symbols)/0 to save & exit: ")[:3]
            try:
                if 0 < int(ch) <= len(lines):
                    ch2 = input("Input value: ")
                    lines[int(ch) - 1] = ch2 + "\n"
                    print("\n")
                elif int(ch) == 0:
                    with open(file0_path, "w", encoding="utf-8") as f:
                        f.writelines(lines)
                    print(Fore.GREEN + "\nSuccess!\n", Style.RESET_ALL)
                    break
                else:
                    print(Fore.YELLOW + f"\n* Line must be between 1 and {len(lines)}!\n" + Style.RESET_ALL)
            except Exception as e:
                print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)

    def file9():
        print(Fore.YELLOW + "file9 is the same as file0! Do you want to copy file0 over it?" + Style.RESET_ALL)
        a = input("(y/n)> ")[:1].lower()
        try:
            if a == "y":
                shutil.copy(os.path.join(save_dir, "file0"), os.path.join(save_dir, "file9"))
                print(Fore.GREEN + "\nSuccess!\n", Style.RESET_ALL)
            elif a == "n":
                print(Fore.YELLOW + "* Cancelling..." + Style.RESET_ALL)
        except Exception as e:
            print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)

    def u_ini():
        ini_path = os.path.join(save_dir, "undertale.ini")
        utconf = configparser.ConfigParser()
        utconf.optionxform = str
        utconf.read(ini_path)
        fields = {
            1: ("Name", 6, False),
            2: ("Love", None, True),
            3: ("fun", 2, True),
            4: ("Kills", None, True),
            5: ("bc", None, True),
            6: ("Time", None, True),
            7: ("Room", None, True),
        }
        while True:
            ch = input(
                "Select mod:\n"
                "   1) Name\n"
                "   2) LV\n"
                "   3) fun\n"
                "   4) Kills\n"
                "   5) BC (overall count of items collected)   6) TIME\n"
                "   7) Room   8) Back\n> "
            )
            try:
                choice = int(ch)
                if choice == 8:
                    print("\n")
                    break
                if choice in fields:
                    key, limit, is_float = fields[choice]
                    prompt = f"\nNew value ({limit} symbols): " if limit else "\nNew value: "
                    val = input(prompt)
                    if limit:
                        val = val[:limit]
                    formatted = f'"{val}.000000"' if is_float else f'"{val}"'
                    utconf.set("General", key, formatted)
                    with open(ini_path, "w", encoding="utf-8") as f:
                        utconf.write(f)
                    print(Fore.GREEN + "\nSuccess!\n", Style.RESET_ALL)
            except Exception as e:
                print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "config.json")
    config_ver = 3
    req_conf = 4
    mod_dir = ""
    profiles_dir = ""

    print("=" + Fore.MAGENTA + Back.YELLOW + "  _  _      ____         _    __   _   " + Style.RESET_ALL + "=")
    print(Fore.MAGENTA + Back.YELLOW + "  FJ  L]    F ___J     ___FJ   LJ  FJ_   ")
    print(" J |  | L  J |___:    F __  L     J  _|  ")
    print(" | |  | |  | _____|  | |--| |  FJ | |-'  ")
    print(" F L__J J  F L____:  F L__J J J  LF |__-.")
    print(r"J\______/FJ________LJ\____,__LJ__L\_____/")
    print(" J______F |________| J____,__F|__|J_____F")
    print("                                         ")
    print("           - BY SWAPPERMAWE -            ")
    print(Back.YELLOW + Fore.BLUE + "            Alpha 4 | Linux              \n" + Style.RESET_ALL + "=" + Fore.MAGENTA + Back.YELLOW + "                                       " + Style.RESET_ALL + "=")

    print("\nTrying to load config.json...")
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            path_steam = data.get("path", default_steam_path)
            mod_dir = data.get("mod_dir", "")
            config_ver = int(data.get("config_ver", "3"))
            profiles_dir = data.get("profiles_dir", "")
            print(Fore.CYAN + " > Loaded config.json...\n" + Style.RESET_ALL)
    except FileNotFoundError:
        print(Fore.YELLOW + " * config.json not found! Creating a new one..." + Style.RESET_ALL)
        config_ver = 4
        savedata = {
            "path": default_steam_path,
            "mod_dir": "",
            "profiles_dir": "",
            "config_ver": "4",
        }
        path_steam = savedata["path"]
        with open(config_path, "w", encoding="utf-8") as file:
            json.dump(savedata, file, indent=4)
        print(Fore.CYAN + " > Created & loaded config.json...\n" + Style.RESET_ALL)
    except Exception as e:
        print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)

    print("\nSearching for save files...")
    print("\nSearching for Undertale files...\n")
    if os.path.exists(save_dir):
        print(Fore.CYAN + " > Found the Undertale save directory...\n" + Style.RESET_ALL)
        for fname in ("file0", "file9", "undertale.ini"):
            if os.path.exists(os.path.join(save_dir, fname)):
                print(Fore.CYAN + f" > Found {fname}..." + Style.RESET_ALL)
                file_req_u += 1
            else:
                print(Fore.RED + f" ! {fname} not found!" + Style.RESET_ALL)
            if file_req_u == 3:
                file_req_u = 4
    else:
        print(Fore.RED + " ! Undertale save directory is missing!" + Style.RESET_ALL)

    data_file = "game.unx" if os.path.exists(os.path.join(path_steam, "game.unx")) else "data.win"
    exec_file = "runner" if os.path.exists(os.path.join(path_steam, "runner")) else "UNDERTALE.exe"

    if config_ver < req_conf:
        print(Fore.YELLOW + "\n * It appears that your config was saved earlier than this release. Delete config.json or pick 'Update Config' in 'Other'.\n" + Style.RESET_ALL)

    if file_req_u == 3:
        print(Fore.GREEN + "\nUndertale save files found. Using saves only.\n" + Style.RESET_ALL)
        while True:
            i = input("Select file:\n   1) file0\n   2) file9\n   3) undertale.ini\n> ")
            try:
                if int(i) == 1:
                    file0()
                elif int(i) == 2:
                    file9()
                elif int(i) == 3:
                    u_ini()
            except Exception as e:
                print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)
    elif 0 < file_req_u < 3:
        print(Fore.YELLOW + "\nUndertale save files partially found.\nPlease check your save directory.\n" + Style.RESET_ALL)
        input("Press enter to continue: ")
    elif file_req_u == 0:
        print(Fore.RED + "\nNo Undertale files found.\nPlease check your save directory.\n" + Style.RESET_ALL)
        input("Press enter to continue: ")
    elif file_req_u > 3:
        print(Fore.GREEN + "\nUndertale files found.\n" + Style.RESET_ALL)
        data_path = os.path.join(path_steam, data_file)
        backup_path = os.path.join(path_steam, "backup.win")
        while True:
            i = input("Select file:\n   1) file0\n   2) file9\n   3) undertale.ini   4) Other...\n> ")
            try:
                if int(i) == 1:
                    file0()
                elif int(i) == 2:
                    file9()
                elif int(i) == 3:
                    u_ini()
                elif int(i) == 4:
                    while True:
                        ch = input(
                            "Select:\n"
                            "   1) Indication Help...   2) Manage Profiles...\n"
                            "   3) Update Config   4) Reset Config\n"
                            "   0) Exit\n> "
                        )
                        try:
                            choice = int(ch)
                            if choice == 1:
                                print("Indication help:\n")
                                print(Fore.GREEN + "Green: Success\n" + Style.RESET_ALL)
                                print(Fore.YELLOW + " * Yellow: Warning\n" + Style.RESET_ALL)
                                print(Fore.RED + " ! Red: Error\n" + Style.RESET_ALL)
                                print(Fore.CYAN + " > Cyan: Progress\n" + Style.RESET_ALL)
                                print("White: Info/Misc")
                                input("\nPress enter to continue: ")
                                print("\n")
                            
                            elif choice == 2:
                                if profiles_dir == "":
                                    print(Fore.YELLOW + " * profiles_dir in the config is empty by default. Do you want to set up a path?" + Style.RESET_ALL)
                                    chece = input("(y/n)> ")[:1].lower()
                                    if chece == "y":
                                        chece = os.path.expanduser(input("New path? (if doesn't exist, will be created)\n> ").strip())
                                        os.makedirs(chece, exist_ok=True)
                                        with open(config_path, "w", encoding="utf-8") as f:
                                            json.dump(
                                                {
                                                    "path": path_steam,
                                                    "mod_dir": mod_dir,
                                                    "profiles_dir": chece,
                                                    "config_ver": str(config_ver),
                                                },
                                                f,
                                                indent=4,
                                            )
                                        profiles_dir = chece
                                        print(Fore.CYAN + "\nSuccess! Press enter to continue..." + Style.RESET_ALL)
                                        input("> ")
                                    else:
                                        print("Cancelling...\n")
                                        continue
                                while True:
                                    print("Select:\n   1) Make a new profile\n   2) Load a profile\n   3) Delete a profile\n   4) Update a profile\n   0) Exit")
                                    pch = int(input("> ")[:1])
                                    if pch == 1:
                                        name = input("Type a profile name:\n> ").strip()
                                        new_prof = os.path.join(profiles_dir, name)
                                        os.makedirs(new_prof, exist_ok=True)
                                        print(Fore.GREEN + "Success! Do you want to copy over your saves?" + Style.RESET_ALL)
                                        if input("(y/n)> ")[:1].lower() == "y":
                                            for fname in ("file0", "file9", "undertale.ini"):
                                                shutil.copy(os.path.join(save_dir, fname), new_prof)
                                                print(Fore.CYAN + f" > Copied {fname}..." + Style.RESET_ALL)
                                            print(Fore.GREEN + "\nSuccess!\n" + Style.RESET_ALL)
                                    elif pch in (2, 3, 4):
                                        while True:
                                            print("\nSelect a profile's index or '0' to quit:")
                                            files = plist(profiles_dir)
                                            for idx, f in enumerate(files, start=1):
                                                print(f" {idx}) {f}")
                                            u = input("> ").strip()
                                            if u.isdigit() and 1 <= int(u) <= len(files):
                                                profile_path = os.path.join(profiles_dir, files[int(u) - 1])
                                                if pch == 2:
                                                    for fname in ("file0", "file9", "undertale.ini"):
                                                        shutil.copy(os.path.join(profile_path, fname), os.path.join(save_dir, fname))
                                                        print(Fore.CYAN + f" > Copied {fname}..." + Style.RESET_ALL)
                                                elif pch == 3:
                                                    shutil.rmtree(profile_path)
                                                elif pch == 4:
                                                    for fname in ("file0", "file9", "undertale.ini"):
                                                        shutil.copy(os.path.join(save_dir, fname), os.path.join(profile_path, fname))
                                                        print(Fore.CYAN + f" > Copied {fname}..." + Style.RESET_ALL)
                                                print(Fore.GREEN + "\nSuccess!\n" + Style.RESET_ALL)
                                                break
                                            elif u == "0":
                                                break
                                    elif pch == 0:
                                        break
                            elif choice == 3:
                                if config_ver < req_conf:
                                    print(f"Detected config v.{config_ver}. Updating...")
                                    config_ver = 4
                                    with open(config_path, "w", encoding="utf-8") as f:
                                        json.dump(
                                            {
                                                "path": path_steam,
                                                "mod_dir": mod_dir,
                                                "profiles_dir": profiles_dir,
                                                "config_ver": str(config_ver),
                                            },
                                            f,
                                            indent=4,
                                        )
                                    print(Fore.GREEN + "\nSuccess!\n", Style.RESET_ALL)
                                else:
                                    print("\nYou don't need to update your config, you silly goose!\n")
                            elif choice == 4:
                                if os.path.exists(config_path):
                                    os.remove(config_path)
                                    print(Fore.GREEN + "\nSuccess! Press enter to restart.\n", Style.RESET_ALL)
                                    input("> ")
                                    print("\033[H\033[J", end="")
                                    file_req_u = 0
                                    Main()
                                    return
                                else:
                                    print(Fore.RED + "\n ! config.json not found!\n", Style.RESET_ALL)
                            elif choice == 0:
                                break
                        except Exception as e:
                            print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)
            except Exception as e:
                print(Fore.RED + "\nError! Reason:", e, "\n", Style.RESET_ALL)


try:
    Main()
except Exception as e:
    print(Fore.RED + "\n ! Error! Reason:", e, "\n", Style.RESET_ALL)
    input("")


