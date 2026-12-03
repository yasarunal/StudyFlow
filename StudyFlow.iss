#define MyAppName "StudyFlow"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Yaþar Ünal"
#define MyAppExeName "StudyFlow.exe"

[Setup]
AppId={{A7C91F20-8D35-4B61-A2F0-123456789000}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\StudyFlow
DefaultGroupName=StudyFlow
OutputDir=.
OutputBaseFilename=StudyFlow_Setup
Compression=lzma
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Masaüstü kýsayolu oluþtur"; GroupDescription: "Ek görevler:"; Flags: unchecked

[Files]
Source: "C:\Users\yasar\Desktop\StudyFlow\dist\StudyFlow.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\StudyFlow"; Filename: "{app}\StudyFlow.exe"
Name: "{autodesktop}\StudyFlow"; Filename: "{app}\StudyFlow.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\StudyFlow.exe"; Description: "StudyFlow uygulamasýný baþlat"; Flags: postinstall nowait skipifsilent