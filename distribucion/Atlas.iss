[Setup]
AppId=AtlasAI
AppName=Atlas AI
AppVersion=1.0.0
AppPublisher=Joe de Jesús Fernández Diniz
DefaultDirName={autopf}\Atlas AI
DefaultGroupName=Atlas AI
LicenseFile=..\LICENSE
OutputDir=..\dist
OutputBaseFilename=AtlasInstaller
Compression=lzma2
SolidCompression=yes

[Tasks]
Name: "desktopicon"; Description: "Crear acceso directo en el escritorio"; Flags: unchecked

[Files]
Source: "..\dist\Atlas\Atlas.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\dist\Atlas\_internal\*"; DestDir: "{app}\_internal"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Atlas AI"; Filename: "{app}\Atlas.exe"
Name: "{autodesktop}\Atlas AI"; Filename: "{app}\Atlas.exe"; Tasks: desktopicon
