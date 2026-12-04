STYLE_SHEET = """
QWidget { background: #101010; color: #f5f5f5; font-family: 'Segoe UI'; font-size: 13px; }
QLabel { background: transparent; }
QLabel#h1 { font-size: 28px; font-weight: 650; color: #fff; }
QLabel#h2 { font-size: 17px; font-weight: 600; }
QLabel#brand { font-size: 22px; font-weight: 700; letter-spacing: 3px; }
QLabel#muted { color: #a7a7a7; }
QLabel#eyebrow { color: #999; font-size: 11px; font-weight: 600; letter-spacing: 2px; }
QLabel#demoBanner { background: #1c1c1c; border: 1px solid #666; border-radius: 6px; padding: 12px; color: #eee; }
QFrame#card { background: #181818; border: 1px solid #333; border-radius: 10px; }
QFrame#sidebar { background: #141414; border-right: 1px solid #303030; }
QPushButton { background: #222; color: #fff; border: 1px solid #444; padding: 10px 15px; border-radius: 6px; }
QPushButton:hover { background: #303030; border-color: #999; }
QPushButton:pressed { background: #444; }
QPushButton:focus { border: 1px solid #fff; }
QPushButton:disabled { color: #666; border-color: #303030; background: #191919; }
QPushButton#primary { background: #f5f5f5; color: #111; border-color: #f5f5f5; font-weight: 600; }
QPushButton#primary:hover { background: #d7d7d7; }
QPushButton#primary:pressed { background: #bbb; }
QPushButton#primary:disabled { background: #444; color: #999; border-color: #444; }
QPushButton#nav { text-align: left; border: 1px solid transparent; background: transparent; padding: 13px 15px; color: #aaa; }
QPushButton#nav:hover { background: #252525; color: #fff; }
QPushButton#nav:checked { background: #f0f0f0; color: #111; font-weight: 600; }
QPushButton#nav:focus { border-color: #aaa; }
QListWidget { background: #161616; border: 1px solid #333; border-radius: 6px; outline: 0; }
QListWidget::item { padding: 12px; border-bottom: 1px solid #282828; }
QListWidget::item:selected { background: #e7e7e7; color: #111; }
QListWidget::item:hover:!selected { background: #292929; }
QComboBox, QDoubleSpinBox, QLineEdit { background: #202020; color: #fff; border: 1px solid #555; padding: 8px; border-radius: 5px; min-height: 20px; selection-background-color: #ddd; selection-color: #111; }
QComboBox:focus, QDoubleSpinBox:focus { border-color: #fff; }
QComboBox QAbstractItemView { background: #222; color: #fff; selection-background-color: #ddd; selection-color: #111; }
QProgressBar { background: #222; border: none; border-radius: 2px; max-height: 4px; }
QProgressBar::chunk { background: #eee; }
QScrollBar:vertical { background: #151515; width: 10px; }
QScrollBar::handle:vertical { background: #666; min-height: 30px; border-radius: 4px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QSplitter::handle { background: #333; }
QToolTip { color: #fff; background: #292929; border: 1px solid #666; padding: 5px; }
"""
