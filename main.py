from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex

from quiz_data import EXERCISES, LESSON_SECTIONS
from scoring import is_correct


NAVY = get_color_from_hex("#14243A")
BLUE = get_color_from_hex("#2764A5")
MINT = get_color_from_hex("#31B6A7")
PAPER = get_color_from_hex("#F3F6FA")
INK = get_color_from_hex("#24344A")
MUTED = get_color_from_hex("#62748A")
WHITE = get_color_from_hex("#FFFFFF")
GREEN = get_color_from_hex("#19704A")
RED = get_color_from_hex("#A23838")


def make_label(
    text,
    font_size=sp(16),
    color=INK,
    bold=False,
    halign="left",
    height=None,
):
    label = Label(
        text=text,
        font_size=font_size,
        color=color,
        bold=bold,
        halign=halign,
        valign="middle",
        size_hint_y=None if height is not None else 1,
        height=height or 0,
        text_size=(None, None),
    )
    label.bind(
        size=lambda widget, size: setattr(widget, "text_size", (size[0], None))
    )
    return label


def make_button(text, callback, color=BLUE):
    button = Button(
        text=text,
        size_hint_y=None,
        height=dp(54),
        font_size=sp(17),
        bold=True,
        color=WHITE,
        background_normal="",
        background_color=color,
    )
    button.bind(on_release=callback)
    return button


