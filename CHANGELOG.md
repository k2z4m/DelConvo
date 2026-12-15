# CHANGELOG - DelConvo

# v1.2.1
- Updated url.py, main.py, stop.py, package.json, README.md, ascii.py and CHANGELOG.md.
- Fixed a problem where the homepage URL was https://discord.com/quest-home instead of https://discord.com/channels/@me.
- Stop module now quits the driver at critical errors.
- Automatically updates the version in ascii.py.

# v1.2
- Added auth.py. Updated main.py, inputs.py, stop.py, driver.py, guild.py, login.py, url.py and CHANGELOG.md.
- The authentication code request is now supported at login.

# v1.1
- Added cryptosave/ (secret.py, test.py), assets/ (ascii.py), data.py, listener.py, cmd.py and CHANGELOG.md. Updated main.py.
- In this version, you can save your data encrypted in a file (*in the cryptosave/ folder*).
- Added some assets.

# First version of this project - v1.0
- Can delete messages from a server.
- Login only works if you don't get any CAPTCHA or authentication code.