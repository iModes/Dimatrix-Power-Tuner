package de.dimatrix.powertuner.wifi;

import android.app.Activity;
import java.util.Locale;
import android.os.Bundle;
import android.net.wifi.WifiManager;
import android.provider.Settings;
import android.view.View;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.Switch;
import android.widget.TextView;

public final class MainActivity extends Activity implements View.OnClickListener, Runnable {
    private static final String PERMISSION = "android.permission.WRITE_SECURE_SETTINGS";
    private static final String TILT = "ambient_tilt_to_wake", TOUCH = "ambient_touch_to_wake";
    private TextView status;
    private Switch gesture, touch, wifi;
    private int wanted, oldmed;

    // Strings are local and follow the watch locale; no network or services.
    private static String tr(int index) {
        Locale locale = Locale.getDefault();
        String tag = locale.toLanguageTag();
        String lang = locale.getLanguage();
        if (tag.startsWith("pt-BR")) lang = "pt-BR";
        if (tag.startsWith("zh-Hant") || tag.startsWith("zh-TW") || tag.startsWith("zh-HK") || tag.startsWith("zh-MO")) lang = "zh-Hant";
        if (lang.equals("iw")) lang = "he";
        if (lang.equals("in")) lang = "id";
        if (lang.equals("no")) lang = "nb";
        if (lang.equals("tl")) lang = "fil";
        String text;
        switch (lang) {
            case "de": text = "Aktivierungsgeste\nTouch to Wake\nWLAN\nEnergiesparen aktiv\nEnergiesparen aus\nADB-Freigabe fehlt\nLesen fehlgeschlagen\nSchreiben fehlgeschlagen\nWLAN wird umgeschaltet\nWLAN abgelehnt\nWLAN nicht umgeschaltet"; break;
            case "fr": text = "Lever pour activer\nToucher pour activer\nWi-Fi\nÉconomie d’énergie active\nÉconomie d’énergie inactive\nAutorisation ADB requise\nÉchec de lecture\nÉchec d’écriture\nChangement du Wi-Fi\nWi-Fi refusé\nWi-Fi inchangé"; break;
            case "es": text = "Levantar para activar\nTocar para activar\nWi-Fi\nAhorro de energía activo\nAhorro de energía inactivo\nSe requiere permiso ADB\nError de lectura\nError de escritura\nCambiando Wi-Fi\nWi-Fi rechazado\nWi-Fi sin cambios"; break;
            case "it": text = "Alza per attivare\nTocca per attivare\nWi-Fi\nRisparmio energetico attivo\nRisparmio energetico disattivo\nAutorizzazione ADB richiesta\nLettura non riuscita\nScrittura non riuscita\nCambio Wi-Fi\nWi-Fi rifiutato\nWi-Fi invariato"; break;
            case "pt": text = "Levantar para ativar\nTocar para ativar\nWi-Fi\nPoupança de energia ativa\nPoupança de energia inativa\nPermissão ADB necessária\nFalha de leitura\nFalha de escrita\nA alterar Wi-Fi\nWi-Fi recusado\nWi-Fi sem alterações"; break;
            case "pt-BR": text = "Levantar para ativar\nTocar para ativar\nWi-Fi\nEconomia de energia ativa\nEconomia de energia inativa\nPermissão ADB necessária\nFalha na leitura\nFalha na gravação\nAlterando Wi-Fi\nWi-Fi negado\nWi-Fi não alterado"; break;
            case "nl": text = "Optillen om te activeren\nTikken om te activeren\nWifi\nEnergiebesparing aan\nEnergiebesparing uit\nADB-toestemming vereist\nLezen mislukt\nSchrijven mislukt\nWifi omschakelen\nWifi geweigerd\nWifi niet gewijzigd"; break;
            case "pl": text = "Unieś, aby wybudzić\nDotknij, aby wybudzić\nWi-Fi\nOszczędzanie energii włączone\nOszczędzanie energii wyłączone\nWymagana zgoda ADB\nBłąd odczytu\nBłąd zapisu\nPrzełączanie Wi-Fi\nOdmowa zmiany Wi-Fi\nWi-Fi bez zmian"; break;
            case "ru": text = "Поднять для пробуждения\nКоснуться для пробуждения\nWi-Fi\nЭнергосбережение вкл.\nЭнергосбережение выкл.\nНужно разрешение ADB\nОшибка чтения\nОшибка записи\nПереключение Wi-Fi\nЗапрос Wi-Fi отклонён\nWi-Fi не изменён"; break;
            case "uk": text = "Підняти для пробудження\nТоркнутися для пробудження\nWi-Fi\nЕнергозбереження увімк.\nЕнергозбереження вимк.\nПотрібен дозвіл ADB\nПомилка читання\nПомилка запису\nПеремикання Wi-Fi\nЗапит Wi-Fi відхилено\nWi-Fi не змінено"; break;
            case "cs": text = "Probudit zvednutím\nProbudit dotykem\nWi-Fi\nÚspora energie zapnuta\nÚspora energie vypnuta\nNutné oprávnění ADB\nChyba čtení\nChyba zápisu\nPřepínání Wi-Fi\nWi-Fi zamítnuto\nWi-Fi beze změny"; break;
            case "sk": text = "Prebudiť zdvihnutím\nPrebudiť dotykom\nWi-Fi\nÚspora energie zapnutá\nÚspora energie vypnutá\nVyžaduje sa povolenie ADB\nChyba čítania\nChyba zápisu\nPrepínanie Wi-Fi\nWi-Fi zamietnuté\nWi-Fi nezmenené"; break;
            case "hu": text = "Ébresztés emeléssel\nÉbresztés érintéssel\nWi-Fi\nEnergiatakarékosság be\nEnergiatakarékosság ki\nADB-engedély szükséges\nOlvasási hiba\nÍrási hiba\nWi-Fi átkapcsolása\nWi-Fi kérés elutasítva\nWi-Fi nem változott"; break;
            case "ro": text = "Ridică pentru activare\nAtinge pentru activare\nWi-Fi\nEconomisire energie activă\nEconomisire energie inactivă\nPermisiune ADB necesară\nCitire eșuată\nScriere eșuată\nComutare Wi-Fi\nWi-Fi refuzat\nWi-Fi neschimbat"; break;
            case "bg": text = "Повдигане за събуждане\nДокосване за събуждане\nWi-Fi\nЕнергоспестяване вкл.\nЕнергоспестяване изкл.\nНужно е разрешение ADB\nГрешка при четене\nГрешка при запис\nПревключване на Wi-Fi\nWi-Fi отказан\nWi-Fi без промяна"; break;
            case "el": text = "Αφύπνιση με ανύψωση\nΑφύπνιση με άγγιγμα\nWi-Fi\nΕξοικονόμηση ενεργή\nΕξοικονόμηση ανενεργή\nΑπαιτείται άδεια ADB\nΑποτυχία ανάγνωσης\nΑποτυχία εγγραφής\nΕναλλαγή Wi-Fi\nΑπόρριψη Wi-Fi\nWi-Fi αμετάβλητο"; break;
            case "tr": text = "Kaldırarak uyandır\nDokunarak uyandır\nWi-Fi\nGüç tasarrufu açık\nGüç tasarrufu kapalı\nADB izni gerekli\nOkuma başarısız\nYazma başarısız\nWi-Fi değiştiriliyor\nWi-Fi isteği reddedildi\nWi-Fi değişmedi"; break;
            case "sv": text = "Lyft för att väcka\nTryck för att väcka\nWi-Fi\nEnergisparläge på\nEnergisparläge av\nADB-behörighet krävs\nLäsning misslyckades\nSkrivning misslyckades\nVäxlar Wi-Fi\nWi-Fi nekades\nWi-Fi oförändrat"; break;
            case "nb": text = "Løft for å vekke\nTrykk for å vekke\nWi-Fi\nStrømsparing på\nStrømsparing av\nADB-tillatelse kreves\nLesing mislyktes\nSkriving mislyktes\nBytter Wi-Fi\nWi-Fi avvist\nWi-Fi uendret"; break;
            case "da": text = "Løft for at vække\nTryk for at vække\nWi-Fi\nStrømbesparelse til\nStrømbesparelse fra\nADB-tilladelse kræves\nLæsning mislykkedes\nSkrivning mislykkedes\nSkifter Wi-Fi\nWi-Fi afvist\nWi-Fi uændret"; break;
            case "fi": text = "Herätä nostamalla\nHerätä koskettamalla\nWi-Fi\nVirransäästö käytössä\nVirransäästö pois\nADB-lupa vaaditaan\nLuku epäonnistui\nKirjoitus epäonnistui\nVaihdetaan Wi-Fiä\nWi-Fi-pyyntö hylätty\nWi-Fi ei muuttunut"; break;
            case "et": text = "Ärata tõstes\nÄrata puudutades\nWi-Fi\nEnergiasääst sees\nEnergiasääst väljas\nVajalik ADB-luba\nLugemine nurjus\nKirjutamine nurjus\nWi-Fi lülitamine\nWi-Fi taotlus tagasi lükatud\nWi-Fi ei muutunud"; break;
            case "lv": text = "Pacelt, lai pamodinātu\nPieskarties, lai pamodinātu\nWi-Fi\nEnerģijas taupīšana iesl.\nEnerģijas taupīšana izsl.\nNepieciešama ADB atļauja\nLasīšanas kļūda\nRakstīšanas kļūda\nWi-Fi pārslēgšana\nWi-Fi pieprasījums noraidīts\nWi-Fi nav mainīts"; break;
            case "lt": text = "Pakelkite, kad pažadintumėte\nPalieskite, kad pažadintumėte\nWi-Fi\nEnergijos taupymas įjungtas\nEnergijos taupymas išjungtas\nReikia ADB leidimo\nSkaitymo klaida\nRašymo klaida\nPerjungiamas Wi-Fi\nWi-Fi užklausa atmesta\nWi-Fi nepakeistas"; break;
            case "hr": text = "Podigni za buđenje\nDodirni za buđenje\nWi-Fi\nUšteda energije uključena\nUšteda energije isključena\nPotrebna ADB dozvola\nČitanje nije uspjelo\nPisanje nije uspjelo\nPrebacivanje Wi-Fi-ja\nWi-Fi zahtjev odbijen\nWi-Fi nije promijenjen"; break;
            case "sr": text = "Подигни за буђење\nДодирни за буђење\nWi-Fi\nУштеда енергије укључена\nУштеда енергије искључена\nПотребна ADB дозвола\nГрешка читања\nГрешка уписа\nПребацивање Wi-Fi мреже\nWi-Fi захтев одбијен\nWi-Fi није промењен"; break;
            case "sl": text = "Dvigni za prebujanje\nDotakni se za prebujanje\nWi-Fi\nVarčevanje z energijo vklopljeno\nVarčevanje z energijo izklopljeno\nPotrebno je dovoljenje ADB\nBranje ni uspelo\nPisanje ni uspelo\nPreklapljanje Wi-Fi\nWi-Fi zavrnjen\nWi-Fi nespremenjen"; break;
            case "ar": text = "رفع المعصم للتنشيط\nاللمس للتنشيط\nWi-Fi\nتوفير الطاقة مفعّل\nتوفير الطاقة متوقف\nيلزم إذن ADB\nفشلت القراءة\nفشلت الكتابة\nجارٍ تبديل Wi-Fi\nتم رفض طلب Wi-Fi\nلم يتغير Wi-Fi"; break;
            case "he": text = "הרמה להפעלה\nנגיעה להפעלה\nWi-Fi\nחיסכון בחשמל פעיל\nחיסכון בחשמל כבוי\nנדרשת הרשאת ADB\nהקריאה נכשלה\nהכתיבה נכשלה\nמחליף מצב Wi-Fi\nבקשת Wi-Fi נדחתה\nמצב Wi-Fi לא השתנה"; break;
            case "fa": text = "بالا آوردن برای روشن شدن\nلمس برای روشن شدن\nWi-Fi\nذخیره نیرو روشن\nذخیره نیرو خاموش\nمجوز ADB لازم است\nخواندن ناموفق بود\nنوشتن ناموفق بود\nتغییر وضعیت Wi-Fi\nدرخواست Wi-Fi رد شد\nWi-Fi تغییر نکرد"; break;
            case "hi": text = "उठाकर जगाएँ\nछूकर जगाएँ\nवाई-फ़ाई\nपावर सेविंग चालू\nपावर सेविंग बंद\nADB अनुमति आवश्यक\nपढ़ने में विफल\nलिखने में विफल\nवाई-फ़ाई बदल रहा है\nवाई-फ़ाई अनुरोध अस्वीकृत\nवाई-फ़ाई नहीं बदला"; break;
            case "bn": text = "তুলে জাগান\nছুঁয়ে জাগান\nওয়াই-ফাই\nশক্তি সঞ্চয় চালু\nশক্তি সঞ্চয় বন্ধ\nADB অনুমতি প্রয়োজন\nপড়া ব্যর্থ\nলেখা ব্যর্থ\nওয়াই-ফাই বদলানো হচ্ছে\nওয়াই-ফাই অনুরোধ প্রত্যাখ্যাত\nওয়াই-ফাই বদলায়নি"; break;
            case "ur": text = "اٹھا کر جگائیں\nچھو کر جگائیں\nWi-Fi\nتوانائی کی بچت آن\nتوانائی کی بچت آف\nADB کی اجازت درکار ہے\nپڑھنا ناکام\nلکھنا ناکام\nWi-Fi تبدیل ہو رہا ہے\nWi-Fi درخواست مسترد\nWi-Fi تبدیل نہیں ہوا"; break;
            case "th": text = "ยกข้อมือเพื่อปลุก\nแตะเพื่อปลุก\nWi-Fi\nเปิดโหมดประหยัดพลังงาน\nปิดโหมดประหยัดพลังงาน\nต้องได้รับสิทธิ์ ADB\nอ่านไม่สำเร็จ\nเขียนไม่สำเร็จ\nกำลังสลับ Wi-Fi\nคำขอ Wi-Fi ถูกปฏิเสธ\nWi-Fi ไม่เปลี่ยนแปลง"; break;
            case "vi": text = "Nâng cổ tay để bật\nChạm để bật\nWi-Fi\nĐang tiết kiệm pin\nTắt tiết kiệm pin\nCần quyền ADB\nĐọc thất bại\nGhi thất bại\nĐang chuyển Wi-Fi\nYêu cầu Wi-Fi bị từ chối\nWi-Fi chưa thay đổi"; break;
            case "id": text = "Angkat untuk aktifkan\nSentuh untuk aktifkan\nWi-Fi\nHemat daya aktif\nHemat daya nonaktif\nIzin ADB diperlukan\nGagal membaca\nGagal menulis\nMengalihkan Wi-Fi\nPermintaan Wi-Fi ditolak\nWi-Fi tidak berubah"; break;
            case "ms": text = "Angkat untuk mengaktifkan\nSentuh untuk mengaktifkan\nWi-Fi\nPenjimatan kuasa aktif\nPenjimatan kuasa tidak aktif\nKebenaran ADB diperlukan\nGagal membaca\nGagal menulis\nMenukar Wi-Fi\nPermintaan Wi-Fi ditolak\nWi-Fi tidak berubah"; break;
            case "fil": text = "Itaas para gisingin\nPindutin para gisingin\nWi-Fi\nNaka-on ang pagtitipid ng baterya\nNaka-off ang pagtitipid ng baterya\nKailangan ang pahintulot sa ADB\nNabigong basahin\nNabigong isulat\nPinapalitan ang Wi-Fi\nTinanggihan ang Wi-Fi\nHindi nabago ang Wi-Fi"; break;
            case "ko": text = "손목 올려 켜기\n터치로 켜기\nWi-Fi\n절전 모드 켜짐\n절전 모드 꺼짐\nADB 권한 필요\n읽기 실패\n쓰기 실패\nWi-Fi 전환 중\nWi-Fi 요청 거부됨\nWi-Fi 변경 안 됨"; break;
            case "ja": text = "手首を上げて点灯\nタッチして点灯\nWi-Fi\n省電力モード オン\n省電力モード オフ\nADB 権限が必要\n読み取りに失敗\n書き込みに失敗\nWi-Fi 切り替え中\nWi-Fi の要求が拒否されました\nWi-Fi は変更されていません"; break;
            case "zh": text = "抬腕唤醒\n触摸唤醒\nWLAN\n省电模式已开启\n省电模式已关闭\n需要 ADB 权限\n读取失败\n写入失败\n正在切换 WLAN\nWLAN 请求被拒绝\nWLAN 未切换"; break;
            case "zh-Hant": text = "抬腕喚醒\n觸碰喚醒\nWi-Fi\n省電模式已開啟\n省電模式已關閉\n需要 ADB 權限\n讀取失敗\n寫入失敗\n正在切換 Wi-Fi\nWi-Fi 要求遭拒\nWi-Fi 未切換"; break;
            case "ca": text = "Aixeca per activar\nToca per activar\nWi-Fi\nEstalvi d’energia actiu\nEstalvi d’energia inactiu\nCal permís ADB\nError de lectura\nError d’escriptura\nCanviant Wi-Fi\nWi-Fi rebutjat\nWi-Fi sense canvis"; break;
            case "is": text = "Lyfta til að vekja\nSnerta til að vekja\nWi-Fi\nOrkusparnaður virkur\nOrkusparnaður óvirkur\nADB-heimild nauðsynleg\nLestur mistókst\nSkrifun mistókst\nSkiptir um Wi-Fi\nWi-Fi beiðni hafnað\nWi-Fi óbreytt"; break;
            case "mk": text = "Подигни за будење\nДопри за будење\nWi-Fi\nШтедење енергија вклучено\nШтедење енергија исклучено\nПотребна е дозвола ADB\nНеуспешно читање\nНеуспешно запишување\nПрефрлување Wi-Fi\nWi-Fi барањето е одбиено\nWi-Fi не е променето"; break;
            case "sq": text = "Ngrije për ta zgjuar\nPreke për ta zgjuar\nWi-Fi\nKursimi i energjisë aktiv\nKursimi i energjisë joaktiv\nKërkohet leja ADB\nLeximi dështoi\nShkrimi dështoi\nPo ndryshohet Wi-Fi\nKërkesa Wi-Fi u refuzua\nWi-Fi nuk ndryshoi"; break;
            case "kk": text = "Көтеріп ояту\nТүртіп ояту\nWi-Fi\nҚуат үнемдеу қосулы\nҚуат үнемдеу өшірулі\nADB рұқсаты қажет\nОқу қатесі\nЖазу қатесі\nWi-Fi ауыстырылуда\nWi-Fi сұрауы қабылданбады\nWi-Fi өзгермеді"; break;
            case "uz": text = "Ko‘tarib uyg‘otish\nTegib uyg‘otish\nWi-Fi\nQuvvat tejash yoqilgan\nQuvvat tejash o‘chirilgan\nADB ruxsati kerak\nO‘qish amalga oshmadi\nYozish amalga oshmadi\nWi-Fi almashtirilmoqda\nWi-Fi so‘rovi rad etildi\nWi-Fi o‘zgarmadi"; break;
            case "az": text = "Qaldıraraq oyat\nToxunaraq oyat\nWi-Fi\nEnerjiyə qənaət aktivdir\nEnerjiyə qənaət deaktivdir\nADB icazəsi tələb olunur\nOxuma uğursuz oldu\nYazma uğursuz oldu\nWi-Fi dəyişdirilir\nWi-Fi sorğusu rədd edildi\nWi-Fi dəyişmədi"; break;
            case "ka": text = "აწევით გაღვიძება\nშეხებით გაღვიძება\nWi-Fi\nენერგიის დაზოგვა ჩართულია\nენერგიის დაზოგვა გამორთულია\nსაჭიროა ADB ნებართვა\nწაკითხვა ვერ მოხერხდა\nჩაწერა ვერ მოხერხდა\nWi-Fi იცვლება\nWi-Fi მოთხოვნა უარყოფილია\nWi-Fi არ შეცვლილა"; break;
            case "hy": text = "Բարձրացնելով արթնացնել\nՀպումով արթնացնել\nWi-Fi\nԷներգախնայումը միացված է\nԷներգախնայումը անջատված է\nՊահանջվում է ADB թույլտվություն\nԿարդալը ձախողվեց\nԳրելը ձախողվեց\nWi-Fi-ի փոխարկում\nWi-Fi հարցումը մերժվեց\nWi-Fi-ը չի փոխվել"; break;
            case "ta": text = "உயர்த்தி எழுப்பவும்\nதொட்டு எழுப்பவும்\nவைஃபை\nமின்சக்தி சேமிப்பு இயக்கம்\nமின்சக்தி சேமிப்பு நிறுத்தம்\nADB அனுமதி தேவை\nபடிக்க முடியவில்லை\nஎழுத முடியவில்லை\nவைஃபை மாற்றப்படுகிறது\nவைஃபை கோரிக்கை மறுக்கப்பட்டது\nவைஃபை மாறவில்லை"; break;
            case "te": text = "ఎత్తి మేల్కొలపండి\nతాకి మేల్కొలపండి\nవై-ఫై\nపవర్ సేవింగ్ ఆన్\nపవర్ సేవింగ్ ఆఫ్\nADB అనుమతి అవసరం\nచదవడం విఫలమైంది\nరాయడం విఫలమైంది\nవై-ఫై మారుతోంది\nవై-ఫై అభ్యర్థన తిరస్కరించబడింది\nవై-ఫై మారలేదు"; break;
            case "mr": text = "उचलून जागे करा\nस्पर्श करून जागे करा\nवाय-फाय\nऊर्जा बचत सुरू\nऊर्जा बचत बंद\nADB परवानगी आवश्यक\nवाचन अयशस्वी\nलेखन अयशस्वी\nवाय-फाय बदलत आहे\nवाय-फाय विनंती नाकारली\nवाय-फाय बदलले नाही"; break;
            case "sw": text = "Inua ili kuwasha\nGusa ili kuwasha\nWi-Fi\nKuokoa nishati kumewashwa\nKuokoa nishati kumezimwa\nRuhusa ya ADB inahitajika\nUsomaji umeshindwa\nUandishi umeshindwa\nInabadilisha Wi-Fi\nOmbi la Wi-Fi limekataliwa\nWi-Fi haijabadilika"; break;
            default: text = "Raise to wake\nTouch to wake\nWi-Fi\nPower saving on\nPower saving off\nADB permission required\nRead failed\nWrite failed\nSwitching Wi-Fi\nWi-Fi request denied\nWi-Fi not changed";
        }
        return text.split("\n", -1)[index];
    }

