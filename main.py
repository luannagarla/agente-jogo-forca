from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.clock import Clock

from ambiente import Forca
from agente import AgenteForca


Window.size = (420, 700)


class ForcaUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=20, **kwargs)

        self.title = Label(
            text=" Jgo da Forca",
            font_size=32,
            size_hint=(1, 0.1)
        )
        self.add_widget(self.title)

        self.input_palavra = TextInput(
            hint_text="Digite a palavra secreta...",
            multiline=False,
            size_hint=(1, 0.12),
            font_size=24
        )
        self.add_widget(self.input_palavra)

        self.btn = Button(
            text="Iniciar",
            size_hint=(1, 0.15),
            font_size=26,
            background_color=(0.2, 0.6, 1, 1)
        )
        self.btn.bind(on_press=self.novo_jogo)
        self.add_widget(self.btn)

        self.img = Image(
            source="images/hang0.png",
            allow_stretch=True,
            keep_ratio=True,
            size_hint=(1, 0.35)
        )
        self.add_widget(self.img)

        self.lbl_palavra = Label(
            text="_ _ _ _ _",
            font_size=40,
            size_hint=(1, 0.12),
            halign="center",
            valign="middle"
        )
        self.add_widget(self.lbl_palavra)

        self.lbl_log = Label(
            text="Aguardando jogo...",
            font_size=20,
            size_hint=(1, 0.15),
            halign="center",
            valign="middle"
        )
        self.add_widget(self.lbl_log)

        self.jogo = None
        self.agente = None

    def novo_jogo(self, *args):
        palavra_digitada = self.input_palavra.text.strip().lower()

        if palavra_digitada:
            palavra = palavra_digitada
        else:
            from random import choice
            lista = ["uva", "casa", "faca", "bala", "bola", "fogo", "mala", "sapo", "limao"]
            palavra = choice(lista)

        tamanho = len(palavra)

        self.jogo = Forca(palavra)
        self.agente = AgenteForca(tamanho)

        self.input_palavra.text = ""
        self.lbl_log.text = "Agente pensando..."
        self.lbl_palavra.text = "_ " * tamanho

        self.atualizar_interface()

        Clock.schedule_once(self.loop_agente, 1.0)

    def atualizar_interface(self):
        erros = self.jogo.erros
        if erros > 6:
            erros = 6

        self.img.source = f"images/hang{erros}.png"
        self.img.reload()

        self.lbl_palavra.text = " ".join(self.jogo.estado)

    def loop_agente(self, *args):
        if not self.jogo or self.jogo.acabou():
            return

        chute = self.agente.escolher_letra(self.jogo.estado, self.jogo.tentadas)
        resultado = self.jogo.tentar_letra(chute)

        self.lbl_log.text = f"Tentou: {chute}"
        self.atualizar_interface()

        if not self.jogo.acabou():
            Clock.schedule_once(self.loop_agente, 0.7)
        else:
            if self.jogo.acertou():
                self.lbl_log.text = "Agente venceu!"
                self.agente.registrar_palavra("".join(self.jogo.estado))
            else:
                self.lbl_log.text = f"Perdeu! Era: {self.jogo.palavra}"


class ForcaApp(App):
    def build(self):
        return ForcaUI()


if __name__ == "__main__":
    ForcaApp().run()
