Set WshShell = WScript.CreateObject("WScript.Shell")
Set oShellLink = WshShell.CreateShortcut(WshShell.SpecialFolders("Desktop") & "\悬浮翻译助手.lnk")
oShellLink.TargetPath = "E:\studyText\前端\translateX\启动翻译助手.bat"
oShellLink.WorkingDirectory = "E:\studyText\前端\translateX"
oShellLink.IconLocation = "%SystemRoot%\System32\shell32.dll, 13"
oShellLink.Description = "悬浮翻译助手"
oShellLink.Save
MsgBox "快捷方式已创建到桌面！", 64, "完成"
