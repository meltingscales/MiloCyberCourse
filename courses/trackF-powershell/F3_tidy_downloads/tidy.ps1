# F3: tidy the folder "downloads" (inside the current folder).
#
# 1. Make the folders downloads\Images, downloads\Documents and downloads\Programs (always all three).
# 2. Go through the files in downloads, sorted by name, and move each one by its extension:
#      .jpg .jpeg .png .gif         -> Images
#      .pdf .docx .txt .csv .xlsx   -> Documents
#      .exe .msi                    -> Programs
#    and print one line per moved file:   <name> -> <folder>
#    Any other file stays where it is (print nothing for it).
# 3. Print:   Moved <number moved> files, left <number left>
#
# Replace each placeholder below. Hints:
#   * $file.Extension is the extension with its dot, like ".jpg". `-in` checks a list and ignores upper/lower case.
#   * Move-Item -Path <file> -Destination <folder> moves a file into a folder.
#   * $moved = $moved + 1 adds one to a counter.

New-Item -ItemType Directory -Force -Path downloads\Images, downloads\Documents, downloads\Programs | Out-Null

$moved = 0
$left = 0
foreach ($file in Get-ChildItem -Path downloads -File | Sort-Object Name) {
    if ($file.Extension -in ".jpg", ".jpeg", ".png", ".gif") {
        $folder = "Images"
    } elseif (FILLMEIN) {
        $folder = "Documents"
    } elseif (FILLMEIN) {
        $folder = "Programs"
    } else {
        $folder = ""
    }

    if ($folder -ne "") {
        FILLMEIN
        Write-Output "$($file.Name) -> $folder"
        FILLMEIN
    } else {
        FILLMEIN
    }
}
Write-Output FILLMEIN
