"""0b SSH quiz. Replace each FILLMEIN with a string. Delete the `FILLMEIN = None` line when done."""
FILLMEIN = None

# Q1: the command that generates a new ed25519 key pair (only the -t flag, no comment)
KEYGEN_COMMAND = FILLMEIN

# Q2: the file name of the key you must NEVER share (default ed25519 name)
NEVER_SHARE_FILE = FILLMEIN

# Q3: the file name of the key you paste into GitHub
SHARE_WITH_GITHUB_FILE = FILLMEIN

# Q4: the command that tests your SSH connection to GitHub
TEST_GITHUB_SSH = FILLMEIN

# Q5: the SSH clone URL for the repo meltingscales/MiloCyberCourse
SSH_REMOTE_URL = FILLMEIN

# Q6: the full command that changes the `origin` remote of a repo to the URL from Q5
SWITCH_REMOTE_TO_SSH = FILLMEIN

# Q7: someone gets a copy of your id_ed25519.pub. What should you do?  single letter
#   a) nothing, it's public; that's the point
#   b) delete the key from GitHub and make a new one immediately
#   c) change your GitHub password
PUBLIC_KEY_LEAKED = FILLMEIN

# Q8: someone gets a copy of your id_ed25519 (no .pub). What should you do?  single letter (same choices as Q7)
PRIVATE_KEY_LEAKED = FILLMEIN
