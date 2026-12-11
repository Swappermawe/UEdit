# made by swappermawe
# rip brogress
# started 13:01 UTC +8:00 15.11.2026
# finished 9:24 UTC +8:00 16.11.2026
# check out swappermawe.github.io/UEdit

import configparser
import ctypes
import json
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import colorama
import pyxdelta
from colorama import Back, Fore, Style, init

init()
file_req_u = 0
path_steam = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Undertale"
path_steam_backup = "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Undertale"
mod_dir = ""
profiles_dir = ""
config_ver = 3
req_conf = 5
version = "Beta 1"
extension = ".py"
check_upd = "n"
pref = "PC"
theme = "default"
theme_dir = ""
REPO_RAW = "https://raw." + "githubusercontent.com" + "/Swappermawe/UEdit/main"
script_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(script_dir, "config.json")

savedata = {}
FORE_MAP = {
    "BLACK": Fore.BLACK,
    "RED": Fore.RED,
    "GREEN": Fore.GREEN,
    "YELLOW": Fore.YELLOW,
    "BLUE": Fore.BLUE,
    "MAGENTA": Fore.MAGENTA,
    "CYAN": Fore.CYAN,
    "WHITE": Fore.WHITE,
    "LIGHTBLACK_EX": Fore.LIGHTBLACK_EX,
    "LIGHTRED_EX": Fore.LIGHTRED_EX,
    "LIGHTGREEN_EX": Fore.LIGHTGREEN_EX,
    "LIGHTYELLOW_EX": Fore.LIGHTYELLOW_EX,
    "LIGHTBLUE_EX": Fore.LIGHTBLUE_EX,
    "LIGHTMAGENTA_EX": Fore.LIGHTMAGENTA_EX,
    "LIGHTCYAN_EX": Fore.LIGHTCYAN_EX,
    "LIGHTWHITE_EX": Fore.LIGHTWHITE_EX,
}

BACK_MAP = {
    "BLACK": Back.BLACK,
    "RED": Back.RED,
    "GREEN": Back.GREEN,
    "YELLOW": Back.YELLOW,
    "BLUE": Back.BLUE,
    "MAGENTA": Back.MAGENTA,
    "CYAN": Back.CYAN,
    "WHITE": Back.WHITE,
    "LIGHTBLACK_EX": Back.LIGHTBLACK_EX,
    "LIGHTRED_EX": Back.LIGHTRED_EX,
    "LIGHTGREEN_EX": Back.LIGHTGREEN_EX,
    "LIGHTYELLOW_EX": Back.LIGHTYELLOW_EX,
    "LIGHTBLUE_EX": Back.LIGHTBLUE_EX,
    "LIGHTMAGENTA_EX": Back.LIGHTMAGENTA_EX,
    "LIGHTCYAN_EX": Back.LIGHTCYAN_EX,
    "LIGHTWHITE_EX": Back.LIGHTWHITE_EX,
}

DEFAULT_THEME = {
    "BG": "BLACK",
    "LOGO_FG": "MAGENTA",
    "LOGO_BG": "YELLOW",
    "BANNER_TEXT": "WHITE",
    "BANNER_BG": "YELLOW",
    "SUCCESS": "GREEN",
    "WARNING": "YELLOW",
    "ERROR": "RED",
    "PROGRESS": "CYAN",
    "INFO": "WHITE",
}

UI = {}
RESET = Style.RESET_ALL

def apply_theme(theme_dict=None):
    global UI, RESET
    cfg = DEFAULT_THEME.copy()
    if theme_dict:
        cfg.update(theme_dict)
    bg_code = BACK_MAP.get(cfg["BG"].upper(), Back.BLACK)
    UI = {
        "BG": bg_code,
        "LOGO_FG": FORE_MAP.get(cfg["LOGO_FG"].upper(), Fore.MAGENTA),
        "LOGO_BG": BACK_MAP.get(cfg["LOGO_BG"].upper(), Back.YELLOW),
        "BANNER_TEXT": FORE_MAP.get(cfg["BANNER_TEXT"].upper(), Fore.WHITE),
        "BANNER_BG": BACK_MAP.get(cfg["BANNER_BG"].upper(), Back.YELLOW),
        "SUCCESS": FORE_MAP.get(cfg["SUCCESS"].upper(), Fore.GREEN),
        "WARNING": FORE_MAP.get(cfg["WARNING"].upper(), Fore.YELLOW),
        "ERROR": FORE_MAP.get(cfg["ERROR"].upper(), Fore.RED),
        "PROGRESS": FORE_MAP.get(cfg["PROGRESS"].upper(), Fore.CYAN),
        "INFO": FORE_MAP.get(cfg["INFO"].upper(), Fore.WHITE),
    }
    RESET = Style.RESET_ALL + bg_code
    sys.stdout.write(bg_code)
    sys.stdout.flush()

apply_theme()
def clear_screen():
    sys.stdout.write(UI["BG"])
    sys.stdout.flush()
    os.system("cls" if os.name == "nt" else "clear")

def set_title(title: str):
    if os.name == "nt":
        ctypes.windll.kernel32.SetConsoleTitleW(str(title))
    else:
        sys.stdout.write(f"\033]0;{title}\007")
        sys.stdout.flush()

set_title(f"UEdit {version} | {pref}")

