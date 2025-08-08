🛠 XAMPP MySQL Auto Repair Tool
A Python tool to automatically repair corrupted MySQL in XAMPP by restoring clean system files from the built-in backup folder — with safety backups and zero manual file juggling.
Fix the "MySQL shutdown unexpectedly" error in just a few seconds.

-------------------------------------------------------------------------------------

📌 Features 📌
-One-click repair of MySQL database corruption.

-Creates a full backup of your current MySQL data before making changes.

-Restores required system files from XAMPP’s built-in backup folder.

-Works without touching your personal databases (unless they are already corrupted).

-Fully automated — no manual file copying or folder renaming needed.

-------------------------------------------------------------------------------------

🖥 How to Use 🖥
Requirements
-Windows OS

-XAMPP installed in C:\xampp (default location)

-MySQL stopped in XAMPP Control Panel

-Python 3.x installed

Steps:-
  -Stop MySQL from the XAMPP Control Panel.

  -Download the xampp_mysql_repair.py file from this repository.

  -Open Command Prompt:
    Press Win + R, type cmd, press Enter.

  -Navigate to the folder where you saved the script:
    cd path\to\the\folder

  -Run the script:
    python xampp_mysql_repair.py

  -Wait until you see:
    [✓] MySQL Repair Completed Successfully.

Go back to XAMPP Control Panel and start MySQL again.

Open phpMyAdmin to verify that your databases are working.

-------------------------------------------------------------------------------------

⚠ Precautions
-This script automatically creates a backup of your current MySQL data in a folder named data_old before making changes.

-If your databases are critical, manually back them up to another safe location before running the script.

-Do NOT run this while MySQL is running — always stop it first.

-The script is designed for default XAMPP installation paths.
-If XAMPP is installed elsewhere, edit the XAMPP_PATH variable in the script.

-------------------------------------------------------------------------------------

📂 Folder Structure Affected
C:\xampp\mysql\data         # Current MySQL data folder (will be cleaned)
C:\xampp\mysql\data_old     # Backup of your old data
C:\xampp\mysql\backup       # Built-in MySQL files used for repair
