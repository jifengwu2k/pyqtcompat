# Copyright (c) 2026 Jifeng Wu
# Licensed under the MIT License. See LICENSE file in the project root for full license information.
import sys
from enum import Enum
from typing import List, Optional, Tuple

__all__ = [
    "QtBindings",
    "QT_BINDING",
    "IS_PYQT",
    "IS_PYSIDE",
    "IS_QT6",
    "QtCore",
    "QtGui",
    "QtSignal",
    "Slot",
    "QTimer",
    "QObject",
    "QUrl",
    "QByteArray",
    "QBuffer",
    "QCoreApplication",
    "QEventLoop",
    "QWebChannel",
    "QWebEngineView",
    "QWebEngineDownloadRequest",
    "QWebEngineHttpRequest",
    "QWebEngineNewWindowRequest",
    "QWebEnginePage",
    "QWebEngineProfile",
    "QWebEngineScript",
    "WEB_ACTION_BACK",
    "WEB_ACTION_FORWARD",
    "WEB_ACTION_RELOAD",
    "WEB_ACTION_RELOAD_AND_BYPASS_CACHE",
    "WEB_ACTION_STOP",
    "WEB_ACTION_CUT",
    "WEB_ACTION_COPY",
    "WEB_ACTION_PASTE",
    "WEB_ACTION_PASTE_AND_MATCH_STYLE",
    "WEB_ACTION_UNDO",
    "WEB_ACTION_REDO",
    "WEB_ACTION_SELECT_ALL",
    "WEB_ACTION_UNSELECT",
    "WEB_ACTION_VIEW_SOURCE",
    "SAVE_PAGE_FORMAT_SINGLE_HTML",
    "SAVE_PAGE_FORMAT_MIME_HTML",
    "SAVE_PAGE_FORMAT_COMPLETE_HTML",
    "INJECTION_POINT_DOCUMENT_CREATION",
    "INJECTION_POINT_DOCUMENT_READY",
    "INJECTION_POINT_DEFERRED",
    "QAudioFormat",
    "QAudioSource",
    "QAudioSink",
    "QImage",
    "QPixmap",
    "QColor",
    "QPainter",
    "QPen",
    "QScreen",
    "QAbstractSlider",
    "QApplication",
    "QCheckBox",
    "QComboBox",
    "QDesktopServices",
    "QDesktopWidget",
    "QFileDialog",
    "QFrame",
    "QGroupBox",
    "QHBoxLayout",
    "QLabel",
    "QLineEdit",
    "QMainWindow",
    "QMessageBox",
    "QPushButton",
    "QScrollArea",
    "QSizePolicy",
    "QSlider",
    "QVBoxLayout",
    "QWidget",
    "QTextEdit",
    "QRect",
    "QRegion",
    "Format_RGB32",
    "Format_ARGB32",
    "Format_RGB888",
    "QT_KEEP_ASPECT_RATIO",
    "QT_SMOOTH_TRANSFORMATION",
    "QT_ALIGN_CENTER",
    "QT_HORIZONTAL",
    "QT_SCROLLBAR_ALWAYS_OFF",
    "QT_SCROLLBAR_AS_NEEDED",
    "QSIZEPOLICY_EXPANDING",
    "QT_FRAMELESS_WINDOW_HINT",
    "QT_WINDOW_STAYS_ON_TOP_HINT",
    "QT_WA_TRANSLUCENT_BACKGROUND",
    "QT_CROSS_CURSOR",
    "QT_LEFT_BUTTON",
    "QT_KEY_ESCAPE",
    "SLIDER_SINGLE_STEP_ADD",
    "SLIDER_SINGLE_STEP_SUB",
    "SLIDER_PAGE_STEP_ADD",
    "SLIDER_PAGE_STEP_SUB",
    "SLIDER_MOVE",
    "QT_AUDIO_STOPPED",
    "QT_AUDIO_IDLE",
    "QT_AUDIO_NO_ERROR",
    "QT_AUDIO_UNDERRUN",
    "QT_READ_ONLY",
    "QT_WRITE_ONLY",
    "default_audio_input",
    "default_audio_output",
    "exec_qapplication",
    "exec_q_core_application",
    "exec_q_event_loop",
    "execute",
    "get_or_create_q_application",
    "get_or_create_q_core_application",
    "get_buffer",
    "qimage_get_buffer",
    "get_primary_screen_geometry",
    "get_primary_screen_size",
    "grab_primary_screen_pixmap",
]


class QtBindings(Enum):
    PyQt6 = 'PyQt6'
    PySide6 = 'PySide6'
    PyQt5 = 'PyQt5'
    PySide2 = 'PySide2'
    PyQt4 = 'PyQt4'
    PySide = 'PySide'


def detect_qt_binding():
    # type: () -> Optional[QtBindings]

    # Check if any Qt binding is already imported
    for enum_member in QtBindings:
        if enum_member.value in sys.modules:
            return enum_member

    # Try importing if none found
    for enum_member in QtBindings:
        try:
            __import__(enum_member.value)
            return enum_member
        except ImportError:
            pass

    return None


