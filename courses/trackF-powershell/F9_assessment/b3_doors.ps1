# F9, version B, script 3: whose badge doesn't work?
#
# Reads doors.log. Each line looks like:
#   2026-12-03 08:15:02 Door=Workshop Badge=1042 Status=refused
# Status is refused or opened. Prints exactly:
#   Refused by badge:
#   <badge> <number of times it was refused>    (one line for each badge that was refused, most first)
#   CALL: badge <badge>                         (for each badge with 8 or more, in the same order)
#
# Write the whole script yourself, in place of the placeholder.

FILLMEIN
