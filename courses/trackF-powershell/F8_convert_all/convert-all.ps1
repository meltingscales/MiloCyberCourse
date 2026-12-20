# F8: convert every Word document in the folder "inbox" to Markdown.
#
# For each .docx file in inbox (sorted by name):
#   * write converted\<name without .docx>.md: each paragraph that isn't empty, with an empty line between paragraphs.
#     A paragraph with the style Heading1 starts with "# ", one with Heading2 starts with "## ".
#   * print:   <file name>: <headings> headings, <paragraphs> paragraphs, <words> words
#     headings   = how many Heading1 or Heading2 paragraphs
#     paragraphs = how many other paragraphs that aren't empty
#     words      = how many words in all of them together (headings too), counting words separated by spaces
# Also write converted\index.csv with the columns file, headings, paragraphs, words (one row per document),
# and finally print:   Converted <number of documents> documents
#
# Replace each placeholder below. Hints are next to them; the README walks through the function.

Add-Type -AssemblyName System.IO.Compression.FileSystem

# Returns one object per paragraph that isn't empty, with .Style ("" if it has none) and .Text
function Get-DocxParagraphs($Path) {
    # open the .docx and read word/document.xml, like in F7 (but with $Path instead of letter.docx)
    $zip = [System.IO.Compression.ZipFile]::OpenRead((Resolve-Path -Path $Path).Path)
    $reader = New-Object System.IO.StreamReader($zip.GetEntry("word/document.xml").Open())
    [xml]$document = $reader.ReadToEnd()
    $reader.Close()
    $zip.Dispose()

    foreach ($paragraph in $document.GetElementsByTagName("w:p")) {
        if ($paragraph.InnerText -ne "") {
            $style = ""
            # a heading's style is in a <w:pStyle w:val="Heading1"/> element inside the paragraph
            $styleElement = $paragraph.GetElementsByTagName("w:pStyle") | Select-Object -First 1
            if ($styleElement) {
                $style = FILLMEIN
            }
            [pscustomobject]@{ Style = $style; Text = $paragraph.InnerText }
        }
    }
}

New-Item -ItemType Directory -Force -Path converted | Out-Null

$index = @()
foreach ($file in FILLMEIN) {
    $markdown = @()
    $headings = 0
    $paragraphs = 0
    $words = 0
    foreach ($p in Get-DocxParagraphs $file.FullName) {
        if ($p.Style -eq "Heading1") {
            $markdown += "# " + $p.Text
            $headings = $headings + 1
        } elseif (FILLMEIN) {
            FILLMEIN
        } else {
            FILLMEIN
        }
        # count the words: split the text at spaces and count the pieces that aren't empty
        $words = $words + @($p.Text -split " " | Where-Object { $_ -ne "" }).Count
    }

    # "`n`n" is two line breaks: an empty line between paragraphs
    $markdown -join "`n`n" | Set-Content -Path FILLMEIN
    Write-Output FILLMEIN
    $index += [pscustomobject]@{ file = $file.Name; headings = $headings; paragraphs = $paragraphs; words = $words }
}

FILLMEIN
Write-Output "Converted $($index.Count) documents"