    private void format(TextView view, float size, int color) {
        view.setTextSize(size); view.setTextColor(color); view.setGravity(17);
    }
    private Switch toggle(LinearLayout layout, String label, int id) {
        Switch v = new Switch(this);
        v.setText(label); format(v, 13, 0xffeeeeee);
        v.setGravity(0x800013); v.setSwitchPadding(6);
        v.setId(id); v.setOnClickListener(this);
        v.setPadding(0,8,0,8);
        layout.addView(v, -1, -2);
        return v;
    }
    @Override public void onCreate(Bundle state) {
        super.onCreate(state); requestWindowFeature(1);
        ScrollView scroll = new ScrollView(this);
        scroll.setFillViewport(true); scroll.setBackgroundColor(0xff000000);
        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(1); layout.setGravity(17);
        int pad = getResources().getDisplayMetrics().widthPixels / 8;
        layout.setPadding(pad,24,pad,24);
        TextView title = new TextView(this); title.setText("DIMATRIX POWER TUNER");
        format(title,12,0xffb0b0b0); layout.addView(title);
        status = new TextView(this); format(status,18,0xff00c56d);
        status.setPadding(0,8,0,8); layout.addView(status);
        View divider = new View(this); divider.setBackgroundColor(0xff333333);
        layout.addView(divider,-1,1);
        gesture = toggle(layout,tr(0),1);
        touch = toggle(layout,tr(1),2);
        wifi = toggle(layout,tr(2),3);
        scroll.addView(layout); setContentView(scroll);
    }
    @Override public void onResume() { super.onResume(); refresh(); }
    private void readSwitch(Switch v, String key) {
        int value = Settings.Global.getInt(getContentResolver(),key,-1);
        v.setEnabled(value >= 0); v.setChecked(value == 1);
    }
    private void refresh() {
        if (checkSelfPermission(PERMISSION) != 0) {
            status.setText(tr(5)); gesture.setEnabled(false); touch.setEnabled(false); wifi.setEnabled(false); return;
        }
        try {
            boolean power = Settings.Global.getInt(getContentResolver(),"low_power",0) == 1;
            status.setText(power ? tr(3) : tr(4));
            status.setTextColor(power ? 0xff00c56d : 0xffaaaaaa);
            readSwitch(gesture,TILT); readSwitch(touch,TOUCH); refreshWifi();
        } catch (RuntimeException e) {
            status.setText(tr(6)); gesture.setEnabled(false); touch.setEnabled(false); wifi.setEnabled(false);
        }
    }
    @Override public void onClick(View view) {
        if (checkSelfPermission(PERMISSION) != 0) { refresh(); return; }
        try {
            if (view.getId() == 3) { setWifi(((Switch)view).isChecked()); return; }
            boolean ok = Settings.Global.putInt(getContentResolver(),view.getId()==1?TILT:TOUCH,((Switch)view).isChecked()?1:0);
            if (ok) { refresh(); return; }
        } catch (RuntimeException ignored) { }
        refresh(); status.setText(tr(7));
    }
    private WifiManager manager() {
        return (WifiManager)getApplicationContext().getSystemService("wifi");
    }
    private void refreshWifi() {
        wifi.setChecked(manager().isWifiEnabled());
        wifi.setEnabled(true);
    }
    private void restoreMediator() {
        try { Settings.Global.putInt(getContentResolver(), "cw_disable_wifimediator", oldmed); }
        catch (RuntimeException ignored) { }
    }
    @SuppressWarnings("deprecation")
    private void setWifi(boolean enable) {
        try {
            oldmed = Settings.Global.getInt(getContentResolver(), "cw_disable_wifimediator", 0);
            wanted = enable ? 1 : 0;
            if ((!enable || Settings.Global.putInt(getContentResolver(), "cw_disable_wifimediator", 1))
                    && manager().setWifiEnabled(enable)) {
                wifi.setEnabled(false);
                status.setText(tr(8));
                wifi.postDelayed(this, 5000);
                return;
            }
        } catch (RuntimeException ignored) { }
        restoreMediator(); refresh(); status.setText(tr(9));
    }
    @Override public void run() {
        try {
            if (manager().isWifiEnabled() == (wanted == 1)) {
                if (wanted == 1 || Settings.Global.putInt(getContentResolver(), "cw_disable_wifimediator", 0)) {
                    refresh(); return;
                }
            }
        } catch (RuntimeException ignored) { }
        restoreMediator(); refresh(); status.setText(tr(10));
    }
}
