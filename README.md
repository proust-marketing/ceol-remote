# CEOL Remote

[Version française](README.fr.md)

Unofficial, independent Apple Shortcuts remote for the Denon CEOL piccolo DRA-N4. Local HTTP control; no additional server, cloud API, or subscription required. Not affiliated with Denon or Apple.

## Setup (macOS)

Requires Python 3 and Apple Shortcuts on a Mac. Shortcuts was introduced in macOS Monterey (12). The minimum macOS and iOS versions for this particular shortcut have not been verified.

1. On the GitHub repository page, select **Code → Download ZIP**.
2. Extract the ZIP archive and open the extracted project folder in Finder.
3. Open Terminal in the folder containing `configure.py`. You can open Terminal, type `cd ` (including the trailing space), drag that folder from Finder into the Terminal window, and press Return.
4. Find your receiver's private IPv4 address under **Network → Network Information → IP Address** on the receiver or in your router's list of connected devices. The device running the shortcut must be able to reach the receiver over the local network.

If your router supports it, reserve that address for the receiver in its DHCP settings. Leave DHCP enabled on the receiver so the router can assign the reserved address.

From the project directory, run the following three commands in order:

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Enter your receiver's own private IPv4 address when prompted by the configuration script. The generated shortcuts are for private use only. Signing sends a copy of the shortcut to Apple; the configuration script itself does not send anything over the network. When Shortcuts opens the signed file, complete the import in the app. Allow local network access and test with a low volume. Never expose the receiver's HTTP or TCP ports to the Internet.

### Changing the receiver's IP address

If the receiver's IP address changes, move or rename both existing files, `local/CEOL_Remote_unsigned.shortcut` and `local/CEOL_Remote.shortcut`, if present, before running the three commands above again. The configuration script refuses to overwrite an existing unsigned shortcut. Generate a new shortcut using the updated private IPv4 address, sign it, and import it into Apple Shortcuts. Keep all generated files private, including any renamed files or backups, and never upload them to GitHub.

After importing the updated shortcut, identify it by name and check that you are running the new copy. If you use an iPhone, sync or transfer the new copy and recreate the Home Screen icon if it still opens the old one.

## Install on iPhone

1. **iCloud sync.** Sign in to the same Apple Account on both devices. On Mac, open **Shortcuts → Settings → General** and turn on **iCloud Sync**. On iPhone, open **Settings → Apps → Shortcuts** (or **Settings → Shortcuts** on older versions), then turn on **iCloud Sync**. Open **Shortcuts → All Shortcuts** and look for **CEOL Remote**. Wait for it to appear before testing. Sync uses iCloud and also propagates edits and deletions. You can leave the **Copy iCloud Link** sharing option unused.
2. **AirDrop alternative.** With Wi-Fi and Bluetooth on and the devices nearby, select `local/CEOL_Remote.shortcut` in Finder and choose **Share → AirDrop**. Accept the transfer if prompted, open the signed file on your iPhone, and confirm the import in Shortcuts if offered. If it lands in Files, open it from there. AirDrop transfers the file once. Import still depends on iOS, Shortcuts and the signature. If the file cannot be opened in Shortcuts, use iCloud sync after importing it on the Mac.
3. **First run.** Connect the iPhone to a Wi-Fi network that can reach the Denon, open the shortcut and allow access to the receiver when prompted. Test at low volume. Once the shortcut is installed on the iPhone, the Mac can be turned off. The iPhone sends the commands directly to the receiver.
4. **Home Screen icon.** Open the shortcut’s editor using **…**, open **Details**, choose **Add to Home Screen**, then tap **Add**.

