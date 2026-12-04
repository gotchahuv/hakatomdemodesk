from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QStackedWidget, QButtonGroup
from ..paths import db_path
from ..storage import Database
from ..settings import SettingsStore
from .common import label, button, error
from .pages.recognition import RecognitionPage
from .pages.history import HistoryPage
from .pages.settings import SettingsPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Fruit Hackathon — распознавание фруктов")
        self.resize(1240, 820)
        self.setMinimumSize(1000, 700)
        self._closing = False
        self.store = SettingsStore()
        self.settings = self.store.load()
        self.db = Database(db_path())
        root = QWidget()
        self.setCentralWidget(root)
        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        side = QFrame()
        side.setObjectName("sidebar")
        side.setFixedWidth(212)
        nav = QVBoxLayout(side)
        nav.setContentsMargins(20, 30, 20, 24)
        nav.setSpacing(10)
        nav.addWidget(label("FRUIT /", "brand"))
        nav.addWidget(label("Локальная лаборатория", "muted"))
        nav.addSpacing(36)
        self.pages = QStackedWidget()
        self.pages.setContentsMargins(28, 26, 28, 24)
        self.nav_group = QButtonGroup(self)
        for i, text in enumerate(["01  Распознавание", "02  История", "03  Настройки"]):
            btn = button(text, lambda checked=False, idx=i: self.navigate(idx))
            btn.setObjectName("nav")
            btn.setCheckable(True)
            self.nav_group.addButton(btn, i)
            nav.addWidget(btn)
        nav.addStretch()
        nav.addWidget(label("4 КЛАССА", "eyebrow"))
        nav.addWidget(label("Яблоко · Банан\nГруша · Апельсин", "muted"))
        nav.addSpacing(20)
        nav.addWidget(label("DESKTOP  /  v0.1.0", "eyebrow"))
        layout.addWidget(side)
        layout.addWidget(self.pages, 1)
        self.recognition = RecognitionPage(self.db, lambda: self.settings)
        self.history = HistoryPage(self.db)
        self.settings_page = SettingsPage(self.store, self.settings)
        for page in [self.recognition, self.history, self.settings_page]:
            self.pages.addWidget(page)
        self.settings_page.changed.connect(self.apply_settings)
        self.recognition.saved.connect(self.history.refresh)
        self.recognition.controller.idle.connect(self._after_idle)
        self.navigate(0)
        if self.store.load_warning:
            QTimer.singleShot(0, lambda: error(self, self.store.load_warning))

    def navigate(self, index):
        self.pages.setCurrentIndex(index)
        self.nav_group.button(index).setChecked(True)
        if index == 1:
            self.history.refresh()

    def apply_settings(self, settings):
        self.settings = settings
        self.recognition.settings_changed()

    def _after_idle(self):
        if self._closing:
            QTimer.singleShot(0, self.close)

    def closeEvent(self, event):
        if self.recognition.controller.busy:
            self._closing = True
            self.setWindowTitle("Завершение обработки перед закрытием…")
            self.centralWidget().setEnabled(False)
            event.ignore()
            return
        self.recognition.cleanup()
        self.db.close()
        event.accept()
