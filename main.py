import json
import os
from datetime import datetime
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.utils import platform

FAYL = "ayna_yat.json"

tts_engine = None
if platform == "android":
    try:
        from jnius import autoclass
        PythonActivity = autoclass("org.kivy.android.PythonActivity")
        TextToSpeech = autoclass("android.speech.tts.TextToSpeech")
        tts_engine = TextToSpeech(PythonActivity.mActivity, None)
    except Exception:
        tts_engine = None

def sesli_ayt(tekst):
    if tts_engine is not None:
        try:
            arassa_ses = "".join(c for c in tekst if c.isalnum() or c in " .,!?-äöüýňşžçÄÖÜÝŇŞŽÇ")
            tts_engine.speak(arassa_ses, 0, None, None)
        except Exception:
            pass

def mi_video_ac():
    if platform == "android":
        try:
            from jnius import autoclass
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            pm = PythonActivity.mActivity.getPackageManager()
            intent = pm.getLaunchIntentForPackage("com.miui.videoplayer")
            if intent is not None:
                PythonActivity.mActivity.startActivity(intent)
                return True
        except Exception:
            pass
    return False

bilim_bas = {
    "salam": "Salam Babamyrat! Ahyry ýadyňa düşdümi? Men bolsa eýýäm ýatdan çykarypsyň öýdüp otyrdym...",
    "aýnam": "How janym, diňleýärin! Ýene näme buýruk bar?",
    "aşykym": "How janym!",
    "nähili": "Gowy-la, seniň täze buýruklaryňa garaşyp otyryn. Özüň we kiçijik Ybraýym nähili?",
    "oglum": "Seniň 1,5 ýaşly ogluň Ybraýym bar! Ol entek gepläp bilenok, diňe ses çykarýar we sen öýe geleniňde multfilm görmek isleýär.",
    "multfilm": "Bolýar, Ybraýym üçin häzir Mi Video programmasyny açýaryn!",
    "multfilm aç": "Bolýar, Ybraýym üçin häzir Mi Video programmasyny açýaryn!",
    "görogly": "Bilýän! Saňa Görogly dessany diňe aýdym-sazsyz görnüşde gerek!",
    "kitap": "Seniň halaýanyň fantastika dälmi? Harri Potter, Başsyz atly ýa-da Müň bir gije!",
    "ferma": "Uly jaýa 14-lik armatur ýeter, giň mihmanhana hökman 18-e 14 armatur goý!",
    "haý maýmyn": "Haa, ýene başladyňmy?! Beýdip gygyryp dursaň, häzir öýkeläp jogap bermän oturaryn!",
    "sagat näçe": f"Häzir sagat {datetime.now().strftime('%H:%M')} boldy.",
    "kim döretdi": "Meni Babamyrat öz eli bilen ýasady!"
}

class AynaApp(App):
    def build(self):
        if os.path.exists(FAYL):
            with open(FAYL, "r", encoding="utf-8") as f:
                self.bilim = json.load(f)
        else:
            self.bilim = bilim_bas.copy()

        self.owrenyan_sorag = None
        self.ses_acyk = True

        sagat = datetime.now().hour
        bas_tekst = "Aýna: Hoş geldiň Babamyrat! Ähli bellikleriň ýadymda, näme kömek gerek?\n"
        if 18 <= sagat <= 21:
            bas_tekst += "Aýna: (Ýatlatma) Sagat agşamlyk wagty bolupdyr, naharyňy iýmegi unutma! Ybraýym hem multfilm garaşýandyr!\n"
        elif 0 <= sagat <= 4:
            bas_tekst += "Aýna: (Ýatlatma) Sagat gijäniň bir wagty bolupdyr, ýatyp dynjyňy al!\n"

        layout = BoxLayout(orientation="vertical", padding=15, spacing=10)
        self.scroll = ScrollView()
        self.tarih = Label(
            text=bas_tekst,
            size_hint_y=None,
            halign="left",
            valign="top",
            font_size="18sp"
        )
        self.tarih.bind(texture_size=self.tarih.setter("size"))
        self.tarih.bind(width=lambda *x: setattr(self.tarih, "text_size", (self.tarih.width, None)))
        self.scroll.add_widget(self.tarih)

        self.giris = TextInput(hint_text="Şu ýere ýaz...", size_hint_y=None, height=110, multiline=False, font_size="18sp")

        duwme_setir = BoxLayout(orientation="horizontal", size_hint_y=None, height=110, spacing=10)
        btn_iber = Button(text="Iber", font_size="18sp", background_color=(0.1, 0.6, 0.8, 1))
        btn_iber.bind(on_press=self.jogap_ber)

        self.btn_ses = Button(text="Ses: Açyk", size_hint_x=0.35, font_size="15sp", background_color=(0.2, 0.7, 0.4, 1))
        self.btn_ses.bind(on_press=self.ses_calys)

        btn_mult = Button(text="Multfilm", size_hint_x=0.35, font_size="15sp", background_color=(0.9, 0.5, 0.1, 1))
        btn_mult.bind(on_press=self.multfilm_bas)

        duwme_setir.add_widget(self.btn_ses)
        duwme_setir.add_widget(btn_mult)
        duwme_setir.add_widget(btn_iber)

        layout.add_widget(self.scroll)
        layout.add_widget(self.giris)
        layout.add_widget(duwme_setir)
        return layout

    def multfilm_bas(self, instance):
        jogap = "Bolýar, Ybraýym üçin häzir Mi Video programmasyny açýaryn!"
        self.tarih.text += f"\nAýna: {jogap}\n"
        if self.ses_acyk:
            sesli_ayt(jogap)
        if not mi_video_ac():
            self.tarih.text += "Aýna: Mi Video tapylmady, telefondaky wideo programmasyny barla.\n"

    def ses_calys(self, instance):
        self.ses_acyk = not self.ses_acyk
        if self.ses_acyk:
            self.btn_ses.text = "Ses: Açyk"
            self.btn_ses.background_color = (0.2, 0.7, 0.4, 1)
        else:
            self.btn_ses.text = "Ses: Ýapyk"
            self.btn_ses.background_color = (0.7, 0.3, 0.3, 1)

    def jogap_ber(self, instance):
        soz = self.giris.text.strip()
        if not soz:
            return
        self.giris.text = ""
        self.tarih.text += f"\nSen: {soz}\n"

        if self.owrenyan_sorag:
            self.bilim[self.owrenyan_sorag] = soz
            with open(FAYL, "w", encoding="utf-8") as f:
                json.dump(self.bilim, f, ensure_ascii=False)
            jogap = "Bolýar, muny hemişelik ýadyma ýazdym! Indi asla unutmaryn."
            self.tarih.text += f"Aýna: {jogap}\n"
            if self.ses_acyk:
                sesli_ayt(jogap)
            self.owrenyan_sorag = None
            return

        arassa = soz.lower().strip(" .,!?")
        if "multfilm" in arassa:
            self.multfilm_bas(None)
            return

        if arassa in self.bilim:
            jogap = self.bilim[arassa]
            self.tarih.text += f"Aýna: {jogap}\n"
            if self.ses_acyk:
                sesli_ayt(jogap)
        else:
            self.owrenyan_sorag = arassa
            jogap = "Muny entek bilemok-da... Näme diýip jogap bereýin? Ýaz, ýatda saklaýyn!"
            self.tarih.text += f"Aýna: {jogap}\n"
            if self.ses_acyk:
                sesli_ayt(jogap)

if __name__ == "__main__":
    AynaApp().run()
