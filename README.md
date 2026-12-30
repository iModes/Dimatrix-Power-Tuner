# Dimatrix Power Tuner

**Keep the power savings. Keep the features.**

A tiny, open-source Wear OS utility for Samsung Galaxy Watches. It lets you restore selected convenience features while the system power-saving mode remains enabled. Developed by Dima (Dimatrix) with ChatGPT; on-device testing by Dima.

## Features

- Raise to wake / wrist activation gesture.
- Touch to wake.
- Wi-Fi availability in power-saving mode, without forcing a permanent Wi-Fi connection. Bluetooth may take precedence; downloading apps over Wi-Fi while Bluetooth remains connected has not yet been confirmed.
- Automatic localization: 56 locale entries (54 languages plus Brazilian Portuguese and Traditional Chinese variants). English fallback.
- No root, Shizuku, Internet permission, advertising, tracking, or persistent background service.

**Status:** experimental community project. The previous German build was tested on a Galaxy Watch Ultra2 with One UI Watch 9. The multilingual build is signed and structurally verified, but still requires device testing. Galaxy Watch7 compatibility has not yet been confirmed. Other firmware versions may ignore or reject the settings. Not affiliated with Samsung or Google.

## Installation

Download `Dimatrix_Power_Tuner.apk` from Releases. Install Android SDK Platform-Tools on your computer, connect to your watch via Wireless debugging (pair first if needed), and run the following in PowerShell from your platform-tools directory:

```powershell
.\adb install -r "$env:USERPROFILE\Downloads\Dimatrix_Power_Tuner.apk"
.\adb shell pm grant de.dimatrix.powertuner.wifi android.permission.WRITE_SECURE_SETTINGS
```

The permission must be granted once per installation. An in-place update with the same package and signing certificate normally preserves it. Disable debugging after installation, enable power saving, and open the app on the watch. The app does not require ADB at runtime. Some settings are reset by the system each time power saving is re-enabled; open the app and turn the desired features on again.

On recent Android versions that refuse to install applications targeting an older SDK, installation may be blocked; this release deliberately uses target SDK 28 for legacy Wi-Fi control. Test compatibility on your own device. Do not weaken other system security settings to install unknown APKs.

## Wi-Fi behavior and recovery

The app sets `cw_disable_wifimediator=1` when enabling Wi-Fi and requests a radio state change through `WifiManager.setWifiEnabled()`. It checks actual radio state after five seconds, not whether an access point is connected. Turning Wi-Fi off successfully restores the standard mediator value `0`; failed changes attempt to restore the previous value. The system can still change network state, including prioritizing Bluetooth. This is not a permanent Wi-Fi force-on feature. Turning Wi-Fi off may disconnect Wireless ADB.

Before removing the app, switch Wi-Fi off in it to restore the standard mediator. If needed, disable power saving temporarily, reconnect ADB, and run:

```sh
adb shell settings put global cw_disable_wifimediator 0
```

You can then restore Wi-Fi from the watch's normal settings. Uninstalling the app alone does not necessarily restore changed global settings. No health, payment or security settings are modified.

## Build

- JDK 17, Android SDK 35, Gradle 8.9 (Android Gradle Plugin 8.7.3).
- `gradle :app:assembleDebug` builds the Java project. Debug builds have a different signing identity and cannot update the distributed APK without the release signing key.
- `build_offline.py` is the standalone APK generator used for the distributed build, requiring Python 3 and `cryptography`. It checks ZIP integrity, DEX checksums, and APK v2 signature/content digest. It does not replace Android's runtime verification or an on-device test.
- Use environment variables `DIMATRIX_SIGNING_KEY` (PEM private key path, with matching `.cert.der` certificate beside it) and `DIMATRIX_APK_OUT` (output file path) to reproduce a signed build with your own key. If no key exists at the selected path, the script creates a new local key and certificate. Never upload private keys to GitHub. The distributed release key is intentionally not in this repository.
- The Java source and standalone generator implement the same functionality; the APK was generated offline because Android SDK build tools were unavailable. The normal Gradle build was not executed in this environment.

## Translations

The app reads the watch locale automatically. All 11 translatable UI strings and messages are stored locally. See `translations.tsv` for the translation table and `LANGUAGES.md` for the supported locales. Translations are AI-assisted and have not received native-speaker review or round-screen layout testing in every language. Contributions are welcome, especially for terminology and right-to-left layouts. The app name is not translated. Please keep the Java translation table and TSV in sync when making changes.

## License

MIT. See [LICENSE](LICENSE).

[Deutsche Anleitung](README.de.md)
