# CEOL Remote

Unofficial, independent Apple Shortcuts remote for the Denon CEOL piccolo DRA-N4. Local HTTP control; no additional server, cloud API, or subscription required. Not affiliated with Denon or Apple.

## Setup (macOS)

Requires Python 3 and the Apple Shortcuts app.

1. On the GitHub repository page, select **Code → Download ZIP**.
2. Extract the ZIP archive and open the extracted project folder in Finder.
3. Open Terminal in the folder containing `configure.py`. You can open Terminal, type `cd ` (including the trailing space), drag that folder from Finder into the Terminal window, and press Return.
4. Find your receiver's private IPv4 address in its network settings or in your router's list of connected devices. The device running the shortcut must be able to reach the receiver over the local network.

From the project directory, run the following three commands in order:

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Enter your receiver's own private IPv4 address when prompted by the configuration script. The generated shortcuts are for private use only. Signing sends a copy of the shortcut to Apple; the configuration script itself does not send anything over the network. The signed shortcut may sync through iCloud if enabled. Allow local network access and test with a low volume. Never expose the receiver's HTTP or TCP ports to the Internet.

### Changing the receiver's IP address

If the receiver's IP address changes, move or rename both existing files, `local/CEOL_Remote_unsigned.shortcut` and `local/CEOL_Remote.shortcut`, if present, before running the three commands above again. The configuration script refuses to overwrite an existing unsigned shortcut. Generate a new shortcut using the updated private IPv4 address, sign it, and import it into Apple Shortcuts. Keep all generated files private, including any renamed files or backups, and never upload them to GitHub.

## Features

Volume (presets capped at 25/60), mute, bass, treble, balance, Super Dynamic Bass, Source Direct, three suggested tone presets, source selection, sleep timer, power and raw XML status. Internet radio and wake from standby depend on the receiver's configuration and service availability. Other CEOL models are not certified compatible.

The original fixed-address workflow was successfully imported and multiple commands were tested on a DRA-N4. The generic template was structurally checked; importing and executing the newly generated variant on Apple devices remains to be verified. No claim is made that every action has been tested. Interface menus are in French for now.

## Adaptation and validation

If a modification to `CEOL_Remote.template.plist` changes the number of HTTP actions, update the corresponding check for 78 HTTP actions in `configure.py` as well. Compatibility with other Denon models remains to be verified.

During the local review, shortcut generation and replacement of the host in all 78 HTTP actions were verified using a fictitious private IPv4 address. Apple signing and import of this version were not tested during that review.

## Confidentiality

Publish only this README, README.fr.md, .gitignore, configure.py and CEOL_Remote.template.plist after reviewing the staged diff. Never upload local/, signed or personalized shortcuts, real device XML, screenshots or network logs. The template uses the reserved non-resolving hostname denon.invalid. It must be configured locally before use. The project includes no telemetry. GitHub account and commit metadata are separate from the contents of the files; consider a dedicated pseudonymous account and GitHub's no-reply commit email if anonymity is required.

## References

- Denon manual: https://manuals.denon.com/DRAN4/EU/EN/
- Independent DRA-N4 API research: https://github.com/bansieau/DRA-N4-API

## Availability

CEOL Remote is available free of charge as a non-commercial project.
