# Dimatrix Power Tuner

**Energiesparen behalten. Komfortfunktionen behalten.**

Kleine, quelloffene Wear-OS-App für Samsung Galaxy Watches, entwickelt von Dima (Dimatrix) mit ChatGPT. Hardwaretests durch Dima.

Die App steuert die Aktivierungsgeste, Touch to Wake und WLAN bei aktivem Energiesparmodus. WLAN wird nicht dauerhaft erzwungen; Bluetooth kann weiterhin Vorrang haben. Ob der Play Store bei verbundener Bluetooth-Verbindung WLAN für Downloads selbstständig anfordert, ist noch nicht bestätigt.

56 Spracheinträge mit englischer Rückfallsprache, keine Werbung, kein Tracking, keine Internetberechtigung, kein Root, kein Shizuku und kein dauerhaft laufender Hintergrunddienst.

**Teststatus:** Der vorherige deutsche Build wurde auf der Galaxy Watch Ultra2 mit One UI Watch 9 getestet. Der mehrsprachige Build wurde signiert und strukturell geprüft, aber noch nicht auf der Uhr getestet. Die Watch7 ist bisher nicht bestätigt. Übersetzungen sind KI-unterstützt und noch nicht vollständig sprachlich oder auf dem runden Display geprüft.

## Installation

APK aus den GitHub Releases herunterladen. ADB Platform-Tools installieren und die Uhr per Wireless Debugging verbinden. In PowerShell im ADB-Ordner:

```powershell
.\adb install -r "$env:USERPROFILE\Downloads\Dimatrix_Power_Tuner.apk"
.\adb shell pm grant de.dimatrix.powertuner.wifi android.permission.WRITE_SECURE_SETTINGS
```

Die Berechtigung ist einmalig je Installation nötig; bei signaturgleichem Update bleibt sie normalerweise erhalten. Debugging anschließend deaktivieren, Energiesparmodus einschalten und App öffnen. Die Uhr kann Einstellungen beim erneuten Aktivieren des Energiesparmodus zurücksetzen. Dann die gewünschten Schalter in der App erneut aktivieren.

## WLAN wiederherstellen

Vor der Deinstallation WLAN in der App ausschalten. Falls nötig, Energiesparmodus vorübergehend ausschalten, ADB erneut verbinden und den ursprünglichen WLAN-Mediator-Wert setzen:

```sh
adb shell settings put global cw_disable_wifimediator 0
```

Die App nutzt die ältere WLAN-API (`targetSdk 28`), die auf manchen Firmware-Versionen nicht mehr funktioniert. Sie verändert globale Systemeinstellungen; eine Deinstallation allein setzt diese nicht zwingend zurück. Gesundheits-, Zahlungs- und Sicherheitseinstellungen werden nicht verändert.

Details zum Quellcode, Build und Lizenz: [README.md](README.md).
