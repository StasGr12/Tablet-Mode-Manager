import tkinter
from tkinter import ttk
import sv_ttk, ctypes, sys, os, winreg

root = tkinter.Tk()
root.title("Tablet Manager")
root.geometry('200x60')

# Check if was run as Admin
try:
    is_admin = os.getuid() == 0
except AttributeError:
    is_admin = ctypes.windll.shell32.IsUserAnAdmin() != 0

if not is_admin:
    ctypes.windll.shell32.ShellExecuteW(
        None,
        "runas",
        sys.executable,
        " ".join(f'"{arg}"' for arg in sys.argv),
        None,
        0
    )
    sys.exit(0)

# Declare Functions
def update_tablet_mode():
    global tablet_mode
    print(tablet_mode)
    if tablet_mode:
        tablet_text.set("Turn Off Tablet Mode!")
        os.system(r"reg add HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\PriorityControl /t REG_DWORD /v ConvertibleSlateMode /d 0 /f")
        tablet_mode = 0
    else:
        tablet_text.set("Turn On Tablet Mode!")
        os.system(r"reg add HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\PriorityControl /t REG_DWORD /v ConvertibleSlateMode /d 1 /f")
        tablet_mode = 1

# Declare UI
label = ttk.Label(root, text="Tablet Mode Manager")
label.pack()
tablet_text = tkinter.StringVar(value="Turn On Tablet Mode!")
tablet_mode_button = ttk.Button(
    root,
    textvariable=tablet_text,
    command=lambda: update_tablet_mode(),
)
tablet_mode_button.pack()
sv_ttk.set_theme("dark")

# Reading Key Status
location = winreg.HKEY_LOCAL_MACHINE
subkey = r"SYSTEM\CurrentControlSet\Control\PriorityControl"
soft = winreg.OpenKeyEx(location, subkey)
value=winreg.QueryValueEx(soft, "ConvertibleSlateMode")
winreg.CloseKey(soft)
tablet_mode=value[0]
print(tablet_mode)
if tablet_mode:
    tablet_text.set("Turn On Tablet Mode!")
else:
    tablet_text.set("Turn Off Tablet Mode!")

root.mainloop()