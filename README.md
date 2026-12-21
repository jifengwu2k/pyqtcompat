# pyqtcompat

A single-module Qt binding compatibility layer for PyQt6, PySide6, PyQt5, PySide2, PyQt4, and PySide.

## Installation

Install the package with:

```bash
pip install pyqtcompat
```

You must also have at least one supported Qt binding with Qt Multimedia installed in your Python environment:

- `PyQt6`, `PyQt6-WebEngine`
- `PySide6`, `PySide6-Addons`
- `PyQt5`, `PyQtWebEngine`
- `PySide2`
- `PyQt4`
- `PySide`

## Usage

Import the normalized Qt names from `pyqtcompat` instead of importing directly from a specific binding:

```python
from pyqtcompat import QApplication, QLabel, QT_ALIGN_CENTER, execute

application = QApplication([])
label = QLabel('Hello from pyqtcompat')
label.setAlignment(QT_ALIGN_CENTER)
label.show()
raise SystemExit(execute(application))
```

Cross-binding window with a frameless, translucent, stay-on-top overlay:

```python
from pyqtcompat import (
    QApplication, QTextEdit, QRect, QRegion,
    QT_FRAMELESS_WINDOW_HINT,
    QT_WINDOW_STAYS_ON_TOP_HINT,
    QT_WA_TRANSLUCENT_BACKGROUND,
    QT_CROSS_CURSOR,
    QT_LEFT_BUTTON,
    QT_KEY_ESCAPE,
    get_or_create_q_application,
    execute,
)

application = get_or_create_q_application()
text_edit = QTextEdit()
text_edit.setWindowFlags(
    QT_FRAMELESS_WINDOW_HINT | QT_WINDOW_STAYS_ON_TOP_HINT
)
text_edit.setAttribute(QT_WA_TRANSLUCENT_BACKGROUND)
text_edit.setCursor(QT_CROSS_CURSOR)
# Check button or key presses against QT_LEFT_BUTTON / QT_KEY_ESCAPE as needed
text_edit.show()
raise SystemExit(execute(application))
```

You can also inspect which binding was selected. At import time, `pyqtcompat` detects the available binding by first checking for already imported Qt modules and then attempting to import each supported binding in turn. If none is found, importing `pyqtcompat` raises an `ImportError`.

```python
from pyqtcompat import QT_BINDING, QtBindings

print(QT_BINDING)

if QT_BINDING == QtBindings.PyQt6:
    print('PyQt6 detected')
# ... handle other cases
```

## Public API

`pyqtcompat` defines `__all__` at the top of the module. These names are the intended application-facing imports.

Binding and module-level names:

- `QtBindings` — enum of the supported bindings: `PyQt6`, `PySide6`, `PyQt5`, `PySide2`, `PyQt4`, `PySide`
- `QT_BINDING` — the `QtBindings` member detected at import time. Detection checks already imported modules first, then attempts to import each known binding; importing `pyqtcompat` raises `ImportError` if none is available.
- `IS_PYQT`, `IS_PYSIDE`, `IS_QT6`
- `QtCore`, `QtGui` — the binding's `QtCore` and `QtGui` modules, re-exported so callers never import a binding module directly. Enum access inside these modules still follows the binding's own layout (scoped on Qt 6, flat on Qt 5); use the normalized constants below instead of reaching into `Qt.` enums yourself.
- `QtSignal`
- `Slot` — the cross-binding slot decorator (`pyqtSlot` on PyQt, `Slot` on PySide). Use it as `@Slot(str)`.

Common Qt classes exported directly:

- `QTimer`
- `QObject`, `QUrl`
- `QByteArray`, `QBuffer`, `QCoreApplication`, `QEventLoop`
- `QAudioFormat`, `QAudioSource`, `QAudioSink` (`QAudioInput` and `QAudioOutput` supply the source and sink on Qt 4 and Qt 5)
- `QImage`, `QPixmap`, `QColor`, `QPainter`, `QPen`, `QScreen`
- `QRect`, `QRegion`
- `QAbstractSlider`
- `QApplication`
- `QCheckBox`, `QComboBox`, `QDesktopServices`, `QDesktopWidget`, `QFileDialog`
- `QFrame`, `QGroupBox`, `QHBoxLayout`, `QLabel`, `QLineEdit`
- `QMainWindow`, `QMessageBox`, `QPushButton`, `QScrollArea`
- `QSizePolicy`, `QSlider`, `QTextEdit`, `QVBoxLayout`, `QWidget`
- `QWebChannel`, `QWebEngineView`
  - Note: Qt WebChannel and Qt WebEngine do not exist on Qt 4, so `QWebChannel`, `QWebEngineView`, and the `QtWebEngineCore` classes below are `None` when the detected binding is PyQt4 or PySide.
  - `QWebEngineView` and the `QtWebEngineCore` classes require your binding's Qt WebEngine add-on package (for example `PyQt6-WebEngine`, `PyQtWebEngine`, or `PySide6-Addons`).
- `QWebEngineDownloadRequest`, `QWebEngineHttpRequest`, `QWebEngineNewWindowRequest`, `QWebEnginePage`, `QWebEngineProfile`, `QWebEngineScript` — the `QtWebEngineCore` classes, imported from the binding's own `QtWebEngineCore` module on Qt 5 and Qt 6.

Compatibility constants exported directly:

