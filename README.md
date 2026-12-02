# CEOL Remote

[Version française](README.fr.md)

**Giving the Denon CEOL piccolo DRA-N4 a second life.**

CEOL Remote is a free, independent, non-commercial digital remote control for the Denon CEOL piccolo DRA-N4 network receiver. It uses Apple Shortcuts to operate the receiver directly from an iPhone or Mac.

Denon's original Quick Setup Guide (page 5) recommended the official **Denon Hi-Fi Remote** app for iOS and Android and specified that the iOS device must be on the same network as the CEOL piccolo. The original app is no longer available on at least the French App Store ([archived app listing](https://iphoneaddict.fr/apps/divertissement/denon-hi-fi-remote.html)). CEOL Remote aims to address this form of software obsolescence and extend the useful life of an otherwise functional receiver. It is an independent alternative for supported functions, not a complete recreation of the original app.

### Project objectives

- Replace the physical remote control for supported functions, particularly when the original remote is missing, lost or damaged.
- Restore direct control from an iPhone or Mac, including volume, bass, treble, balance, Super Dynamic Bass and Source Direct.
- Retrieve actual settings and device information from the receiver, including raw XML status.
- Provide additional convenience features, including predefined tone profiles.
- Reduce dependence on manufacturer applications and online services.

### How it works and network requirements

CEOL Remote uses the HTTP interfaces already built into the DRA-N4, without modifying its firmware. No additional server, paid API or subscription is required.

**The Denon and the Mac or iPhone running CEOL Remote must be connected to the same local network (LAN), be able to communicate with each other, and have the necessary local network access permissions.** They do not need to use the same connection type: the receiver can use Ethernet while the iPhone uses Wi-Fi. Avoid isolated guest networks and VPNs that block local access.

Internet access is needed for downloading the project and Apple signing, and for iCloud synchronization if used. Everyday local control does not require an Internet connection or a cloud service. Once the shortcut is installed on the iPhone, the Mac can be turned off.

This project is not affiliated with Denon or Apple.

## Step 1 — Prepare your Denon CEOL piccolo receiver

Before using Terminal on your Mac, carry out the following steps on the **Denon itself**. The original remote control is not required: the receiver's top-panel buttons can open and navigate the settings menu.

### Connect the receiver to your local network

1. Turn on the Denon CEOL piccolo DRA-N4.
2. Connect it to your router using Ethernet (the NETWORK port on the rear panel) or Wi-Fi. If Wi-Fi is not configured or does not work, use Ethernet. For wireless setup, refer to the Denon manual and its Quick Setup instructions.
3. Connect the Mac and/or iPhone you intend to use to the same local network. Make sure that connected devices are allowed to communicate with one another.

### Find the receiver's private IPv4 address

**Method A — Using the receiver's built-in controls (no remote required)**

1. With the receiver switched on, repeatedly press the **SOURCE** (input source selection) button on its top panel to cycle through the sources until **Settings** appears on the display (or the equivalent in the selected display language).
2. Press the right directional button (→) on the top panel to open the settings menu.
3. Use the directional buttons and the ENTER button on the receiver to navigate to **Network → Network Information → IP Address**.
4. Write down the private IPv4 address displayed. You will need it when running the configuration script on your Mac.

The top-panel procedure, including the English display label **Settings**, has been confirmed on a DRA-N4. You do not need the original physical remote control.

**Method B — Using the original remote control**

1. With the receiver switched on, press **SETUP** on the original remote control.
2. Use the directional buttons and ENTER to navigate to **Network → Network Information → IP Address**.
3. Write down the private IPv4 address displayed.

**Method C — Using your router**

If the receiver is already connected to your LAN, you can also find its address without opening the Denon settings:

1. From your Mac or iPhone, open your router's administration interface.
2. Find the list of connected devices or DHCP leases.
3. Identify the receiver (its default friendly name is “Denon CEOL piccolo”; it may also appear as “Denon DRA-N4” or under a customized name).
4. Write down its private IPv4 address.

