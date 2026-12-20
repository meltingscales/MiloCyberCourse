# F5: a summary spreadsheet of the helpdesk tickets.
#
# Reads tickets.csv (columns: id, team, priority, hours).
# Writes summary.csv with one row per team, sorted by team name, and the columns:
#   team            the team's name
#   tickets         how many tickets the team has
#   total_hours     the team's hours added up
#   high_priority   how many of the team's tickets have priority "high"
# Writes the same table as a web page, summary.html.
# Then prints exactly one line:
#   Wrote summary.csv and summary.html: <number of teams> teams, <number of tickets> tickets
#
# Replace each placeholder below. Hints:
#   * Group-Object -Property team makes one group per team. A group has .Name (the team), .Count, and .Group (its rows).
#   * [pscustomobject]@{ column = value; ... } makes one new row. The columns come out in the order you write them.
#   * ($rows | Measure-Object -Property hours -Sum).Sum adds up a column.
#   * ConvertTo-Html turns rows into a web page; pipe it into Set-Content -Path summary.html.

$tickets = Import-Csv -Path tickets.csv

$summary = $tickets | Group-Object -Property team | Sort-Object Name | ForEach-Object {
    [pscustomobject]@{
        team          = $_.Name
        tickets       = FILLMEIN
        total_hours   = FILLMEIN
        high_priority = @($_.Group | Where-Object { FILLMEIN }).Count
    }
}

$summary | FILLMEIN
$summary | FILLMEIN

Write-Output FILLMEIN