SUPPORTED_QT_BINDINGS_MESSAGE = (
    "We require one of PyQt6, PySide6, PyQt5, PySide2, PyQt4, or PySide. "
    "None of these packages were detected in your Python environment."
)

QT_BINDING = detect_qt_binding()
if QT_BINDING is None:
    raise ImportError(SUPPORTED_QT_BINDINGS_MESSAGE)

qt_binding = QT_BINDING
detected_qt_binding = QT_BINDING

IS_PYQT = False
IS_PYSIDE = False
IS_QT6 = False

QtCore = None
QtGui = None
QtMultimedia = None
QtWidgets = None

Qt = None
Signal = None
pyqtSignal = None
QtSignal = None
Slot = None
QTimer = None
QObject = None
QUrl = None

QWebChannel = None
QWebEngineView = None

QWebEngineDownloadRequest = None
QWebEngineHttpRequest = None
QWebEngineNewWindowRequest = None
QWebEnginePage = None
QWebEngineProfile = None
QWebEngineScript = None

QImage = None
QPixmap = None
QColor = None
QPainter = None
QPen = None
QScreen = None

QAbstractSlider = None
QApplication = None
QCheckBox = None
QComboBox = None
QDesktopServices = None
QDesktopWidget = None
QFileDialog = None
QFrame = None
QGroupBox = None
QHBoxLayout = None
QLabel = None
QLineEdit = None
QMainWindow = None
QMessageBox = None
QPushButton = None
QScrollArea = None
QSizePolicy = None
QSlider = None
QVBoxLayout = None
QWidget = None
QTextEdit = None
QRect = None
QRegion = None

QIMAGE_FORMAT_RGB32 = None
QIMAGE_FORMAT_ARGB32 = None
QIMAGE_FORMAT_RGB888 = None
Format_RGB32 = None
Format_ARGB32 = None
Format_RGB888 = None

QT_KEEP_ASPECT_RATIO = None
QT_SMOOTH_TRANSFORMATION = None
QT_ALIGN_CENTER = None
QT_HORIZONTAL = None
QT_SCROLLBAR_ALWAYS_OFF = None
QT_SCROLLBAR_AS_NEEDED = None
QSIZEPOLICY_EXPANDING = None

QT_FRAMELESS_WINDOW_HINT = None
QT_WINDOW_STAYS_ON_TOP_HINT = None
QT_WA_TRANSLUCENT_BACKGROUND = None
QT_CROSS_CURSOR = None
QT_LEFT_BUTTON = None
QT_KEY_ESCAPE = None

SLIDER_SINGLE_STEP_ADD = None
SLIDER_SINGLE_STEP_SUB = None
SLIDER_PAGE_STEP_ADD = None
SLIDER_PAGE_STEP_SUB = None
SLIDER_MOVE = None

QByteArray = None
QBuffer = None
QCoreApplication = None
QEventLoop = None

QAudioFormat = None
QAudioSource = None
QAudioSink = None

QT_AUDIO_STOPPED = None
QT_AUDIO_IDLE = None
QT_AUDIO_NO_ERROR = None
QT_AUDIO_UNDERRUN = None
QT_READ_ONLY = None
QT_WRITE_ONLY = None

default_audio_input = None
default_audio_output = None

