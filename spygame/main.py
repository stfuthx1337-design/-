from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle
from kivy.properties import StringProperty
from kivy.core.text import LabelBase
import random
import os

# ========== РЕГИСТРАЦИЯ ШРИФТА ==========
# ИСПРАВЛЕННАЯ ВЕРСИЯ - работает на Android
try:
    # Для Android используем относительный путь
    font_path = 'fonts/Обучи_Чего.ttf'

    # Проверяем существование файла в системе сборки
    if os.path.exists(font_path):
        LabelBase.register(name='CustomFont', fn_regular=font_path)
        FONT = 'CustomFont'
        print(f"✓ Шрифт загружен: {font_path}")
    else:
        # Если файл не найден, пробуем альтернативные пути
        FONT = 'Roboto'
        print("⚠ Шрифт не найден, используется Roboto")

except Exception as e:
    FONT = 'Roboto'
    print(f"⚠ Ошибка загрузки шрифта: {e}")

# ========== НАСТРОЙКА ОКНА ==========
Window.size = (400, 700)
Window.clearcolor = (0.95, 0.90, 1, 1)


# ========== КАСТОМНЫЕ КНОПКИ ==========
class RoundedButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_color = (0, 0, 0, 0)
        self.color = (1, 1, 1, 1)
        self.font_name = FONT
        self.font_size = 20
        self.bold = True

        with self.canvas.before:
            Color(0.6, 0.2, 0.8, 1)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[30, ]
            )

        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


# ========== ЭКРАН МЕНЮ ==========
class MenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)

        layout.add_widget(Label(
            text='ИГРА "ШПИОН"',
            font_name=FONT,
            font_size=36,
            color=(0.5, 0.1, 0.7, 1),
            size_hint_y=None,
            height=100,
            bold=True
        ))

        layout.add_widget(Label(
            text='Загадайте слово:',
            font_name=FONT,
            font_size=18,
            color=(0.3, 0.3, 0.3, 1),
            size_hint_y=None,
            height=30
        ))

        self.word_input = TextInput(
            hint_text='Например: Пирамида',
            size_hint_y=None,
            height=50,
            font_name=FONT,
            font_size=18,
            padding=[15, 10],
            background_color=(1, 1, 1, 0.9),
            foreground_color=(0.2, 0.2, 0.2, 1),
            multiline=False
        )
        layout.add_widget(self.word_input)

        layout.add_widget(Label(
            text='Количество игроков (3-10):',
            font_name=FONT,
            font_size=18,
            color=(0.3, 0.3, 0.3, 1),
            size_hint_y=None,
            height=30
        ))

        self.players_input = TextInput(
            hint_text='Введите число',
            size_hint_y=None,
            height=50,
            font_name=FONT,
            font_size=18,
            padding=[15, 10],
            background_color=(1, 1, 1, 0.9),
            foreground_color=(0.2, 0.2, 0.2, 1),
            input_filter='int',
            multiline=False
        )
        layout.add_widget(self.players_input)

        start_btn = RoundedButton(
            text='НАЧАТЬ ИГРУ',
            size_hint=(None, None),
            size=(280, 60),
            pos_hint={'center_x': 0.5}
        )
        start_btn.bind(on_press=self.start_game)
        layout.add_widget(start_btn)

        self.add_widget(layout)

    def start_game(self, instance):
        app = App.get_running_app()
        app.start_game(self.word_input.text, self.players_input.text)


# ========== ЭКРАН ПЕРЕДАЧИ ТЕЛЕФОНА ==========
class PassScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40, spacing=30)

        self.player_label = Label(
            text='Игроку №1',
            font_name=FONT,
            font_size=72,
            color=(0.6, 0.2, 0.8, 1),
            size_hint_y=None,
            height=150,
            bold=True
        )
        layout.add_widget(self.player_label)

        btn = RoundedButton(
            text='Я ГОТОВ УЗНАТЬ РОЛЬ',
            size_hint=(None, None),
            size=(280, 60),
            pos_hint={'center_x': 0.5}
        )
        btn.bind(on_press=self.show_role)
        layout.add_widget(btn)

        self.add_widget(layout)

    def show_role(self, instance):
        App.get_running_app().show_role()


# ========== ЭКРАН РОЛИ ==========
class RoleScreen(Screen):
    role_text = StringProperty('')

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)

        self.role_display = Label(
            text=self.role_text,
            font_name=FONT,
            font_size=52,
            color=(0.6, 0.2, 0.8, 1),
            size_hint_y=None,
            height=120,
            bold=True
        )
        layout.add_widget(self.role_display)

        self.word_label = Label(
            text='Слово: ???',
            font_name=FONT,
            font_size=28,
            color=(0.8, 0.3, 0.9, 1),
            size_hint_y=None,
            height=60
        )
        layout.add_widget(self.word_label)

        btn = RoundedButton(
            text='ПЕРЕДАТЬ СЛЕДУЮЩЕМУ',
            size_hint=(None, None),
            size=(280, 60),
            pos_hint={'center_x': 0.5}
        )
        btn.bind(on_press=self.next_player)
        layout.add_widget(btn)

        self.add_widget(layout)
        self.bind(role_text=self.update_role)

    def update_role(self, instance, value):
        self.role_display.text = value

    def next_player(self, instance):
        App.get_running_app().next_player()


# ========== ГЛАВНОЕ ПРИЛОЖЕНИЕ ==========
class SpyGame(App):
    def build(self):
        self.sm = ScreenManager()
        self.sm.add_widget(MenuScreen(name='menu'))
        self.sm.add_widget(PassScreen(name='pass'))
        self.sm.add_widget(RoleScreen(name='role'))

        self.player_count = 0
        self.current_player = 1
        self.spy_position = 0
        self.secret_word = ""
        return self.sm

    def start_game(self, word, players):
        word = word.strip()
        try:
            players = int(players.strip())
        except:
            players = 0

        if not word:
            print("Ошибка: Введите слово!")
            return

        if players < 3 or players > 10:
            print("Ошибка: Должно быть от 3 до 10 игроков!")
            return

        self.secret_word = word
        self.player_count = players
        self.spy_position = random.randint(1, players)
        self.current_player = 1

        print(f"🎮 Игра началась! Слово: '{word}', игроков: {players}, шпион: №{self.spy_position}")
        self.sm.get_screen('pass').player_label.text = f"Игроку №{self.current_player}"
        self.sm.current = 'pass'

    def show_role(self):
        screen = self.sm.get_screen('role')
        if self.current_player == self.spy_position:
            screen.role_text = "ШПИОН"
            screen.word_label.text = "Слово: ???"
        else:
            screen.role_text = "МИРНЫЙ ЖИТЕЛЬ"
            screen.word_label.text = f"Слово: {self.secret_word}"
        self.sm.current = 'role'

    def next_player(self):
        if self.current_player < self.player_count:
            self.current_player += 1
            self.sm.get_screen('pass').player_label.text = f"Игроку №{self.current_player}"
            self.sm.current = 'pass'
        else:
            print(f"✅ Все роли розданы! Шпион был игроком №{self.spy_position}")
            print(f"📝 Загаданное слово: {self.secret_word}")
            self.sm.current = 'menu'
            menu = self.sm.get_screen('menu')
            menu.word_input.text = ""
            menu.players_input.text = ""


if __name__ == '__main__':
    SpyGame().run()