# F7: turn letter.docx (in the current folder) into plain text.
#
# Prints every paragraph of the document that isn't empty, one per line, in order,
# and saves the same lines in letter.txt.

# A .docx file is a zip file. Open it (.NET needs the full path), and read the part with the text: word/document.xml
# (This part is done for you: the README explains each line.)
Add-Type -AssemblyName System.IO.Compression.FileSystem
$path = (Resolve-Path -Path letter.docx).Path
$zip = [System.IO.Compression.ZipFile]::OpenRead($path)
$reader = New-Object System.IO.StreamReader($zip.GetEntry("word/document.xml").Open())
[xml]$document = $reader.ReadToEnd()
$reader.Close()
$zip.Dispose()

# Your part. Replace each placeholder. Hints:
#   * $document.GetElementsByTagName("w:p") gives every paragraph (<w:p> element) in the document.
#   * A paragraph's .InnerText is all of its text joined together; "" means the paragraph is empty.
#   * $lines | Set-Content -Path letter.txt saves the lines; $lines on its own line prints them.

$lines = foreach ($paragraph in FILLMEIN) {
    if (FILLMEIN) {
        $paragraph.InnerText
    }
}

FILLMEIN
$lines