See the [Denon front/top panel controls](https://manuals.denon.com/DRAN4/EU/en/OKNRSYfpngsplh.php) and [Network Information](https://manuals.denon.com/DRAN4/EU/EN/BIAJSYxkdyczjc.php) pages of the official manual.

### Check local network access and communication

On the Mac or iPhone that will run the shortcut, open Safari and enter `http://<DENON-IP>` in the address bar, replacing `<DENON-IP>` with the receiver's actual private IPv4 address (without angle brackets). If the Denon web interface appears, HTTP communication is working. If not, check the address, network connection and permissions. See [Denon web control](https://manuals.denon.com/dran4/eu/en/OKNRSYcztoyoeq.php).

Allow local network access when prompted. On iPhone, check **Settings → Privacy & Security → Local Network**. On Mac, check **System Settings → Privacy & Security → Local Network** on macOS versions that provide this setting. Enable access for Shortcuts and the applications used for testing if they are listed. Shortcuts may also ask for permission to contact the receiver when first run. See [Apple's local network access guide](https://support.apple.com/102229).

### Keep the IP address stable

If your router supports it, reserve the receiver's address in its DHCP settings. Leave DHCP enabled on the receiver so that the router can assign the reserved address. Do not publish your private network configuration.

## Step 2 — Install CEOL Remote on your Mac

Once the Denon is connected to your local network and you know its private IPv4 address, proceed with the Mac installation.

Requires Python 3 and Apple Shortcuts on a Mac. Shortcuts was introduced in macOS Monterey (12). The minimum macOS and iOS versions for this particular shortcut have not been verified.

1. On the GitHub repository page, select **Code → Download ZIP**.
2. Extract the ZIP archive and open the extracted project folder in Finder.
3. Open Terminal in the folder containing `configure.py`. You can open Terminal, type `cd ` (including the trailing space), drag that folder from Finder into the Terminal window, and press Return.

From the project directory, run the following three commands in order, waiting for each to finish successfully before proceeding:

```sh
python3 configure.py
shortcuts sign --mode anyone --input local/CEOL_Remote_unsigned.shortcut --output local/CEOL_Remote.shortcut
open local/CEOL_Remote.shortcut
```

Enter your receiver's own private IPv4 address when prompted by the configuration script (just the address, without `http://`, a port or a path). The generated shortcuts are for private use only. Signing sends a copy of the shortcut to Apple; the configuration script itself does not send anything over the network. When Shortcuts opens the signed file, complete the import in the app. Allow local network access and test with a low volume. Never expose the receiver's HTTP or TCP ports to the Internet.

### Changing the receiver's IP address

If the receiver's IP address changes, move or rename both existing files, `local/CEOL_Remote_unsigned.shortcut` and `local/CEOL_Remote.shortcut`, if present, before running the three commands above again. The configuration script refuses to overwrite an existing unsigned shortcut. Generate a new shortcut using the updated private IPv4 address, sign it, and import it into Apple Shortcuts. Keep all generated files private, including any renamed files or backups, and never upload them to GitHub.

After importing the updated shortcut, identify it by name and check that you are running the new copy. If you use an iPhone, sync or transfer the new copy and recreate the Home Screen icon if it still opens the old one.

## Step 3 — Install on iPhone (optional)

1. **iCloud sync.** Sign in to the same Apple Account on both devices. On Mac, open **Shortcuts → Settings → General** and turn on **iCloud Sync**. On iPhone, open **Settings → Apps → Shortcuts** (or **Settings → Shortcuts** on older versions), then turn on **iCloud Sync**. Open **Shortcuts → All Shortcuts** and look for **CEOL Remote**. Wait for it to appear before testing. Sync uses iCloud and also propagates edits and deletions. You can leave the **Copy iCloud Link** sharing option unused.
2. **AirDrop alternative.** With Wi-Fi and Bluetooth on and the devices nearby, select `local/CEOL_Remote.shortcut` in Finder and choose **Share → AirDrop**. Accept the transfer if prompted, open the signed file on your iPhone, and confirm the import in Shortcuts if offered. If it lands in Files, open it from there. AirDrop transfers the file once. Import still depends on iOS, Shortcuts and the signature. If the file cannot be opened in Shortcuts, use iCloud sync after importing it on the Mac.
3. **First run.** Connect the iPhone to the same local network as the Denon, open the shortcut and allow access to the receiver when prompted. Test at low volume. Once the shortcut is installed on the iPhone, the Mac can be turned off. The iPhone sends the commands directly to the receiver.
4. **Home Screen icon.** Open the shortcut's editor using **…**, open **Details**, choose **Add to Home Screen**, then tap **Add**.

See Apple's guides to [Mac sync](https://support.apple.com/guide/shortcuts-mac/sync-shortcuts-apdb3a4240b0/mac), [iPhone sync](https://support.apple.com/guide/shortcuts/apdb3a4240b0/ios), [AirDrop](https://support.apple.com/guide/iphone/iphcd8b9f0af/ios) and [Home Screen shortcuts](https://support.apple.com/guide/shortcuts/apd735880972/ios).

## Features

Volume (presets capped at 25/60), mute, bass, treble, balance, Super Dynamic Bass, Source Direct, three suggested tone presets, source selection, sleep timer, power and raw XML status. Internet radio and wake from standby depend on the receiver's configuration and service availability. Other CEOL models are not certified compatible.

The original fixed-address workflow was successfully imported and multiple commands were tested on a DRA-N4. The generic template was structurally checked; importing and executing the newly generated variant on Apple devices remains to be verified. No claim is made that every action has been tested. Interface menus in the published shortcut template are in French for now.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `python3: command not found` | Install [Python 3 for macOS](https://www.python.org/downloads/macos/), reopen Terminal and check `python3 --version`. If Python cannot find `configure.py`, follow Step 2, item 3 to open the project folder. |
| `shortcuts: command not found` | Check **About This Mac** and open the built-in Shortcuts app. The command needs macOS with Shortcuts. If the app is available but the command is missing, try `/usr/bin/shortcuts help` to check whether the executable is installed or only missing from your shell's search path. |
| Signing or import fails | Run generation first and check that the unsigned file exists. Run the signing command with the Mac online so Apple can validate it. If signing fails, read the Terminal error before continuing and move aside any previous signed output. Open only the newly signed file. If Shortcuts rejects it, try opening it on the Mac first and check the exact error and OS version. [Apple's signing guide](https://support.apple.com/guide/shortcuts-mac/apd455c82f02/mac) |
| `Configuration failed` or file already exists | Enter the receiver's private IPv4 address by itself, without a scheme, port or path. If the error reports an existing file, move or rename both files as described above. For an unexpected URL or action count, restore a matching `configure.py` and template from the same ZIP. |
| The receiver does not respond over HTTP | Turn the Denon on and set **Network → Network Control → On**. In Safari on the device that will run the shortcut, enter `http://<DENON-IP>`, replacing the placeholder with the receiver's current private IPv4 address. If the Denon page does not load, check the address, the local Wi-Fi or Ethernet connection, guest network isolation and any VPN that blocks local access. [Denon web control](https://manuals.denon.com/dran4/eu/en/OKNRSYcztoyoeq.php) |
| Safari works but the shortcut cannot connect | Run it from Shortcuts and allow access to the Denon when prompted. Check the Local Network privacy settings on iPhone or Mac as described in Step 1. If you previously denied a prompt inside the shortcut, open its **Details → Privacy**, reset its permissions if available, then run it again. [Apple local network access](https://support.apple.com/102229) |
| Bass or treble has no audible effect | Turn off **Source Direct** in the shortcut or on the Denon, then retry. Source Direct bypasses tone adjustments. [Denon tone settings](https://manuals.denon.com/dran4/eu/en/WBSPSYkbnfqlsc.php) |
| The Denon responds while on but does not wake | Set **Network → Network Control → On** to keep network control available in standby. Test while the unit is still connected to power. Keeping network control on increases standby power consumption. [Denon Network Control](https://manuals.denon.com/dran4/eu/en/BIAJSYjfstbgxu.php) |
| It stopped working after a restart or router change | Look up the current IP in the Denon's network information. If it changed, reserve the desired address in the router, then follow **Changing the receiver's IP address** above and update any iPhone copy. |
| Internet Radio is silent or a station fails | Try **Internet Radio** on the receiver itself, then try another station. Check the receiver's Internet connection and service availability. The shortcut selects the input. Station playback depends on the receiver and the radio service. [Denon troubleshooting](https://manuals.denon.com/dran4/eu/en/WBSPSYvfmbykjp.php) |

## Adaptation and validation

If a modification to `CEOL_Remote.template.plist` changes the number of HTTP actions, update the corresponding check for 78 HTTP actions in `configure.py` as well. Compatibility with other Denon models remains to be verified.

During the local review, shortcut generation and replacement of the host in all 78 HTTP actions were verified using a fictitious private IPv4 address. Apple signing and import of this version were not tested during that review.

## Confidentiality

Publish only this README, README.fr.md, .gitignore, configure.py and CEOL_Remote.template.plist after reviewing the staged diff. Never upload local/, signed or personalized shortcuts, real device XML, screenshots or network logs. The template uses the reserved non-resolving hostname denon.invalid. It must be configured locally before use. The project includes no telemetry. GitHub account and commit metadata are separate from the contents of the files; consider a dedicated pseudonymous account and GitHub's no-reply commit email if anonymity is required.

## References

- [Official Denon DRA-N4 owner's manual](https://manuals.denon.com/DRAN4/EU/EN/)
- [Denon Hi-Fi Remote and local network requirements — official manual](https://manuals.denon.com/DRAN4/EU/EN/OKNRSYjwhpeozu.php)
- [Original Denon CEOL piccolo Quick Setup Guide (page 5, app installation; copy hosted on Scribd)](https://fr.scribd.com/document/940584138/Ceol-Piccolo)
- [Independent DRA-N4 API research](https://github.com/bansieau/DRA-N4-API)

## Availability

CEOL Remote is available free of charge as a non-commercial project.

The repository currently has no explicit license. The repository does not specify reuse permissions. Ask the project maintainer for permission before redistributing the code, publishing a modified version, or incorporating the code into another project.