- `Format_RGB32`, `Format_ARGB32`, `Format_RGB888`
- `QT_KEEP_ASPECT_RATIO`, `QT_SMOOTH_TRANSFORMATION`, `QT_ALIGN_CENTER`, `QT_HORIZONTAL`
- `QT_SCROLLBAR_ALWAYS_OFF`, `QT_SCROLLBAR_AS_NEEDED`
- `QSIZEPOLICY_EXPANDING`
- `QT_FRAMELESS_WINDOW_HINT`, `QT_WINDOW_STAYS_ON_TOP_HINT`, `QT_WA_TRANSLUCENT_BACKGROUND`
- `QT_CROSS_CURSOR`, `QT_LEFT_BUTTON`, `QT_KEY_ESCAPE`
- `SLIDER_SINGLE_STEP_ADD`, `SLIDER_SINGLE_STEP_SUB`, `SLIDER_PAGE_STEP_ADD`, `SLIDER_PAGE_STEP_SUB`, `SLIDER_MOVE`
- `QT_AUDIO_STOPPED`, `QT_AUDIO_IDLE`, `QT_AUDIO_NO_ERROR`, `QT_AUDIO_UNDERRUN`
- `QT_READ_ONLY`, `QT_WRITE_ONLY`
- Qt WebEngine enum values, resolved through the Qt 6 scoped or Qt 5 flat layout as needed (all `None` on Qt 4):
  - `WEB_ACTION_BACK`, `WEB_ACTION_FORWARD`, `WEB_ACTION_RELOAD`, `WEB_ACTION_RELOAD_AND_BYPASS_CACHE`, `WEB_ACTION_STOP`, `WEB_ACTION_CUT`, `WEB_ACTION_COPY`, `WEB_ACTION_PASTE`, `WEB_ACTION_PASTE_AND_MATCH_STYLE`, `WEB_ACTION_UNDO`, `WEB_ACTION_REDO`, `WEB_ACTION_SELECT_ALL`, `WEB_ACTION_UNSELECT`, `WEB_ACTION_VIEW_SOURCE`
  - `SAVE_PAGE_FORMAT_SINGLE_HTML`, `SAVE_PAGE_FORMAT_MIME_HTML`, `SAVE_PAGE_FORMAT_COMPLETE_HTML`
  - `INJECTION_POINT_DOCUMENT_CREATION`, `INJECTION_POINT_DOCUMENT_READY`, `INJECTION_POINT_DEFERRED`

Helper functions exported directly:

- `default_audio_input()` and `default_audio_output()` return the default Qt audio devices. Create or reuse a Qt application in your program before calling them.
- `exec_qapplication(app)`
  - Purpose: Run the Qt application event loop with the correct cross-binding call style.
  - Returns: the integer exit code returned by the event loop.
- `exec_q_core_application(q_core_application)`
  - Purpose: Start the event loop of a `QCoreApplication`.
  - Returns: the integer exit code returned by the event loop.
- `exec_q_event_loop(q_event_loop)`
  - Purpose: Run a `QEventLoop` with the correct cross-binding call style.
  - Returns: the integer exit code returned by the event loop.
- `execute(q_application)`
  - Purpose: Alias for `exec_qapplication()` for codebases already using that name.
  - Returns: the integer exit code returned by the event loop.
- `get_or_create_q_application(argv=None)`
  - Purpose: Return the existing `QApplication` instance, or create one if none exists yet.
  - Returns: a `QApplication` instance.
- `get_or_create_q_core_application(argv=None)`
  - Purpose: Return the existing Qt application, or create a `QCoreApplication` using `argv`. The default is `sys.argv`.
  - Returns: a `QCoreApplication` instance.
- `get_buffer(qimage)`
  - Purpose: Return a Python buffer-compatible view of the pixel memory of a `QImage`, handling PyQt/PySide differences.
  - Returns: a binding-specific buffer object suitable for zero-copy access.
- `qimage_get_buffer(qimage)`
  - Purpose: Same as `get_buffer()`; provided as the explicit `QImage`-named form.
  - Returns: a binding-specific buffer object suitable for zero-copy access.
- `get_primary_screen_geometry()`
  - Purpose: Read the geometry of the primary screen using the correct API for old and new Qt bindings.
  - Returns: a Qt rectangle object describing the primary screen bounds.
- `get_primary_screen_size()`
  - Purpose: Get the primary screen width and height as plain Python values.
  - Returns: a `(width, height)` tuple of integers.
- `grab_primary_screen_pixmap()`
  - Purpose: Capture the full primary screen into a pixmap using the correct API for the active binding.
  - Returns: a `QPixmap` containing the screen capture.

Example using `QImage` buffer access:

```python
from pyqtcompat import QImage, Format_RGB32, get_buffer

image = QImage(64, 64, Format_RGB32)
buffer_object = get_buffer(image)
print(type(buffer_object))
```

Example using screen-grab helpers:

```python
from pyqtcompat import get_or_create_q_application, get_primary_screen_size, grab_primary_screen_pixmap

application = get_or_create_q_application()
width, height = get_primary_screen_size()
pixmap = grab_primary_screen_pixmap()
print(width, height, pixmap.width(), pixmap.height())
```

## Contributing

Contributions are welcome! Please submit pull requests or open issues on the GitHub repository.

## License

This project is licensed under the [MIT License](LICENSE).

The Qt binding detection is based on code from [pyqtgraph](https://github.com/pyqtgraph/pyqtgraph) (also MIT licensed).
