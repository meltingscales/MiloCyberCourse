# F9, version A, script 3: who keeps knocking on the VPN?
#
# Reads vpn.log. Each line looks like:
#   2026-12-03 08:15:02 Result=denied User=jsmith From=203.0.113.7
# Result is denied or allowed. Prints exactly:
#   Denied by address:
#   <address> <number of denied attempts>    (one line for each address with denied attempts, most first)
#   BLOCK: <address>                         (for each address with 8 or more, in the same order)
#
# Write the whole script yourself, in place of the placeholder.

FILLMEIN