if QT_BINDING == QtBindings.PyQt6:
    import PyQt6.QtCore as QtCore
    import PyQt6.QtGui as QtGui
    import PyQt6.QtMultimedia as QtMultimedia
    import PyQt6.QtWidgets as QtWidgets
    from PyQt6.QtCore import Qt, QRect, QTimer, pyqtSignal, QObject, QUrl, pyqtSlot
    from PyQt6.QtGui import QImage, QPixmap, QColor, QPainter, QPen, QRegion, QScreen
    from PyQt6.QtWebChannel import QWebChannel
    from PyQt6.QtWebEngineWidgets import QWebEngineView
    from PyQt6.QtWebEngineCore import (
        QWebEngineDownloadRequest,
        QWebEngineHttpRequest,
        QWebEngineNewWindowRequest,
        QWebEnginePage,
        QWebEngineProfile,
        QWebEngineScript,
    )
    from PyQt6.QtWidgets import (
        QAbstractSlider,
        QApplication,
        QCheckBox,
        QComboBox,
        QFileDialog,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QMainWindow,
        QMessageBox,
        QPushButton,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    Signal = pyqtSignal
    QtSignal = pyqtSignal
    Slot = pyqtSlot
    del pyqtSlot
    IS_PYQT = True
    IS_QT6 = True

    QIMAGE_FORMAT_RGB32 = QImage.Format.Format_RGB32
    QIMAGE_FORMAT_ARGB32 = QImage.Format.Format_ARGB32
    QIMAGE_FORMAT_RGB888 = QImage.Format.Format_RGB888
    Format_RGB32 = QIMAGE_FORMAT_RGB32
    Format_ARGB32 = QIMAGE_FORMAT_ARGB32
    Format_RGB888 = QIMAGE_FORMAT_RGB888

    QT_KEEP_ASPECT_RATIO = Qt.AspectRatioMode.KeepAspectRatio
    QT_SMOOTH_TRANSFORMATION = Qt.TransformationMode.SmoothTransformation
    QT_ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    QT_HORIZONTAL = Qt.Orientation.Horizontal
    QT_SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    QT_SCROLLBAR_AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded
    QSIZEPOLICY_EXPANDING = QSizePolicy.Policy.Expanding

    QT_FRAMELESS_WINDOW_HINT = Qt.WindowType.FramelessWindowHint
    QT_WINDOW_STAYS_ON_TOP_HINT = Qt.WindowType.WindowStaysOnTopHint
    QT_WA_TRANSLUCENT_BACKGROUND = Qt.WidgetAttribute.WA_TranslucentBackground
    QT_CROSS_CURSOR = Qt.CursorShape.CrossCursor
    QT_LEFT_BUTTON = Qt.MouseButton.LeftButton
    QT_KEY_ESCAPE = Qt.Key.Key_Escape

    SLIDER_SINGLE_STEP_ADD = QAbstractSlider.SliderAction.SliderSingleStepAdd.value
    SLIDER_SINGLE_STEP_SUB = QAbstractSlider.SliderAction.SliderSingleStepSub.value
    SLIDER_PAGE_STEP_ADD = QAbstractSlider.SliderAction.SliderPageStepAdd.value
    SLIDER_PAGE_STEP_SUB = QAbstractSlider.SliderAction.SliderPageStepSub.value
    SLIDER_MOVE = QAbstractSlider.SliderAction.SliderMove.value

    QByteArray = QtCore.QByteArray
    QBuffer = QtCore.QBuffer
    QCoreApplication = QtCore.QCoreApplication
    QEventLoop = QtCore.QEventLoop
    QAudioFormat = QtMultimedia.QAudioFormat
    QAudioSource = QtMultimedia.QAudioSource
    QAudioSink = QtMultimedia.QAudioSink
    default_audio_input = QtMultimedia.QMediaDevices.defaultAudioInput
    default_audio_output = QtMultimedia.QMediaDevices.defaultAudioOutput
    QT_AUDIO_STOPPED = QtMultimedia.QAudio.State.StoppedState
    QT_AUDIO_IDLE = QtMultimedia.QAudio.State.IdleState
    QT_AUDIO_NO_ERROR = QtMultimedia.QAudio.Error.NoError
    QT_AUDIO_UNDERRUN = QtMultimedia.QAudio.Error.UnderrunError
    QT_READ_ONLY = QtCore.QIODevice.OpenModeFlag.ReadOnly
    QT_WRITE_ONLY = QtCore.QIODevice.OpenModeFlag.WriteOnly
elif QT_BINDING == QtBindings.PySide6:
    import PySide6.QtCore as QtCore
    import PySide6.QtGui as QtGui
    import PySide6.QtMultimedia as QtMultimedia
    import PySide6.QtWidgets as QtWidgets
    from PySide6.QtCore import Qt, QRect, QTimer, Signal, Slot, QObject, QUrl
    from PySide6.QtGui import QImage, QPixmap, QColor, QPainter, QPen, QRegion, QScreen
    from PySide6.QtWebChannel import QWebChannel
    from PySide6.QtWebEngineWidgets import QWebEngineView
    from PySide6.QtWebEngineCore import (
        QWebEngineDownloadRequest,
        QWebEngineHttpRequest,
        QWebEngineNewWindowRequest,
        QWebEnginePage,
        QWebEngineProfile,
        QWebEngineScript,
    )
    from PySide6.QtWidgets import (
        QAbstractSlider,
        QApplication,
        QCheckBox,
        QComboBox,
        QFileDialog,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QMainWindow,
        QMessageBox,
        QPushButton,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    pyqtSignal = Signal
    QtSignal = Signal
    IS_PYSIDE = True
    IS_QT6 = True

    QIMAGE_FORMAT_RGB32 = QImage.Format.Format_RGB32
    QIMAGE_FORMAT_ARGB32 = QImage.Format.Format_ARGB32
    QIMAGE_FORMAT_RGB888 = QImage.Format.Format_RGB888
    Format_RGB32 = QIMAGE_FORMAT_RGB32
    Format_ARGB32 = QIMAGE_FORMAT_ARGB32
    Format_RGB888 = QIMAGE_FORMAT_RGB888

    QT_KEEP_ASPECT_RATIO = Qt.AspectRatioMode.KeepAspectRatio
    QT_SMOOTH_TRANSFORMATION = Qt.TransformationMode.SmoothTransformation
    QT_ALIGN_CENTER = Qt.AlignmentFlag.AlignCenter
    QT_HORIZONTAL = Qt.Orientation.Horizontal
    QT_SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    QT_SCROLLBAR_AS_NEEDED = Qt.ScrollBarPolicy.ScrollBarAsNeeded
    QSIZEPOLICY_EXPANDING = QSizePolicy.Policy.Expanding

    QT_FRAMELESS_WINDOW_HINT = Qt.WindowType.FramelessWindowHint
    QT_WINDOW_STAYS_ON_TOP_HINT = Qt.WindowType.WindowStaysOnTopHint
    QT_WA_TRANSLUCENT_BACKGROUND = Qt.WidgetAttribute.WA_TranslucentBackground
    QT_CROSS_CURSOR = Qt.CursorShape.CrossCursor
    QT_LEFT_BUTTON = Qt.MouseButton.LeftButton
    QT_KEY_ESCAPE = Qt.Key.Key_Escape

    SLIDER_SINGLE_STEP_ADD = QAbstractSlider.SliderAction.SliderSingleStepAdd.value
    SLIDER_SINGLE_STEP_SUB = QAbstractSlider.SliderAction.SliderSingleStepSub.value
    SLIDER_PAGE_STEP_ADD = QAbstractSlider.SliderAction.SliderPageStepAdd.value
    SLIDER_PAGE_STEP_SUB = QAbstractSlider.SliderAction.SliderPageStepSub.value
    SLIDER_MOVE = QAbstractSlider.SliderAction.SliderMove.value

    QByteArray = QtCore.QByteArray
    QBuffer = QtCore.QBuffer
    QCoreApplication = QtCore.QCoreApplication
    QEventLoop = QtCore.QEventLoop
    QAudioFormat = QtMultimedia.QAudioFormat
    QAudioSource = QtMultimedia.QAudioSource
    QAudioSink = QtMultimedia.QAudioSink
    default_audio_input = QtMultimedia.QMediaDevices.defaultAudioInput
    default_audio_output = QtMultimedia.QMediaDevices.defaultAudioOutput
    QT_AUDIO_STOPPED = QtMultimedia.QAudio.State.StoppedState
    QT_AUDIO_IDLE = QtMultimedia.QAudio.State.IdleState
    QT_AUDIO_NO_ERROR = QtMultimedia.QAudio.Error.NoError
    QT_AUDIO_UNDERRUN = QtMultimedia.QAudio.Error.UnderrunError
    QT_READ_ONLY = QtCore.QIODevice.OpenModeFlag.ReadOnly
    QT_WRITE_ONLY = QtCore.QIODevice.OpenModeFlag.WriteOnly
elif QT_BINDING == QtBindings.PyQt5:
    import PyQt5.QtCore as QtCore
    import PyQt5.QtGui as QtGui
    import PyQt5.QtMultimedia as QtMultimedia
    import PyQt5.QtWidgets as QtWidgets
    from PyQt5.QtCore import Qt, QRect, QTimer, pyqtSignal, QObject, QUrl, pyqtSlot
    from PyQt5.QtGui import QImage, QPixmap, QColor, QPainter, QPen, QRegion, QScreen
    from PyQt5.QtWebChannel import QWebChannel
    from PyQt5.QtWebEngineWidgets import QWebEngineView
    from PyQt5.QtWebEngineCore import (
        QWebEngineDownloadRequest,
        QWebEngineHttpRequest,
        QWebEngineNewWindowRequest,
        QWebEnginePage,
        QWebEngineProfile,
        QWebEngineScript,
    )
    from PyQt5.QtWidgets import (
        QAbstractSlider,
        QApplication,
        QCheckBox,
        QComboBox,
        QFileDialog,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QMainWindow,
        QMessageBox,
        QPushButton,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    Signal = pyqtSignal
    QtSignal = pyqtSignal
    Slot = pyqtSlot
    del pyqtSlot
    IS_PYQT = True

    QIMAGE_FORMAT_RGB32 = QImage.Format_RGB32
    QIMAGE_FORMAT_ARGB32 = QImage.Format_ARGB32
    QIMAGE_FORMAT_RGB888 = QImage.Format_RGB888
    Format_RGB32 = QIMAGE_FORMAT_RGB32
    Format_ARGB32 = QIMAGE_FORMAT_ARGB32
    Format_RGB888 = QIMAGE_FORMAT_RGB888

    QT_KEEP_ASPECT_RATIO = Qt.KeepAspectRatio
    QT_SMOOTH_TRANSFORMATION = Qt.SmoothTransformation
    QT_ALIGN_CENTER = Qt.AlignCenter
    QT_HORIZONTAL = Qt.Horizontal
    QT_SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarAlwaysOff
    QT_SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    QSIZEPOLICY_EXPANDING = QSizePolicy.Expanding

    QT_FRAMELESS_WINDOW_HINT = Qt.FramelessWindowHint
    QT_WINDOW_STAYS_ON_TOP_HINT = Qt.WindowStaysOnTopHint
    QT_WA_TRANSLUCENT_BACKGROUND = Qt.WA_TranslucentBackground
    QT_CROSS_CURSOR = Qt.CrossCursor
    QT_LEFT_BUTTON = Qt.LeftButton
    QT_KEY_ESCAPE = Qt.Key_Escape

    SLIDER_SINGLE_STEP_ADD = int(QAbstractSlider.SliderAction.SliderSingleStepAdd)
    SLIDER_SINGLE_STEP_SUB = int(QAbstractSlider.SliderAction.SliderSingleStepSub)
    SLIDER_PAGE_STEP_ADD = int(QAbstractSlider.SliderAction.SliderPageStepAdd)
    SLIDER_PAGE_STEP_SUB = int(QAbstractSlider.SliderAction.SliderPageStepSub)
    SLIDER_MOVE = int(QAbstractSlider.SliderAction.SliderMove)

    QByteArray = QtCore.QByteArray
    QBuffer = QtCore.QBuffer
    QCoreApplication = QtCore.QCoreApplication
    QEventLoop = QtCore.QEventLoop
    QAudioFormat = QtMultimedia.QAudioFormat
    QAudioSource = QtMultimedia.QAudioInput
    QAudioSink = QtMultimedia.QAudioOutput
    default_audio_input = QtMultimedia.QAudioDeviceInfo.defaultInputDevice
    default_audio_output = QtMultimedia.QAudioDeviceInfo.defaultOutputDevice
    QT_AUDIO_STOPPED = QtMultimedia.QAudio.StoppedState
    QT_AUDIO_IDLE = QtMultimedia.QAudio.IdleState
    QT_AUDIO_NO_ERROR = QtMultimedia.QAudio.NoError
    QT_AUDIO_UNDERRUN = QtMultimedia.QAudio.UnderrunError
    QT_READ_ONLY = QtCore.QIODevice.ReadOnly
    QT_WRITE_ONLY = QtCore.QIODevice.WriteOnly
elif QT_BINDING == QtBindings.PySide2:
    import PySide2.QtCore as QtCore
    import PySide2.QtGui as QtGui
    import PySide2.QtMultimedia as QtMultimedia
    import PySide2.QtWidgets as QtWidgets
    from PySide2.QtCore import Qt, QRect, QTimer, Signal, Slot, QObject, QUrl
    from PySide2.QtGui import QImage, QPixmap, QColor, QPainter, QPen, QRegion, QScreen
    from PySide2.QtWebChannel import QWebChannel
    from PySide2.QtWebEngineWidgets import QWebEngineView
    from PySide2.QtWebEngineCore import (
        QWebEngineDownloadRequest,
        QWebEngineHttpRequest,
        QWebEngineNewWindowRequest,
        QWebEnginePage,
        QWebEngineProfile,
        QWebEngineScript,
    )
    from PySide2.QtWidgets import (
        QAbstractSlider,
        QApplication,
        QCheckBox,
        QComboBox,
        QFileDialog,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QLabel,
        QLineEdit,
        QMainWindow,
        QMessageBox,
        QPushButton,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    pyqtSignal = Signal
    QtSignal = Signal
    IS_PYSIDE = True

    QIMAGE_FORMAT_RGB32 = QImage.Format_RGB32
    QIMAGE_FORMAT_ARGB32 = QImage.Format_ARGB32
    QIMAGE_FORMAT_RGB888 = QImage.Format_RGB888
    Format_RGB32 = QIMAGE_FORMAT_RGB32
    Format_ARGB32 = QIMAGE_FORMAT_ARGB32
    Format_RGB888 = QIMAGE_FORMAT_RGB888

    QT_KEEP_ASPECT_RATIO = Qt.KeepAspectRatio
    QT_SMOOTH_TRANSFORMATION = Qt.SmoothTransformation
    QT_ALIGN_CENTER = Qt.AlignCenter
    QT_HORIZONTAL = Qt.Horizontal
    QT_SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarAlwaysOff
    QT_SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    QSIZEPOLICY_EXPANDING = QSizePolicy.Expanding

    QT_FRAMELESS_WINDOW_HINT = Qt.FramelessWindowHint
    QT_WINDOW_STAYS_ON_TOP_HINT = Qt.WindowStaysOnTopHint
    QT_WA_TRANSLUCENT_BACKGROUND = Qt.WA_TranslucentBackground
    QT_CROSS_CURSOR = Qt.CrossCursor
    QT_LEFT_BUTTON = Qt.LeftButton
    QT_KEY_ESCAPE = Qt.Key_Escape

    SLIDER_SINGLE_STEP_ADD = int(QAbstractSlider.SliderAction.SliderSingleStepAdd)
    SLIDER_SINGLE_STEP_SUB = int(QAbstractSlider.SliderAction.SliderSingleStepSub)
    SLIDER_PAGE_STEP_ADD = int(QAbstractSlider.SliderAction.SliderPageStepAdd)
    SLIDER_PAGE_STEP_SUB = int(QAbstractSlider.SliderAction.SliderPageStepSub)
    SLIDER_MOVE = int(QAbstractSlider.SliderAction.SliderMove)

    QByteArray = QtCore.QByteArray
    QBuffer = QtCore.QBuffer
    QCoreApplication = QtCore.QCoreApplication
    QEventLoop = QtCore.QEventLoop
    QAudioFormat = QtMultimedia.QAudioFormat
    QAudioSource = QtMultimedia.QAudioInput
    QAudioSink = QtMultimedia.QAudioOutput
    default_audio_input = QtMultimedia.QAudioDeviceInfo.defaultInputDevice
    default_audio_output = QtMultimedia.QAudioDeviceInfo.defaultOutputDevice
    QT_AUDIO_STOPPED = QtMultimedia.QAudio.StoppedState
    QT_AUDIO_IDLE = QtMultimedia.QAudio.IdleState
    QT_AUDIO_NO_ERROR = QtMultimedia.QAudio.NoError
    QT_AUDIO_UNDERRUN = QtMultimedia.QAudio.UnderrunError
    QT_READ_ONLY = QtCore.QIODevice.ReadOnly
    QT_WRITE_ONLY = QtCore.QIODevice.WriteOnly
elif QT_BINDING == QtBindings.PyQt4:
    # Qt WebChannel and Qt WebEngine do not exist on Qt 4, so QWebChannel,
    # QWebEngineView, and the QtWebEngineCore classes remain None for this
    # binding.
    import PyQt4.QtCore as QtCore
    import PyQt4.QtGui as QtGui
    import PyQt4.QtMultimedia as QtMultimedia
    from PyQt4.QtCore import Qt, QRect, QTimer, pyqtSignal, QObject, QUrl, pyqtSlot
    from PyQt4.QtGui import (
        QAbstractSlider,
        QApplication,
        QCheckBox,
        QColor,
        QComboBox,
        QDesktopServices,
        QDesktopWidget,
        QFileDialog,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QImage,
        QLabel,
        QLineEdit,
        QMainWindow,
        QMessageBox,
        QPainter,
        QPen,
        QPixmap,
        QPushButton,
        QRegion,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    QtWidgets = QtGui
    Signal = pyqtSignal
    QtSignal = pyqtSignal
    Slot = pyqtSlot
    del pyqtSlot
    IS_PYQT = True

    QIMAGE_FORMAT_RGB32 = QImage.Format_RGB32
    QIMAGE_FORMAT_ARGB32 = QImage.Format_ARGB32
    QIMAGE_FORMAT_RGB888 = QImage.Format_RGB888
    Format_RGB32 = QIMAGE_FORMAT_RGB32
    Format_ARGB32 = QIMAGE_FORMAT_ARGB32
    Format_RGB888 = QIMAGE_FORMAT_RGB888

    QT_KEEP_ASPECT_RATIO = Qt.KeepAspectRatio
    QT_SMOOTH_TRANSFORMATION = Qt.SmoothTransformation
    QT_ALIGN_CENTER = Qt.AlignCenter
    QT_HORIZONTAL = Qt.Horizontal
    QT_SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarAlwaysOff
    QT_SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    QSIZEPOLICY_EXPANDING = QSizePolicy.Expanding

    QT_FRAMELESS_WINDOW_HINT = Qt.FramelessWindowHint
    QT_WINDOW_STAYS_ON_TOP_HINT = Qt.WindowStaysOnTopHint
    QT_WA_TRANSLUCENT_BACKGROUND = Qt.WA_TranslucentBackground
    QT_CROSS_CURSOR = Qt.CrossCursor
    QT_LEFT_BUTTON = Qt.LeftButton
    QT_KEY_ESCAPE = Qt.Key_Escape

    SLIDER_SINGLE_STEP_ADD = QAbstractSlider.SliderSingleStepAdd
    SLIDER_SINGLE_STEP_SUB = QAbstractSlider.SliderSingleStepSub
    SLIDER_PAGE_STEP_ADD = QAbstractSlider.SliderPageStepAdd
    SLIDER_PAGE_STEP_SUB = QAbstractSlider.SliderPageStepSub
    SLIDER_MOVE = QAbstractSlider.SliderMove

    QByteArray = QtCore.QByteArray
    QBuffer = QtCore.QBuffer
    QCoreApplication = QtCore.QCoreApplication
    QEventLoop = QtCore.QEventLoop
    QAudioFormat = QtMultimedia.QAudioFormat
    QAudioSource = QtMultimedia.QAudioInput
    QAudioSink = QtMultimedia.QAudioOutput
    default_audio_input = QtMultimedia.QAudioDeviceInfo.defaultInputDevice
    default_audio_output = QtMultimedia.QAudioDeviceInfo.defaultOutputDevice
    QT_AUDIO_STOPPED = QtMultimedia.QAudio.StoppedState
    QT_AUDIO_IDLE = QtMultimedia.QAudio.IdleState
    QT_AUDIO_NO_ERROR = QtMultimedia.QAudio.NoError
    QT_AUDIO_UNDERRUN = QtMultimedia.QAudio.UnderrunError
    QT_READ_ONLY = QtCore.QIODevice.ReadOnly
    QT_WRITE_ONLY = QtCore.QIODevice.WriteOnly
elif QT_BINDING == QtBindings.PySide:
    # Qt WebChannel and Qt WebEngine do not exist on Qt 4, so QWebChannel,
    # QWebEngineView, and the QtWebEngineCore classes remain None for this
    # binding.
    import PySide.QtCore as QtCore
    import PySide.QtGui as QtGui
    import PySide.QtMultimedia as QtMultimedia
    from PySide.QtCore import Qt, QRect, QTimer, Signal, Slot, QObject, QUrl
    from PySide.QtGui import (
        QAbstractSlider,
        QApplication,
        QCheckBox,
        QColor,
        QComboBox,
        QDesktopServices,
        QDesktopWidget,
        QFileDialog,
        QFrame,
        QGroupBox,
        QHBoxLayout,
        QImage,
        QLabel,
        QLineEdit,
        QMainWindow,
        QMessageBox,
        QPainter,
        QPen,
        QPixmap,
        QPushButton,
        QRegion,
        QScrollArea,
        QSizePolicy,
        QSlider,
        QTextEdit,
        QVBoxLayout,
        QWidget,
    )

    QtWidgets = QtGui
    pyqtSignal = Signal
    QtSignal = Signal
    IS_PYSIDE = True

    QIMAGE_FORMAT_RGB32 = QImage.Format_RGB32
    QIMAGE_FORMAT_ARGB32 = QImage.Format_ARGB32
    QIMAGE_FORMAT_RGB888 = QImage.Format_RGB888
    Format_RGB32 = QIMAGE_FORMAT_RGB32
    Format_ARGB32 = QIMAGE_FORMAT_ARGB32
    Format_RGB888 = QIMAGE_FORMAT_RGB888

    QT_KEEP_ASPECT_RATIO = Qt.KeepAspectRatio
    QT_SMOOTH_TRANSFORMATION = Qt.SmoothTransformation
    QT_ALIGN_CENTER = Qt.AlignCenter
    QT_HORIZONTAL = Qt.Horizontal
    QT_SCROLLBAR_ALWAYS_OFF = Qt.ScrollBarAlwaysOff
    QT_SCROLLBAR_AS_NEEDED = Qt.ScrollBarAsNeeded
    QSIZEPOLICY_EXPANDING = QSizePolicy.Expanding

    QT_FRAMELESS_WINDOW_HINT = Qt.FramelessWindowHint
    QT_WINDOW_STAYS_ON_TOP_HINT = Qt.WindowStaysOnTopHint
    QT_WA_TRANSLUCENT_BACKGROUND = Qt.WA_TranslucentBackground
    QT_CROSS_CURSOR = Qt.CrossCursor
    QT_LEFT_BUTTON = Qt.LeftButton
    QT_KEY_ESCAPE = Qt.Key_Escape

    SLIDER_SINGLE_STEP_ADD = int(QAbstractSlider.SliderAction.SliderSingleStepAdd)
    SLIDER_SINGLE_STEP_SUB = int(QAbstractSlider.SliderAction.SliderSingleStepSub)
    SLIDER_PAGE_STEP_ADD = int(QAbstractSlider.SliderAction.SliderPageStepAdd)
    SLIDER_PAGE_STEP_SUB = int(QAbstractSlider.SliderAction.SliderPageStepSub)
    SLIDER_MOVE = int(QAbstractSlider.SliderAction.SliderMove)

    QByteArray = QtCore.QByteArray
    QBuffer = QtCore.QBuffer
    QCoreApplication = QtCore.QCoreApplication
    QEventLoop = QtCore.QEventLoop
    QAudioFormat = QtMultimedia.QAudioFormat
    QAudioSource = QtMultimedia.QAudioInput
    QAudioSink = QtMultimedia.QAudioOutput
    default_audio_input = QtMultimedia.QAudioDeviceInfo.defaultInputDevice
    default_audio_output = QtMultimedia.QAudioDeviceInfo.defaultOutputDevice
    QT_AUDIO_STOPPED = QtMultimedia.QAudio.StoppedState
    QT_AUDIO_IDLE = QtMultimedia.QAudio.IdleState
    QT_AUDIO_NO_ERROR = QtMultimedia.QAudio.NoError
    QT_AUDIO_UNDERRUN = QtMultimedia.QAudio.UnderrunError
    QT_READ_ONLY = QtCore.QIODevice.ReadOnly
    QT_WRITE_ONLY = QtCore.QIODevice.WriteOnly
else:
    raise ImportError(SUPPORTED_QT_BINDINGS_MESSAGE)


def _resolve_qt_enum(container, enum_name, value_name):
    # type: (object, str, str) -> object
    """Return a Qt enum value via its Qt 6 scoped name or Qt 5 flat name."""
    if container is None:
        return None
    enum_type = getattr(container, enum_name, None)
    if enum_type is not None:
        value = getattr(enum_type, value_name, None)
        if value is not None:
            return value
    return getattr(container, value_name, None)


# Qt WebEngine enum values normalized across the Qt 6 scoped and Qt 5 flat
# layouts (None where Qt WebEngine does not exist, i.e. Qt 4).
WEB_ACTION_BACK = _resolve_qt_enum(QWebEnginePage, "WebAction", "Back")
WEB_ACTION_FORWARD = _resolve_qt_enum(QWebEnginePage, "WebAction", "Forward")
WEB_ACTION_RELOAD = _resolve_qt_enum(QWebEnginePage, "WebAction", "Reload")
WEB_ACTION_RELOAD_AND_BYPASS_CACHE = _resolve_qt_enum(
    QWebEnginePage, "WebAction", "ReloadAndBypassCache"
)
WEB_ACTION_STOP = _resolve_qt_enum(QWebEnginePage, "WebAction", "Stop")
WEB_ACTION_CUT = _resolve_qt_enum(QWebEnginePage, "WebAction", "Cut")
WEB_ACTION_COPY = _resolve_qt_enum(QWebEnginePage, "WebAction", "Copy")
WEB_ACTION_PASTE = _resolve_qt_enum(QWebEnginePage, "WebAction", "Paste")
WEB_ACTION_PASTE_AND_MATCH_STYLE = _resolve_qt_enum(
    QWebEnginePage, "WebAction", "PasteAndMatchStyle"
)
WEB_ACTION_UNDO = _resolve_qt_enum(QWebEnginePage, "WebAction", "Undo")
WEB_ACTION_REDO = _resolve_qt_enum(QWebEnginePage, "WebAction", "Redo")
WEB_ACTION_SELECT_ALL = _resolve_qt_enum(QWebEnginePage, "WebAction", "SelectAll")
WEB_ACTION_UNSELECT = _resolve_qt_enum(QWebEnginePage, "WebAction", "Unselect")
WEB_ACTION_VIEW_SOURCE = _resolve_qt_enum(QWebEnginePage, "WebAction", "ViewSource")
SAVE_PAGE_FORMAT_SINGLE_HTML = _resolve_qt_enum(
    QWebEngineDownloadRequest, "SavePageFormat", "SingleHtmlSaveFormat"
)
SAVE_PAGE_FORMAT_MIME_HTML = _resolve_qt_enum(
    QWebEngineDownloadRequest, "SavePageFormat", "MimeHtmlSaveFormat"
)
SAVE_PAGE_FORMAT_COMPLETE_HTML = _resolve_qt_enum(
    QWebEngineDownloadRequest, "SavePageFormat", "CompleteHtmlSaveFormat"
)
INJECTION_POINT_DOCUMENT_CREATION = _resolve_qt_enum(
    QWebEngineScript, "InjectionPoint", "DocumentCreation"
)
INJECTION_POINT_DOCUMENT_READY = _resolve_qt_enum(
    QWebEngineScript, "InjectionPoint", "DocumentReady"
)
INJECTION_POINT_DEFERRED = _resolve_qt_enum(
    QWebEngineScript, "InjectionPoint", "Deferred"
)

del _resolve_qt_enum


del detect_qt_binding
del SUPPORTED_QT_BINDINGS_MESSAGE
del qt_binding
del detected_qt_binding
del QtMultimedia
del QtWidgets
del Qt
del Signal
del pyqtSignal
del QIMAGE_FORMAT_RGB32
del QIMAGE_FORMAT_ARGB32
del QIMAGE_FORMAT_RGB888


def exec_qapplication(app):
    # type: (QApplication) -> int
    if IS_QT6:
        return getattr(app, "exec")()
    return app.exec_()


def exec_q_core_application(q_core_application):
    # type: (QCoreApplication) -> int
    """Run the core application's event loop and return its exit code."""
    if IS_QT6:
        return getattr(q_core_application, "exec")()
    return q_core_application.exec_()


def exec_q_event_loop(q_event_loop):
    # type: (QEventLoop) -> int
    """Run the given Qt event loop and return its exit code."""
    if IS_QT6:
        return getattr(q_event_loop, "exec")()
    return q_event_loop.exec_()


def execute(q_application):
    # type: (QApplication) -> int
    return exec_qapplication(q_application)


def get_or_create_q_application(argv=None):
    # type: (Optional[List[str]]) -> QApplication
    q_application = QApplication.instance()
    if q_application is None:
        if argv is None:
            argv = sys.argv
        q_application = QApplication(argv)
    return q_application


def get_or_create_q_core_application(argv=None):
    # type: (Optional[List[str]]) -> QCoreApplication
    q_core_application = QCoreApplication.instance()
    if q_core_application is None:
        if argv is None:
            argv = sys.argv
        q_core_application = QCoreApplication(argv)
    return q_core_application


def qimage_get_buffer(qimage):
    """Return Qt's native buffer for the image data."""
    buffer_object = qimage.constBits()
    if IS_PYQT:
        if QT_BINDING == QtBindings.PyQt4:
            buffer_object.setsize(qimage.byteCount())
        else:
            buffer_object.setsize(qimage.sizeInBytes())
    return buffer_object


def get_buffer(qimage):
    return qimage_get_buffer(qimage)


def get_primary_screen_geometry():
    # type: () -> QRect
    get_or_create_q_application()
    if QDesktopWidget is not None:
        desktop_widget = QDesktopWidget()
        return desktop_widget.screenGeometry()
    primary_screen = QApplication.primaryScreen()
    return primary_screen.geometry()


def get_primary_screen_size():
    # type: () -> Tuple[int, int]
    geometry = get_primary_screen_geometry()
    return geometry.width(), geometry.height()


def grab_primary_screen_pixmap():
    # type: () -> QPixmap
    get_or_create_q_application()
    if QDesktopWidget is not None:
        desktop_widget = QDesktopWidget()
        geometry = desktop_widget.screenGeometry()
        return QPixmap.grabWindow(
            desktop_widget.winId(), 0, 0, geometry.width(), geometry.height()
        )
    primary_screen = QApplication.primaryScreen()
    geometry = primary_screen.geometry()
    return primary_screen.grabWindow(0, 0, 0, geometry.width(), geometry.height())