def save_config():
    global savedata
    savedata = {
        "path": f"{path_steam}",
        "mod_dir": f"{mod_dir}",
        "profiles_dir": f"{profiles_dir}",
        "check_upd": f"{check_upd}",
        "version": f"{version}",
        "pref": f"{pref}",
        "extension": f"{extension}",
        "theme": f"{theme}",
        "theme_dir": f"{theme_dir}",
        "config_ver": f"{config_ver}",
    }
    with open(config_path, "w", encoding="utf-8") as file:
        json.dump(savedata, file, indent=4)

def load_uetheme_file(filepath):
    parsed = {}
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            parsed[k.strip().upper()] = v.strip().upper()
    apply_theme(parsed)
def modlist(path):
    return [f.name for f in Path(f"{path}").glob("*.xdelta")]

def plist(path):
    return [f.name for f in Path(path).iterdir() if f.is_dir()]

def tlist(path):
    return [f.name for f in Path(path).glob("*.uetheme")]

def game_asset_list(path):
    return [
        f.name
        for f in Path(path).iterdir()
        if f.is_file() and f.suffix.lower() not in (".win", ".exe")
    ]

def apply_xdelta_patch(source_path, xdelta_path, output_path) -> None:
    temp_out = output_path + ".tmp"
    try:
        pyxdelta.decode(source_path, xdelta_path, temp_out)
        os.replace(temp_out, output_path)
        print(UI["SUCCESS"] + "\nSuccess!\n" + RESET)
    except Exception as e:
        if os.path.exists(temp_out):
            os.remove(temp_out)
        print(UI["ERROR"] + "\nError! Reason:", e, "\n" + RESET)
def check_for_updates():
    try:
        req = urllib.request.Request(
            f"{REPO_RAW}/version.txt",
            headers={"User-Agent": "UEdit-Updater"},
        )
        with urllib.request.urlopen(req, timeout=4) as res:
            latest_ver = res.read().decode("utf-8").strip()

        if not latest_ver or latest_ver == version:
            return

        target_file = f"UEdit {latest_ver} {pref}{extension}"
        encoded_file = urllib.parse.quote(target_file)
        file_url = f"{REPO_RAW}/{encoded_file}"

        print(f"{UI['PROGRESS']}New update available: {latest_ver} (Current: {version})")
        choice = input(f"{UI['INFO']}Download '{target_file}'? (y/n): ").strip().lower()
        if choice == "y":
            print(f"{UI['PROGRESS']}Downloading {target_file}...")
            save_path = os.path.join(script_dir, target_file)
            current_script = os.path.abspath(__file__)

            dl_req = urllib.request.Request(file_url, headers={"User-Agent": "UEdit-Updater"})
            with urllib.request.urlopen(dl_req, timeout=10) as dl_res, open(save_path, "wb") as f:
                f.write(dl_res.read())

            print(f"{UI['SUCCESS']}Downloaded '{target_file}'!")

            del_old = False
            if os.path.normcase(save_path) != os.path.normcase(current_script):
                del_choice = input(
                    f"{UI['WARNING']}Delete the old version ('{os.path.basename(current_script)}')? (y/n): "
                ).strip().lower()
                del_old = del_choice == "y"

            print(f"{UI['PROGRESS']}Launching '{target_file}'...")

            if os.name == "nt":
                if del_old:
                    cmd = f'ping 127.0.0.1 -n 2 > nul && del /f /q "{current_script}" && start "" "{sys.executable}" "{save_path}"'
                else:
                    cmd = f'ping 127.0.0.1 -n 2 > nul && start "" "{sys.executable}" "{save_path}"'
                subprocess.Popen(cmd, shell=True)
            else:
                if del_old and os.path.exists(current_script):
                    os.remove(current_script)
                os.execv(sys.executable, [sys.executable, save_path])

            sys.exit(0)

    except Exception as e:
        pass
def replace_game_files_menu():
    files = game_asset_list(path_steam)
    if not files:
        print(UI["WARNING"] + "\n * No replaceable game files found!\n" + RESET)
        return

    while True:
        print("\nSelect a game file to replace (or '0' to quit):")
        for idx, f in enumerate(files, start=1):
            print(f"   {idx}) {f}")

        u = input("\n> ").strip()
        if u == "0":
            break
        elif u.isdigit() and 1 <= int(u) <= len(files):
            target_name = files[int(u) - 1]
            target_path = os.path.join(path_steam, target_name)
            target_ext = os.path.splitext(target_name)[1]

            src_path = input(
                f"\nEnter path to replacement file (will be saved as '{target_name}' with '{target_ext}' extension):\n> "
            ).strip().strip('"')

            if os.path.isfile(src_path):
                backup_path = target_path + ".bak"
                if not os.path.exists(backup_path):
                    shutil.copy2(target_path, backup_path)
                    print(UI["PROGRESS"] + f" > Backed up original as {target_name}.bak..." + RESET)

                shutil.copy2(src_path, target_path)
                print(UI["SUCCESS"] + f"\nSuccess! Replaced '{target_name}'!\n" + RESET)
                break
            else:
                print(UI["ERROR"] + "\n ! Source file not found!\n" + RESET)
        else:
            print(UI["WARNING"] + "\n * Invalid selection!\n" + RESET)
