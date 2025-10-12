import cx_Freeze
import sys
import os 

base = None

if sys.platform == 'win32':
    base = "Win32GUI"

os.environ['TCL_LIBRARY'] = r"C:\Users\91834\python\tcl\tcl8.6"
os.environ['TK_LIBRARY'] = r"C:\Users\91834\python\tcl\tk8.6"

executables = [cx_Freeze.Executable("Face Recognition System.py", base=base, icon='icon.ico')]


cx_Freeze.setup(
    name = "Face Recognition System",

    options = {"build_exe": {"packages":['tkinter',"os"],
    "include_files":["icon.ico",'tcl86t.dll','tk86t.dll', 'Images','Data','Attendance','haarcascade_frontalface_default.xml']}},
    version = "2.0",
    description = "Face Recognition System",
    executables = executables
    )