See Apple’s guides to [Mac sync](https://support.apple.com/guide/shortcuts-mac/sync-shortcuts-apdb3a4240b0/mac), [iPhone sync](https://support.apple.com/guide/shortcuts/apdb3a4240b0/ios), [AirDrop](https://support.apple.com/guide/iphone/iphcd8b9f0af/ios) and [Home Screen shortcuts](https://support.apple.com/guide/shortcuts/apd735880972/ios).

## Features

Volume (presets capped at 25/60), mute, bass, treble, balance, Super Dynamic Bass, Source Direct, three suggested tone presets, source selection, sleep timer, power and raw XML status. Internet radio and wake from standby depend on the receiver's configuration and service availability. Other CEOL models are not certified compatible.

The original fixed-address workflow was successfully imported and multiple commands were tested on a DRA-N4. The generic template was structurally checked; importing and executing the newly generated variant on Apple devices remains to be verified. No claim is made that every action has been tested. Interface menus are in French for now.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `python3: command not found` | Install [Python 3 for macOS](https://www.python.org/downloads/macos/), reopen Terminal and check `python3 --version`. If Python cannot find `configure.py`, use step 3 above to open the project folder. |
| `shortcuts: command not found` | Check **About This Mac** and open the built-in Shortcuts app. The command needs macOS with Shortcuts. If the app is available but the command is missing, try `/usr/bin/shortcuts help` to check whether the executable is installed or only missing from your shell’s search path. |
| Signing or import fails | Run generation first and check that the unsigned file exists. Run the signing command with the Mac online so Apple can validate it. If signing fails, read the Terminal error before continuing and move aside any previous signed output. Open only the newly signed file. If Shortcuts rejects it, try opening it on the Mac first and check the exact error and OS version. [Apple’s signing guide](https://support.apple.com/guide/shortcuts-mac/apd455c82f02/mac) |
| `Configuration failed` or file already exists | Enter the receiver’s private IPv4 address by itself, without a scheme, port or path. If the error reports an existing file, move or rename both files as described above. For an unexpected URL or action count, restore a matching `configure.py` and template from the same ZIP. |
| The receiver does not respond over HTTP | Turn the Denon on and set **Network → Network Control → On**. In Safari on the device that will run the shortcut, enter `http://<DENON-IP>`, replacing the placeholder with the amplifier’s current private IPv4 address. If the Denon page does not load, check the address, the local Wi-Fi or Ethernet connection, guest network isolation and any VPN that blocks local access. [Denon web control](https://manuals.denon.com/dran4/eu/en/OKNRSYcztoyoeq.php) |
| Safari works but the shortcut cannot connect | Run it from Shortcuts and allow access to the Denon when prompted. On iPhone, check **Settings → Privacy & Security → Local Network** and enable Shortcuts if listed. If you previously denied a prompt inside the shortcut, open its **Details → Privacy**, reset its permissions if available, then run it again. [Apple local network access](https://support.apple.com/102229) |
| Bass or treble has no audible effect | Turn off **Source Direct** in the shortcut or on the Denon, then retry. Source Direct bypasses tone adjustments. [Denon tone settings](https://manuals.denon.com/dran4/eu/en/WBSPSYkbnfqlsc.php) |
| The Denon responds while on but does not wake | Set **Network → Network Control → On** to keep network control available in standby. Test while the unit is still connected to power. Keeping network control on increases standby power consumption. [Denon Network Control](https://manuals.denon.com/dran4/eu/en/BIAJSYjfstbgxu.php) |
| It stopped working after a restart or router change | Look up the current IP in the Denon’s network information. If it changed, reserve the desired address in the router, then follow **Changing the receiver’s IP address** above and update any iPhone copy. |
| Internet Radio is silent or a station fails | Try **Internet Radio** on the receiver itself, then try another station. Check the receiver’s Internet connection and service availability. The shortcut selects the input. Station playback depends on the receiver and the radio service. [Denon troubleshooting](https://manuals.denon.com/dran4/eu/en/WBSPSYvfmbykjp.php) |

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

The repository currently has no explicit license. The repository does not specify reuse permissions. Ask the project maintainer for permission before redistributing the code, publishing a modified version, or incorporating the code into another project.
