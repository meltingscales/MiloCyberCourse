# F6: who is failing to log on?
#
# Reads security.log. Each line looks like:
#   2026-12-01 08:15:02 EventID=4625 Account=jsmith Source=10.0.0.15
# EventID=4625 means a FAILED logon (4624 is a successful one).
# Prints exactly:
#   Failed logons by account:
#   <account> <number of failed logons>      (one line per account with failures, most failures first)
#   ALERT: <account> had <number> failed logons    (for each account with 5 or more, in the same order)
#
# Replace each placeholder below. Hints:
#   * $line -match "text" is true when the line contains the pattern.
#   * After $line -match "Account=(\S+)" is true, $Matches[1] is the part in the brackets: the account name.
#   * Group-Object (with no property) groups identical words; each group has .Name and .Count.
#   * -ge means "greater than or equal".

$accounts = foreach ($line in Get-Content -Path security.log) {
    if (FILLMEIN -and $line -match "Account=(\S+)") {
        FILLMEIN
    }
}

$counts = $accounts | Group-Object | FILLMEIN

Write-Output "Failed logons by account:"
foreach ($group in $counts) {
    Write-Output FILLMEIN
}
foreach ($group in $counts) {
    if (FILLMEIN) {
        Write-Output FILLMEIN
    }
}
