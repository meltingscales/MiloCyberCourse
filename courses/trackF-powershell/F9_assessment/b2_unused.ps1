# F9, version B, script 2: which accounts does nobody use?
#
# Reads accounts.csv (columns: account, department, days_since_login, is_admin, mailbox_mb).
# An account is unused if days_since_login is 90 or more.
# 1. Write unused.csv with only the unused accounts, and the columns account, is_admin, days_since_login (in that order),
#    sorted by days_since_login, biggest first.
# 2. Print one line for each department that has unused accounts, sorted by the name of the department:
#      <department>: <number of unused accounts> unused, <their mailbox_mb added up> MB
# 3. Print:   <number of unused accounts> of <number of all accounts> are unused
#
# Write the whole script yourself, in place of the placeholder.

FILLMEIN
