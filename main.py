from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class AynaApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        self.label = Label(
            text="Salam Babamyrat! Men Ayna.",
            font_size='24sp',
            halign='center'
        )
        btn = Button(
            text="Bas meni",
            size_hint=(1, 0.3),
            font_size='20sp'
        )
        btn.bind(on_press=self.say_hello)
        layout.add_widget(self.label)
        layout.add_widget(btn)
        return layout

    def say_hello(self, instance):
        self.label.text = "Ayna APK ustunlikli isleyar!"

if __name__ == '__main__':
    AynaApp().run()
