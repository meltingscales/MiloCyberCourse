# F2: the three biggest files in the folder "files" (inside the current folder).
#
# Prints exactly:
#   Biggest files:
#   <name> <size in bytes>        (three lines, biggest first)
#   <count> files, <total size> bytes in total
#
# Replace each placeholder below. Hints:
#   * A file's size in bytes is its Length property.
#   * Sort-Object <property> -Descending puts the biggest first; Select-Object -First 3 keeps three.
#   * Inside ForEach-Object { }, $_ is the current object. "$($_.Name)" puts a property inside text.
#   * Measure-Object -Property Length -Sum gives an object with .Count and .Sum.

Write-Output "Biggest files:"
Get-ChildItem -Path files -File |
    FILLMEIN |
    FILLMEIN |
    ForEach-Object { FILLMEIN }

$stats = Get-ChildItem -Path files -File | FILLMEIN
Write-Output FILLMEIN