def theme_manager_menu():
    global theme, theme_dir

    if theme_dir == "":
        print(
            UI["WARNING"]
            + " * theme_dir in the config is empty by default. Do you want to set up a path?"
            + RESET
        )
        chece = input("(y/n)> ")[:1].lower()
        if chece == "y":
            chece = input("New path? (if doesn't exist, will be created)\n> ").strip().strip('"')
            if not os.path.exists(chece):
                os.makedirs(chece)
                print(UI["PROGRESS"] + " > Created dir..." + RESET)
            else:
                print(UI["PROGRESS"] + " > Found dir..." + RESET)
            theme_dir = chece
            save_config()
            print(UI["SUCCESS"] + "\nSuccess!\n" + RESET)
        else:
            print("Cancelling...\n")
            return

    valid_colors = ", ".join(FORE_MAP.keys())

    while True:
        print(
            f"\nTheme Manager (active: {theme}):\n   1) Create a new theme\n   2) Edit a theme\n   3) Load a theme\n   4) Delete a theme\n   5) Reset to default theme\n   0) Exit"
        )
        tch = input("> ").strip()

        if tch == "1":
            tname = input("\nType a theme name: ").strip()
            if not tname:
                print(UI["WARNING"] + "\n * Theme name cannot be empty!\n" + RESET)
                continue
            print(f"\nAvailable colors: {valid_colors}")
            print("(Press Enter to keep the default value shown in brackets)\n")

            new_theme = {}
            for key, default_val in DEFAULT_THEME.items():
                val = input(f"   {key} [{default_val}]: ").strip().upper()
                new_theme[key] = val if val else default_val

            tfile = os.path.join(theme_dir, f"{tname}.uetheme")
            with open(tfile, "w", encoding="utf-8") as f:
                for k, v in new_theme.items():
                    f.write(f"{k} = {v}\n")

            print(UI["SUCCESS"] + f"\nSuccess! Saved '{tname}.uetheme'!\n" + RESET)

        elif tch == "2":
            files = tlist(theme_dir)
            if not files:
                print(UI["WARNING"] + "\n * No .uetheme files found in theme_dir!\n" + RESET)
                continue
            print("\nSelect a theme to edit or '0' to quit:")
            for idx, f in enumerate(files, start=1):
                print(f"   {idx}) {f}")

            u = input("\n> ").strip()
            if u.isdigit() and 1 <= int(u) <= len(files):
                selected = files[int(u) - 1]
                tpath = os.path.join(theme_dir, selected)

                # Load existing theme values with defaults as fallback
                current_vals = DEFAULT_THEME.copy()
                with open(tpath, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            k, v = line.split("=", 1)
                            current_vals[k.strip().upper()] = v.strip().upper()

                while True:
                    keys = list(current_vals.keys())
                    print(f"\nEditing '{selected}' (Available colors: {valid_colors}):")
                    for idx, k in enumerate(keys, start=1):
                        print(f"   {idx}) {k} = {current_vals[k]}")
                    print("   0) Save & Exit")

                    ek = input("\nSelect entry > ").strip()
                    if ek == "0":
                        with open(tpath, "w", encoding="utf-8") as f:
                            for k, v in current_vals.items():
                                f.write(f"{k} = {v}\n")
                        if theme == selected:
                            load_uetheme_file(tpath)
                        print(UI["SUCCESS"] + f"\nSaved '{selected}'!\n" + RESET)
                        break
                    elif ek.isdigit() and 1 <= int(ek) <= len(keys):
                        chosen_key = keys[int(ek) - 1]
                        new_col = input(f"New color for {chosen_key} [{current_vals[chosen_key]}]: ").strip().upper()
                        if new_col in FORE_MAP:
                            current_vals[chosen_key] = new_col
                        elif new_col == "":
                            pass
                        else:
                            print(UI["WARNING"] + "\n * Invalid color name!\n" + RESET)
                    else:
                        print(UI["WARNING"] + "\n * Invalid entry!\n" + RESET)
            elif u != "0":
                print(UI["ERROR"] + "\nInvalid!\n" + RESET)

        elif tch == "3":
            files = tlist(theme_dir)
            if not files:
                print(UI["WARNING"] + "\n * No .uetheme files found in theme_dir!\n" + RESET)
                continue
            print("\nSelect a theme's index or '0' to quit:")
            for idx, f in enumerate(files, start=1):
                print(f"   {idx}) {f}")

            u = input("\n> ").strip()
            if u.isdigit() and 1 <= int(u) <= len(files):
                selected = files[int(u) - 1]
                tpath = os.path.join(theme_dir, selected)
                load_uetheme_file(tpath)
                theme = selected
                save_config()
                os.system("cls" if os.name == "nt" else "clear")
                Main()
                return
            elif u != "0":
                print(UI["ERROR"] + "\nInvalid!\n" + RESET)

        elif tch == "4":
            files = tlist(theme_dir)
            if not files:
                print(UI["WARNING"] + "\n * No .uetheme files found in theme_dir!\n" + RESET)
                continue
            print("\nSelect a theme to delete or '0' to quit:")
            for idx, f in enumerate(files, start=1):
                print(f"   {idx}) {f}")

            u = input("\n> ").strip()
            if u.isdigit() and 1 <= int(u) <= len(files):
                selected = files[int(u) - 1]
                os.remove(os.path.join(theme_dir, selected))
                if theme == selected:
                    theme = "default"
                    apply_theme()
                    save_config()
                print(UI["SUCCESS"] + f"\nDeleted '{selected}'!\n" + RESET)
            elif u != "0":
                print(UI["ERROR"] + "\nInvalid!\n" + RESET)

        elif tch == "5":
            theme = "default"
            apply_theme()
            save_config()
            os.system("cls" if os.name == "nt" else "clear")
            Main()
            return

        elif tch == "0":
            break


    valid_colors = ", ".join(FORE_MAP.keys())

    while True:
        print(
            f"\nTheme Manager (active: {theme}):\n   1) Create a new theme\n   2) Load a theme\n   3) Delete a theme\n   4) Reset to default theme\n   0) Exit"
        )
        tch = input("> ").strip()

        if tch == "1":
            tname = input("\nType a theme name: ").strip()
            if not tname:
                print(UI["WARNING"] + "\n * Theme name cannot be empty!\n" + RESET)
                continue
            print(f"\nAvailable colors: {valid_colors}")
            print("(Press Enter to keep the default value shown in brackets)\n")

            new_theme = {}
            for key, default_val in DEFAULT_THEME.items():
                val = input(f"   {key} [{default_val}]: ").strip().upper()
                new_theme[key] = val if val else default_val

            tfile = os.path.join(theme_dir, f"{tname}.uetheme")
            with open(tfile, "w", encoding="utf-8") as f:
                for k, v in new_theme.items():
                    f.write(f"{k} = {v}\n")

            print(UI["SUCCESS"] + f"\nSuccess! Saved '{tname}.uetheme'!\n" + RESET)

        elif tch == "2":
            files = tlist(theme_dir)
            if not files:
                print(UI["WARNING"] + "\n * No .uetheme files found in theme_dir!\n" + RESET)
                continue
            print("\nSelect a theme's index or '0' to quit:")
            for idx, f in enumerate(files, start=1):
                print(f"   {idx}) {f}")

            u = input("\n> ").strip()
            if u.isdigit() and 1 <= int(u) <= len(files):
                selected = files[int(u) - 1]
                tpath = os.path.join(theme_dir, selected)
                load_uetheme_file(tpath)
                theme = selected
                save_config()
                print(UI["SUCCESS"] + f"\nLoaded theme '{selected}'!\n" + RESET)
            elif u != "0":
                print(UI["ERROR"] + "\nInvalid!\n" + RESET)

        elif tch == "3":
            files = tlist(theme_dir)
            if not files:
                print(UI["WARNING"] + "\n * No .uetheme files found in theme_dir!\n" + RESET)
                continue
            print("\nSelect a theme to delete or '0' to quit:")
            for idx, f in enumerate(files, start=1):
                print(f"   {idx}) {f}")

            u = input("\n> ").strip()
            if u.isdigit() and 1 <= int(u) <= len(files):
                selected = files[int(u) - 1]
                os.remove(os.path.join(theme_dir, selected))
                if theme == selected:
                    theme = "default"
                    apply_theme()
                    save_config()
                print(UI["SUCCESS"] + f"\nDeleted '{selected}'!\n" + RESET)
            elif u != "0":
                print(UI["ERROR"] + "\nInvalid!\n" + RESET)

        elif tch == "4":
            theme = "default"
            apply_theme()
            save_config()
            print(UI["SUCCESS"] + "\nReset to default theme!\n" + RESET)

        elif tch == "0":
            break
def file0():
    file0_path = os.path.join(os.environ.get("LOCALAPPDATA"), "UNDERTALE\\file0")
    with open(file0_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    while True:
        ch = input(f"Select line (1-{len(lines)}, 3 symbols)/0 to save & exit: ")[:3]
        try:
            line_num = int(ch)
            if 0 < line_num <= len(lines):
                ch2 = input("Input value: ")
                lines[line_num - 1] = ch2 + "\n"
                print("\n")
            elif line_num == 0:
                with open(file0_path, "w", encoding="utf-8") as f:
                    f.writelines(lines)
                print(UI["SUCCESS"] + "\nSuccess!\n", RESET)
                break
            else:
                print(UI["WARNING"] + f"\n* Line must be between 1 and {len(lines)}!\n" + RESET)
        except Exception as e:
            print(UI["ERROR"] + "\nError! Reason:", e, "\n", RESET)

def file9():
    print(UI["WARNING"] + "file9 is the same as file0! Do you want to copy the file0 over it?" + RESET)
    a = input("(y/n)> ")[:1].lower()
    try:
        if a == "y":
            shutil.copy(
                os.environ.get("LOCALAPPDATA") + "\\UNDERTALE\\file0",
                os.environ.get("LOCALAPPDATA") + "\\UNDERTALE\\file9",
            )
            print(UI["SUCCESS"] + "\nSuccess!\n", RESET)
        elif a == "n":
            print(UI["WARNING"] + "* Cancelling..." + RESET)
    except Exception as e:
        print(UI["ERROR"] + "\nError! Reason:", e, "\n", RESET)

def u_ini():
    utconf = configparser.ConfigParser()
    utconf.optionxform = str
    utconf.read(os.path.join(os.environ.get("LOCALAPPDATA"), "UNDERTALE\\undertale.ini"))
    while True:
        ch = input(
            "Select mod:\n   1) Name\n   2) LV\n   3) fun\n   4) Kills\n   5) BC (overall count of items collected)\n   6) TIME\n   7) Room\n   8) Back\n> "
        ).strip()
        try:
            if ch == "1":
                new_fun = input("\nNew value (6 symbols): ")[:6]
                utconf.set("General", "Name", f'"{new_fun}"')
            elif ch == "2":
                new_fun = input("\nNew value: ")
                utconf.set("General", "Love", f'"{new_fun}.000000"')
            elif ch == "3":
                new_fun = input("\nNew value (2 symbols): ")[:2]
                utconf.set("General", "fun", f'"{new_fun}.000000"')
            elif ch == "4":
                new_fun = input("\nNew value: ")
                utconf.set("General", "Kills", f'"{new_fun}.000000"')
            elif ch == "5":
                new_fun = input("\nNew value: ")
                utconf.set("General", "bc", f'"{new_fun}.000000"')
            elif ch == "6":
                new_fun = input("\nNew value: ")
                utconf.set("General", "Time", f'"{new_fun}.000000"')
            elif ch == "7":
                new_fun = input("\nNew value: ")
                utconf.set("General", "Room", f'"{new_fun}.000000"')
            elif ch == "8":
                print("\n")
                break
            else:
                continue

            with open(os.path.join(os.environ.get("LOCALAPPDATA"), "UNDERTALE\\undertale.ini"), "w", encoding="utf-8") as f:
                utconf.write(f)
            print(UI["SUCCESS"] + "\nSuccess!\n", RESET)
        except Exception as e:
            print(UI["ERROR"] + "\nError! Reason:", e, "\n", RESET)
def print_banner():
    banner_width = 41
    term_width = shutil.get_terminal_size(fallback=(80, 24)).columns
    pad = " " * max(0, (term_width - banner_width) // 2)
    end = f"{RESET} "

    lines = [
        f"={UI['LOGO_FG']}{UI['LOGO_BG']}  _  _      ____         _    __   _   {RESET}={end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']}  FJ  L]    F ___J     ___FJ   LJ  FJ_   {end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']} J |  | L  J |___:    F __  L     J  _|  {end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']} | |  | |  | _____|  | |--| |  FJ | |-'  {end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']} F L__J J  F L____:  F L__J J J  LF |__-.{end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']}" + r"J\______/FJ________LJ\____,__LJ__L\_____/" + f"{end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']} J______F |________| J____,__F|__|J_____F{end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']}                                         {end}",
        f"{UI['LOGO_FG']}{UI['LOGO_BG']}           - BY SWAPPERMAWE -            {end}",
        f"{UI['BANNER_BG']}{Style.BRIGHT}{UI['BANNER_TEXT']}               {version} | {pref}               {end}",
        f"={UI['LOGO_FG']}{UI['LOGO_BG']}                                       {RESET}={end}",
    ]

    for line in lines:
        print(UI["BG"] + pad + line)

def startup_load():
    global path_steam, mod_dir, config_ver, profiles_dir, check_upd, theme, theme_dir, savedata

    os.system("cls" if os.name == "nt" else "clear")
    set_title(f"UEdit {version} | {pref}")
    print("\nTrying to load config.json...")
    try:
        with open(f"{config_path}", "r", encoding="utf-8") as f:
            data = json.load(f)
            savedata = data
            path = data.get("path", "C:\\Program Files (x86)\\Steam\\steamapps\\common\\Undertale")
            mod_dir = data.get("mod_dir", "")
            config_ver = int(data.get("config_ver", "3"))
            profiles_dir = data.get("profiles_dir", "")
            check_upd = data.get("check_upd", "n")
            theme = data.get("theme", "default")
            theme_dir = data.get("theme_dir", "")
            path_steam = path

            if theme != "default" and theme_dir:
                tpath = os.path.join(theme_dir, theme)
                if os.path.exists(tpath):
                    load_uetheme_file(tpath)

            print(UI["PROGRESS"] + " > Loaded config.json...\n" + RESET)
    except Exception as e:
        if not isinstance(e, FileNotFoundError):
            print(UI["ERROR"] + "\nError! Reason:", e, "\n", RESET)
        else:
            print(UI["WARNING"] + " * config.json not found! Creating a new one..." + RESET)
            config_ver = req_conf
            save_config()
            print(UI["PROGRESS"] + " > Created & loaded config.json...\n" + RESET)
            print(
                UI["WARNING"]
                + "\n * Auto-update check is disabled by default. You can enable or disable it back in the Other... menu."
                + RESET
            )

    os.system("cls" if os.name == "nt" else "clear")
    set_title(f"UEdit {version} | {pref}")
    print_banner()
def run_other_menu():
    global path_steam, config_ver, mod_dir, profiles_dir, check_upd, savedata

    while True:
        ch = input(
            f"\n{Style.BRIGHT}Other...{RESET}\n"
            f"  [Game & Debug]\n"
            f"   1) Debug Mode (1.08)     2) Undo Debug Mode      3) Launch Game\n"
            f"   4) Backup data.win       5) Restore data.win     c) Delete steam_api.dll\n"
            f"   i) Open Steam Folder     j) Open Saves Folder\n\n"
            f"  [Mods, Assets & Profiles]\n"
            f"   7) Patch .xdelta Mod...  8) Manage Profiles...   f) Replace Game Files...\n\n"
            f"  [Config, Themes & App]\n"
            f"   6) Indication Help...    9) Update Config        a) Reset Config\n"
            f"   b) Edit Config...        d) Auto-Update [{check_upd}]      e) Force Update Check\n"
            f"   g) Theme Manager...      h) Reload Menu          0) Back\n> "
        ).strip().lower()

        try:
            if ch == "1":
                with open(path_steam + "\\data.win", "rb") as f:
                    file_data = bytearray(f.read())
                file_data[0x7748C4] = 0x01
                with open(path_steam + "\\data.win", "wb") as f:
                    f.write(file_data)
                print(UI["SUCCESS"] + "\nSuccess!\n", RESET)

            elif ch == "2":
                with open(path_steam + "\\data.win", "rb") as f:
                    file_data = bytearray(f.read())
                file_data[0x7748C4] = 0x00
                with open(path_steam + "\\data.win", "wb") as f:
                    f.write(file_data)
                print(UI["SUCCESS"] + "\nSuccess!\n", RESET)

            elif ch == "3":
                subprocess.run([path_steam + "\\UNDERTALE.exe"])
                print(UI["SUCCESS"] + "\nSuccess!\n", RESET)

            elif ch == "4":
                shutil.copy(path_steam + "\\data.win", path_steam + "\\backup.win")
                print(UI["SUCCESS"] + "\nSuccess!\n", RESET)

            elif ch == "5":
                if os.path.exists(path_steam + "\\backup.win"):
                    shutil.copy(path_steam + "\\backup.win", path_steam + "\\data.win")
                    print(UI["SUCCESS"] + "\nSuccess!\n", RESET)
                else:
                    print(UI["WARNING"] + "\n* Create a backup first!\n", RESET)

            elif ch == "6":
                print("Indication help:\n")
                print(UI["SUCCESS"] + "Green: Success\n" + RESET)
                print(UI["WARNING"] + " * Yellow: Warning\n" + RESET)
                print(UI["ERROR"] + " ! Red: Error\n" + RESET)
                print(UI["PROGRESS"] + " > Cyan: Progress\n" + RESET)
                print(UI["INFO"] + "White: Info/Misc" + RESET)
                input("\nPress enter to continue: ")
                print("\n")

            elif ch == "7":
                if mod_dir == "":
                    print(
                        UI["WARNING"]
                        + " * mod_dir in the config is empty by default. Do you want to set up a path?"
                        + RESET
                    )
                    chece = input("(y/n)> ")[:1].lower()
                    if chece == "y":
                        chece = input("New path? (if doesn't exist, will be created)\n> ")
                        if os.path.exists(chece):
                            print(UI["PROGRESS"] + " > Found dir..." + RESET)
                            mod_dir = chece
                            save_config()
                            print(UI["PROGRESS"] + "\nSuccess!" + RESET)
                        else:
                            os.makedirs(chece)
                            print(UI["PROGRESS"] + " > Created dir..." + RESET)
                            mod_dir = chece
                            save_config()
                            print(
                                UI["PROGRESS"]
                                + "\nSuccess! If you want to drop your mods, do it now and press enter to continue..."
                                + RESET
                            )
                            input("> ")
                    else:
                        print("Cancelling...\n")
                        continue
                print(UI["PROGRESS"] + " > Loading mods..." + RESET)
                files = modlist(mod_dir)
                while True:
                    print("\nSelect a mod's index or '0' to quit:")
                    for idx, f in enumerate(files, start=1):
                        print(f" {idx}) {f}")
                    u = input("\n> ").strip()
                    if u.isdigit() and 1 <= int(u) <= len(files):
                        selected_mod = files[int(u) - 1]
                        mod_path = os.path.join(mod_dir, selected_mod)
                        data_win_path = os.path.join(path_steam, "data.win")
                        if os.path.exists(mod_path):
                            print(UI["PROGRESS"] + " > Found the mod!" + RESET)
                            print(UI["PROGRESS"] + "\n > Applying the mod..." + RESET)
                            apply_xdelta_patch(data_win_path, mod_path, data_win_path)
                            break
                        else:
                            print(UI["ERROR"] + "\nInvalid!\n")
                    elif u == "0":
                        break
            elif ch == "8":
                if profiles_dir == "":
                    print(
                        UI["WARNING"]
                        + " * profiles_dir in the config is empty by default. Do you want to set up a path?"
                        + RESET
                    )
                    chece = input("(y/n)> ")[:1].lower()
                    if chece == "y":
                        chece = input("New path? (if doesn't exist, will be created)\n> ")
                        if os.path.exists(chece):
                            print(UI["PROGRESS"] + " > Found dir..." + RESET)
                            profiles_dir = chece
                            save_config()
                            print(UI["PROGRESS"] + "\nSuccess!" + RESET)
                        else:
                            os.makedirs(chece)
                            print(UI["PROGRESS"] + " > Created dir..." + RESET)
                            profiles_dir = chece
                            save_config()
                            print(UI["PROGRESS"] + "\nSuccess! Press enter to continue..." + RESET)
                            input("> ")
                    else:
                        print("Cancelling...\n")
                        continue
                while True:
                    print(
                        "Select:\n   1) Make a new profile\n   2) Load a profile\n   3) Delete a profile\n   4) Update a profile\n   0) Exit"
                    )
                    pch = input("> ")[:1]
                    if pch == "1":
                        print("Type a profile name:")
                        name = input("> ")
                        os.mkdir(profiles_dir + f"\\{name}")
                        print(UI["SUCCESS"] + "Success! Do you want to copy over your saves?" + RESET)
                        cho = input("(y/n)> ")[:1].lower()
                        if cho == "y":
                            for fn in ("file0", "file9", "undertale.ini"):
                                shutil.copy(
                                    os.path.join(os.environ.get("LOCALAPPDATA"), f"UNDERTALE\\{fn}"),
                                    profiles_dir + f"\\{name}",
                                )
                                print(UI["PROGRESS"] + f" > Copied {fn}..." + RESET)
                            print(UI["SUCCESS"] + "\nSuccess!\n" + RESET)
                        else:
                            print("Proceeding without updating...\n")
                    elif pch == "2":
                        while True:
                            print("\nSelect a profile's index or '0' to quit:")
                            files = plist(profiles_dir)
                            for idx, f in enumerate(files, start=1):
                                print(f" {idx}) {f}")
                            u = input("> ")
                            if u.isdigit() and 1 <= int(u) <= len(files):
                                selected_profile = files[int(u) - 1]
                                profile_path = os.path.join(profiles_dir, selected_profile)
                                if os.path.exists(profile_path):
                                    for fn in ("file0", "file9", "undertale.ini"):
                                        shutil.copy(
                                            os.path.join(profile_path, fn),
                                            os.path.join(os.environ.get("LOCALAPPDATA"), f"UNDERTALE\\{fn}"),
                                        )
                                        print(UI["PROGRESS"] + f" > Copied {fn}..." + RESET)
                                    print(UI["SUCCESS"] + "\nSuccess!\n" + RESET)
                                    break
                                else:
                                    print(UI["ERROR"] + "\nInvalid!\n")
                            elif u == "0":
                                break
                    elif pch == "3":
                        while True:
                            print("\nSelect a profile's index or '0' to quit:")
                            files = plist(profiles_dir)
                            for idx, f in enumerate(files, start=1):
                                print(f" {idx}) {f}")
                            u = input("> ")
                            if u.isdigit() and 1 <= int(u) <= len(files):
                                selected_profile = files[int(u) - 1]
                                profile_path = os.path.join(profiles_dir, selected_profile)
                                if os.path.exists(profile_path):
                                    shutil.rmtree(profile_path)
                                else:
                                    print(UI["ERROR"] + "\nInvalid!\n")
                            elif u == "0":
                                break
                    elif pch == "4":
                        while True:
                            print("\nSelect a profile's index or '0' to quit:")
                            files = plist(profiles_dir)
                            for idx, f in enumerate(files, start=1):
                                print(f" {idx}) {f}")
                            u = input("> ")
                            if u.isdigit() and 1 <= int(u) <= len(files):
                                selected_profile = files[int(u) - 1]
                                profile_path = os.path.join(profiles_dir, selected_profile)
                                if os.path.exists(profile_path):
                                    for fn in ("file0", "file9", "undertale.ini"):
                                        shutil.copy(
                                            os.path.join(os.environ.get("LOCALAPPDATA"), f"UNDERTALE\\{fn}"),
                                            os.path.join(profile_path, fn),
                                        )
                                        print(UI["PROGRESS"] + f" > Copied {fn}..." + RESET)
                                    print(UI["SUCCESS"] + "\nSuccess!\n" + RESET)
                                    break
                                else:
                                    print(UI["ERROR"] + "\nInvalid!\n")
                            elif u == "0":
                                break
                    elif pch == "0":
                        break

            elif ch == "9":
                if config_ver < req_conf:
                    print(f"Detected config v.{config_ver}. Updating...")
                    config_ver = req_conf
                    save_config()
                    print(UI["SUCCESS"] + "\nSuccess!\n", RESET)
                else:
                    print("\nYou don't need to update your config, you silly goose!\n")

            elif ch == "a":
                if os.path.exists(config_path):
                    os.remove(config_path)
                    print(UI["SUCCESS"] + "\nSuccess! Press enter to restart.\n", RESET)
                    input("> ")
                    Main()
                else:
                    print(UI["ERROR"] + "\n ! config.json not found!\n", RESET)

            elif ch == "b":
                while True:
                    with open(config_path, "r", encoding="utf-8") as f:
                        cfg = json.load(f)
                    keys = list(cfg.keys())
                    print("\nSelect entry (or '0' to exit):")
                    for idx, k in enumerate(keys, start=1):
                        print(f"   {idx}) {k.replace('_', ' ').title()} - {cfg[k]}")
                    sel = input("> ").strip().lower()
                    if sel == "0":
                        break
                    elif sel.isdigit() and 1 <= int(sel) <= len(keys):
                        chosen_key = keys[int(sel) - 1]
                        new_val = input(f"New value for '{chosen_key}': ").strip()
                        cfg[chosen_key] = new_val
                        if chosen_key == "path":
                            path_steam = new_val
                        elif chosen_key == "mod_dir":
                            mod_dir = new_val
                        elif chosen_key == "profiles_dir":
                            profiles_dir = new_val
                        elif chosen_key == "check_upd":
                            check_upd = new_val
                        elif chosen_key == "config_ver":
                            config_ver = int(new_val)
                        with open(config_path, "w", encoding="utf-8") as f:
                            json.dump(cfg, f, indent=4)
                        savedata = cfg
                        print(UI["SUCCESS"] + "\nSuccess!\n" + RESET)
                    else:
                        print(UI["WARNING"] + "\n* Invalid entry!\n" + RESET)

            elif ch == "c":
                if os.path.exists(path_steam + "\\steam_api.dll"):
                    os.remove(path_steam + "\\steam_api.dll")
                    print(UI["SUCCESS"] + "\nSuccess!\n", RESET)
                else:
                    print(UI["ERROR"] + "\n ! steam_api.dll not found!\n", RESET)

            elif ch == "d":
                check_upd = "y" if check_upd == "n" else "n"
                save_config()
                state = "enabled" if check_upd == "y" else "disabled"
                print(UI["SUCCESS"] + f"\nAuto-updates {state}!\n" + RESET)

            elif ch == "e":
                check_for_updates()

            elif ch == "f":
                replace_game_files_menu()

            elif ch == "g":
                theme_manager_menu()

            elif ch == "h":
                clear_screen()
                Main()
            elif ch == "i":
                os.startfile(path_steam)
            elif ch == "j":
                os.startfile(os.path.join(os.environ.get("LOCALAPPDATA"), "UNDERTALE"))
            elif ch == "0":
                print("\n")
                break
        except Exception as e:
            print(UI["ERROR"] + "\nError! Reason:", e, "\n", RESET)
def Main():
    global path_steam, file_req_u
    file_req_u = 0

    startup_load()

    if check_upd == "y":
        print(UI["PROGRESS"] + " > Checking for updates..." + RESET)
        check_for_updates()

    print("\nSearching for save files...")
    print("\nSearching for Undertale files...\n")
    if os.path.exists(os.path.join(os.environ.get("LOCALAPPDATA"), "UNDERTALE")):
        print(UI["PROGRESS"] + " > Found the Undertale save directory...\n" + RESET)
        for fn in ("file0", "file9", "undertale.ini"):
            if os.path.exists(os.path.join(os.environ.get("LOCALAPPDATA"), f"UNDERTALE\\{fn}")):
                print(UI["PROGRESS"] + f" > Found {fn}..." + RESET)
                file_req_u += 1
            else:
                print(UI["ERROR"] + f" ! {fn} not found!" + RESET)
    else:
        print(UI["ERROR"] + " ! Undertale directory is missing!" + RESET)

    if os.path.exists(path_steam):
        print("\n" + UI["PROGRESS"] + " > Found the main Undertale directory...\n" + RESET)
        for fn, lbl in (("data.win", "data.win"), ("UNDERTALE.exe", "the executable")):
            if os.path.exists(path_steam + f"\\{fn}"):
                print(UI["PROGRESS"] + f" > Found {lbl}..." + RESET)
                file_req_u += 1
            else:
                print(UI["ERROR"] + f" ! {fn} not found!" + RESET)
    else:
        print(
            UI["WARNING"]
            + " * Seems that the Undertale Steam directory is not found. If you have Undertale installed elsewhere, please input the location (or type 'n' to skip and proceed with saves only)"
            + RESET
        )
        utloc = input("> ")
        if os.path.exists(utloc) and utloc != "n":
            path_steam = utloc
            save_config()
            print(UI["PROGRESS"] + " > Updated config.json...\n" + RESET)
            print(UI["PROGRESS"] + " > Found the Undertale directory...\n" + RESET)
            for fn, lbl in (("data.win", "data.win"), ("UNDERTALE.exe", "the executable")):
                if os.path.exists(utloc + f"\\{fn}"):
                    print(UI["PROGRESS"] + f" > Found {lbl}..." + RESET)
                    file_req_u += 1
                else:
                    print(UI["ERROR"] + f" ! {fn} not found!" + RESET)
        elif utloc == "n":
            print(UI["WARNING"] + " * Proceeding with saves only." + RESET)
        else:
            print(UI["ERROR"] + "Invalid!" + RESET)
            input("> ")

    if config_ver < req_conf:
        print(
            UI["WARNING"]
            + "\n * It appears that your config was saved earlier than this release. To fix this, either:\n  1) Delete config.json\n  OR\n  2) If you have the 'Other' menu available, pick the 'Update Config' option.\n"
            + RESET
        )

    if file_req_u == 3:
        print(UI["SUCCESS"] + "\nUndertale save files found. Using saves only.\n" + RESET)
        while True:
            i = input("Select file:\n   1) file0\n   2) file9\n   3) undertale.ini\n> ").strip()
            if i == "1":
                file0()
            elif i == "2":
                file9()
            elif i == "3":
                u_ini()
    elif 0 < file_req_u < 4:
        print(UI["WARNING"] + "\nUndertale save files partially found.\nPlease check your save directory.\n" + RESET)
        input("Press enter to continue: ")
    elif file_req_u == 0:
        print(UI["ERROR"] + "\nNo Undertale files found.\nPlease check your save directory.\n" + RESET)
        input("Press enter to continue: ")
    elif file_req_u > 3:
        print(UI["SUCCESS"] + "\nUndertale files found.\n" + RESET)
        while True:
            i = input("Select file:\n   1) file0\n   2) file9\n   3) undertale.ini\n   4) Other...\n> ").strip()
            if i == "1":
                file0()
            elif i == "2":
                file9()
            elif i == "3":
                u_ini()
            elif i == "4":
                run_other_menu()

try:
    Main()
except Exception as e:
    print(UI["ERROR"] + "\n ! Error! Reason:", e, "\n", RESET)
    input("")
