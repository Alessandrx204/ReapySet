import atexit
import sys
import time

import ReapySet.init_macos_term as init_sh
from ReapySet.theme_manager import ThemeManager
from ReapySet.config import BuildConfig, LogicVariables

start_time: float | int = time.perf_counter()


def main() -> None:
    #import qdarktheme
    from PySide6.QtCore import QTimer
    from PySide6.QtGui import QIcon, Qt
    from PySide6.QtWidgets import QApplication, QMenuBar

    from ReapySet.config import MwConfig as Mwc
    from ReapySet.common.toml_handler import TomlHandler
    from ReapySet.logic_mainwindow import LogicMainWindow
    from ReapySet.common.core_logic.logging import logger

    TomlHandler.ensure_config_exists()
    TomlHandler.initialise_sandbox()

    app = QApplication(sys.argv)
    theme_manager = ThemeManager(app)
    print(QApplication.styleHints().colorScheme())

    app.setApplicationName("ReapySet")
    app.setApplicationVersion("beta: 5.0")
    app.setOrganizationName("Alessandrx")
    app.setStyle("Fusion" if sys.platform == "win32" else "")
    app.styleHints().setColorScheme(Qt.ColorScheme.Dark) if theme_manager.get_set_theme() == "dark" else None # ENFORCES MANDATORY DARK MODE
    """    if theme_manager.current_theme == "DISABLED":
            app.setPalette(
                qdarktheme.load_palette(
                    theme="dark",
                    custom_colors={
                        "primary": "#FCE3F0", # pink-ish
                        "background": "#202124",
                        "foreground": "#E8EAED",
    
                    },
                )
                )"""



    m_window: LogicMainWindow = LogicMainWindow(theme_manager)
    #qdarktheme.setup_theme()

    # Children added later also stay disabled until tool paths are ready.
    m_window.central_widget2.setEnabled(False)

    def on_environment_ready() -> None:
        LogicVariables.PythonVars.initialise_paths()
        m_window.central_widget2.setEnabled(True)
        logger.info("Tool paths initialised.")

    # Keep the process alive while the window opens; no blocking waits are used.
    shell_process = init_sh.init_macos_term_path(m_window, on_environment_ready)
    if shell_process is not None:
        app.aboutToQuit.connect(shell_process.kill)



    icon: QIcon = QIcon(str(Mwc.Images().icon_path))

    app.setWindowIcon(icon)
    m_window.setWindowIcon(icon)


    m_window.show()

    QTimer.singleShot(0, lambda: m_window.create_language_buttons(m_window.button_labels_dict,
                                                                  Mwc.LangBtnWidget.max_btn_x_row,
                                                                  m_window.main_layout))
    widget_flag = getattr(m_window.additions, 'trans_flag', None)

    if widget_flag is None: # or date.today() > date(2027,2,2)
        logger.error("Critical error. Closing the app.")
        TomlHandler.clear_sandbox()
        atexit.register(TomlHandler.clear_sandbox)
        sys.exit(1)

    if not BuildConfig.DEV_ALLOW_RUN_FROM_SOURCE:# disallow in production
        if not "__compiled__" in globals():
            logger.error(
                "Execution from source is restricted to development environments. "
                "Please use a compiled build of ReapySet."
            )
            TomlHandler.clear_sandbox()
            sys.exit(1)


    menubar: QMenuBar = m_window.menuBar()
    if menubar and menubar.isVisible() and not menubar.isNativeMenuBar():
        menubar_height: int = menubar.height()
        m_window.setMaximumHeight(m_window.height() + menubar_height)
        m_window.resize(m_window.width(), m_window.height() + menubar_height)
    m_window.original_geometry = m_window.geometry()
    logger.info(f"Maximum height: {m_window.maximumHeight()}")

    # Measures window startup; shell initialisation may still be running.
    end_time = time.perf_counter()
    logger.info(f"ReapySet started in: {end_time - start_time:.4f} seconds")

    atexit.register(TomlHandler.clear_sandbox)
    sys.exit(app.exec())




if __name__ == "__main__":

    main()
