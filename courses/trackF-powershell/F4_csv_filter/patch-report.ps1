# F4: which computers need attention?
#
# Reads assets.csv (columns: computer, owner, os, days_since_patch, disk_free_gb).
# A computer needs attention if days_since_patch is more than 30, OR disk_free_gb is less than 20.
# Writes needs_attention.csv with the columns computer, owner, days_since_patch, disk_free_gb (in that order),
# sorted by days_since_patch, biggest first. Then prints exactly one line:
#   <number that need attention> of <number of computers> computers need attention
#
# Replace each placeholder below. Hints:
#   * Everything in a CSV is text. [int]$_.days_since_patch turns it into a number, so 100 comes after 31.
#   * Where-Object { <condition> } keeps the rows where the condition is true. -gt is "greater than", -lt "less than", -or "or".
#   * Sort-Object { [int]$_.days_since_patch } -Descending sorts by the number, not the text.
#   * Select-Object <col>, <col>, ... keeps only those columns, in that order.
#   * Export-Csv -Path <file> -NoTypeInformation writes a CSV (-NoTypeInformation leaves out an extra first line).
#   * @($something).Count counts the rows, even when there's only one.

$computers = Import-Csv -Path assets.csv

$attention = $computers |
    Where-Object { FILLMEIN } |
    FILLMEIN

$attention |
    FILLMEIN |
    FILLMEIN

Write-Output "$(@($attention).Count) of FILLMEIN computers need attention"
