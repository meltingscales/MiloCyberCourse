# F1: make a project folder with a script.
#
# Creates, inside the CURRENT folder:
#   <ProjectName>\docs   <ProjectName>\images   <ProjectName>\notes
#   <ProjectName>\notes\todo.txt   containing one line:  TODO for <ProjectName>
# Then prints exactly one line:
#   Created <ProjectName> with 3 folders
# Use $ProjectName everywhere: the grader also runs it with a different name.
#
# Replace each placeholder below. The README's "The idea" shows every command you need.

$ProjectName = FILLMEIN

New-Item -ItemType Directory -Force -Path "$ProjectName\docs" | Out-Null
FILLMEIN
FILLMEIN
Set-Content -Path FILLMEIN -Value FILLMEIN

Write-Output FILLMEIN