class EnglishIntermediateApp(App):
    title = "English for Intermediate"

    def build(self):
        Window.clearcolor = PAPER
        Window.softinput_mode = "below_target"

        self.root_layout = BoxLayout(
            orientation="vertical",
            padding=(dp(18), dp(12)),
            spacing=dp(12),
        )
        self.header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(76),
            spacing=dp(2),
        )
        self.header.add_widget(
            make_label(
                "ENGLISH FOR INTERMEDIATE",
                font_size=sp(21),
                color=NAVY,
                bold=True,
                halign="center",
            )
        )
        self.header.add_widget(
            make_label(
                "Belajar grammar, latihan, dan lihat hasilmu",
                font_size=sp(13),
                color=MUTED,
                halign="center",
            )
        )
        self.root_layout.add_widget(self.header)
        self.content = BoxLayout(orientation="vertical", spacing=dp(12))
        self.root_layout.add_widget(self.content)
        self.show_home()
        return self.root_layout

    def show_home(self, *_):
        self.content.clear_widgets()
        page = BoxLayout(
            orientation="vertical",
            spacing=dp(16),
            padding=(dp(8), dp(12)),
        )
        page.add_widget(
            make_label(
                "Present Tense",
                font_size=sp(27),
                color=NAVY,
                bold=True,
                height=dp(54),
            )
        )
        page.add_widget(
            make_label(
                "Pelajari empat pola present tense dengan penjelasan bahasa "
                "Indonesia, contoh kalimat, dan 10 latihan isian.",
                font_size=sp(17),
                color=INK,
                height=dp(120),
            )
        )
        page.add_widget(make_button("Buka Materi", self.show_lesson, MINT))
        page.add_widget(make_button("Mulai Latihan", self.start_quiz, BLUE))
        page.add_widget(
            make_label(
                "Bisa digunakan tanpa koneksi internet.",
                font_size=sp(14),
                color=MUTED,
                height=dp(40),
            )
        )
        self.content.add_widget(page)

    def show_lesson(self, *_):
        self.content.clear_widgets()
        page = BoxLayout(orientation="vertical", spacing=dp(10))
        scroll = ScrollView(do_scroll_x=False, bar_width=dp(4))
        lesson = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(10),
            padding=(dp(8), dp(4)),
        )
        lesson.bind(minimum_height=lesson.setter("height"))
        for section in LESSON_SECTIONS:
            lesson.add_widget(
                make_label(
                    section["title"],
                    font_size=sp(19),
                    color=BLUE,
                    bold=True,
                    height=dp(38),
                )
            )
            body = make_label(section["body"], font_size=sp(16), color=INK)
            body.size_hint_y = None
            body.bind(
                width=lambda widget, width: setattr(
                    widget, "text_size", (width, None)
                ),
                texture_size=lambda widget, size: setattr(
                    widget, "height", size[1] + dp(16)
                ),
            )
            lesson.add_widget(body)
        scroll.add_widget(lesson)
        page.add_widget(scroll)
        page.add_widget(make_button("Mulai Latihan", self.start_quiz, MINT))
        page.add_widget(make_button("Kembali", self.show_home, NAVY))
        self.content.add_widget(page)

    def start_quiz(self, *_):
        self.question_index = 0
        self.correct_count = 0
        self.show_question()

    def show_question(self):
        self.content.clear_widgets()
        exercise = EXERCISES[self.question_index]
        page = BoxLayout(
            orientation="vertical",
            spacing=dp(12),
            padding=(dp(6), dp(4)),
        )
        page.add_widget(
            make_label(
                f"Latihan {self.question_index + 1} dari {len(EXERCISES)}",
                font_size=sp(15),
                color=MUTED,
                height=dp(30),
            )
        )
        prompt = make_label(
            exercise["prompt"],
            font_size=sp(22),
            color=NAVY,
            bold=True,
        )
        prompt.size_hint_y = 1
        page.add_widget(prompt)
        page.add_widget(
            make_label(
                "Ketik bentuk kata kerja yang tepat. Jika ada dua bagian, "
                "pisahkan dengan spasi.",
                font_size=sp(15),
                color=MUTED,
                height=dp(62),
            )
        )
        self.answer_input = TextInput(
            hint_text="Jawaban kamu",
            multiline=False,
            size_hint_y=None,
            height=dp(54),
            font_size=sp(19),
            foreground_color=INK,
            cursor_color=BLUE,
            padding=(dp(12), dp(14)),
        )
        self.answer_input.bind(on_text_validate=self.check_answer)
        page.add_widget(self.answer_input)
        self.feedback = make_label(
            "",
            font_size=sp(15),
            color=INK,
        )
        page.add_widget(self.feedback)
        self.action_button = make_button("Periksa Jawaban", self.check_answer, BLUE)
        page.add_widget(self.action_button)
        page.add_widget(make_button("Keluar ke Beranda", self.show_home, NAVY))
        self.content.add_widget(page)

    def check_answer(self, *_):
        if self.action_button.text == "Lanjut":
            self.question_index += 1
            if self.question_index == len(EXERCISES):
                self.show_results()
            else:
                self.show_question()
            return

        answer = self.answer_input.text.strip()
        if not answer:
            self.feedback.text = "Isi jawaban terlebih dahulu."
            self.feedback.color = RED
            return

        exercise = EXERCISES[self.question_index]
        correct = is_correct(answer, exercise["accepted_answers"])
        self.answer_input.focus = False
        if correct:
            self.correct_count += 1
            self.feedback.color = GREEN
            self.feedback.text = f"Benar! +10 poin\n{exercise['explanation']}"
        else:
            self.feedback.color = RED
            self.feedback.text = (
                f"Belum tepat. Jawaban: {exercise['answer']}\n"
                f"{exercise['explanation']}"
            )
        self.answer_input.disabled = True
        self.action_button.text = "Lanjut"

    def show_results(self):
        self.content.clear_widgets()
        points = self.correct_count * 10
        percentage = round(self.correct_count / len(EXERCISES) * 100)
        page = BoxLayout(
            orientation="vertical",
            spacing=dp(16),
            padding=(dp(8), dp(12)),
        )
        page.add_widget(
            make_label(
                "Latihan selesai!",
                font_size=sp(28),
                color=NAVY,
                bold=True,
                height=dp(64),
            )
        )
        page.add_widget(
            make_label(
                f"Skor: {points} / 100\n"
                f"Jawaban benar: {self.correct_count} / {len(EXERCISES)}\n"
                f"Nilai: {percentage}%",
                font_size=sp(22),
                color=INK,
                height=dp(150),
            )
        )
        page.add_widget(make_button("Ulangi Latihan", self.start_quiz, MINT))
        page.add_widget(make_button("Kembali ke Beranda", self.show_home, NAVY))
        self.content.add_widget(page)


if __name__ == "__main__":
    EnglishIntermediateApp().run()
