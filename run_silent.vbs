' CodeChecker Silent Launcher (uses pythonw.exe with SW_SHOWNORMAL to avoid SW_HIDE inheritance)
Set WshShell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")
strPath = fso.GetParentFolderName(WScript.ScriptFullName)
WshShell.CurrentDirectory = strPath
WshShell.Run "pythonw.exe " & Chr(34) & strPath & "\main.py" & Chr(34), 1, False

