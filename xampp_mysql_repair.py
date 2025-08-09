r"""
⚠️  IMPORTANT – READ BEFORE RUNNING  ⚠️

This script repairs the "MySQL shutdown unexpectedly" error in XAMPP
by replacing corrupted MySQL system files with the built-in backup.

PRECAUTIONS:
1. 🛑 STOP MySQL from the XAMPP Control Panel before running this script.
2. 📂 This script is designed for XAMPP installed in C:\xampp only.
   If your installation is in another location, update the paths in the code.
3. 💾 This script makes a backup of your current MySQL data in `data_old`, 
   but if your databases are critical, manually back them up elsewhere first.
4. 🚫 Do NOT run this on a production server or live environment.
5. 🧪 Test in a safe environment before using on valuable data.

After running:
✅ Start MySQL from XAMPP Control Panel
✅ Check phpMyAdmin to ensure your databases are working.

USE AT YOUR OWN RISK.
"""

import os, shutil, sys

XAMPP_PATH = r"C:\xampp"
DATA_PATH = os.path.join(XAMPP_PATH, "mysql", "data")
BACKUP_OLD_PATH = os.path.join(XAMPP_PATH, "mysql", "data_old")
BACKUP_DATA_PATH = os.path.join(XAMPP_PATH, "mysql", "backup")

SYSTEM_FOLDERS = {"mysql", "performance_schema", "phpmyadmin", "test"}
SKIP_FILE = "ibdata1"

def abort(msg):
    print(f"[✘] {msg}")
    sys.exit(1)

def verify_paths():
    for path in [XAMPP_PATH, DATA_PATH, BACKUP_DATA_PATH]:
        if not os.path.exists(path):
            abort(f"Required path not found: {path}")

def backup_current_data():
    try:
        if os.path.exists(BACKUP_OLD_PATH):
            shutil.rmtree(BACKUP_OLD_PATH)
        shutil.copytree(DATA_PATH, BACKUP_OLD_PATH)
        print(f"[+] Backup created at: {BACKUP_OLD_PATH}")
    except Exception as e:
        abort(f"Backup failed: {e}")

def clean_data_folder():
    try:
        for item in os.listdir(DATA_PATH):
            p = os.path.join(DATA_PATH, item)
            if os.path.isdir(p) and item.lower() in SYSTEM_FOLDERS:
                shutil.rmtree(p)
                print(f"[-] Deleted folder: {item}")
            elif os.path.isfile(p) and item != SKIP_FILE:
                os.remove(p)
                print(f"[-] Deleted file: {item}")
    except Exception as e:
        abort(f"Cleanup failed: {e}")

def restore_from_builtin_backup():
    try:
        for item in os.listdir(BACKUP_DATA_PATH):
            if item == SKIP_FILE:
                continue
            src, dst = os.path.join(BACKUP_DATA_PATH, item), os.path.join(DATA_PATH, item)
            if os.path.isdir(src):
                if os.path.exists(dst):
                    shutil.rmtree(dst)
                shutil.copytree(src, dst)
                print(f"[+] Restored folder: {item}")
            else:
                shutil.copy2(src, dst)
                print(f"[+] Restored file: {item}")
    except Exception as e:
        abort(f"Restore failed: {e}")

def main():
    print("=== XAMPP MySQL Auto Repair Tool ===")
    verify_paths()
    backup_current_data()
    clean_data_folder()
    restore_from_builtin_backup()
    print("\n[✓] MySQL Repair Completed Successfully.")

if __name__ == "__main__":
    main()

