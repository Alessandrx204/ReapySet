from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon, QPixmap, Qt, QColor, QPalette
from PySide6.QtWidgets import (
    QWidget, QGridLayout, QRadioButton, QButtonGroup, QComboBox, QSizePolicy, QLabel, QCheckBox
)

from ReapySet.common.core_logic.MwFunctions import MwFuncs as Mwf
from ReapySet.common.core_logic.logging import logger
from ReapySet.common.toml_handler import TomlHandler
from ReapySet.config import MwConfig as Mwc, ThemeColors
from ReapySet.theme_manager import ThemeManager

# from pathlib import Path
# --- Data: (key, button txt, icon path) ---
widget3_instance = Mwc.Widget3.S2Dotnet()
DOTNET_LANGS_ENTRIES: tuple[tuple[str, str, str, str], ...] = widget3_instance.dnet_LANGUAGE_ENTRIES
DOTNET_UNITTEST_ENTRIES: tuple[tuple[str, str, str, str], ...] = widget3_instance.dnet_UNITTEST_ENTRIES
FMK_ENTRIES: tuple[tuple[str, str, str, str], ...] = widget3_instance.dnet_FMK_RBTNS_ENTRIES
# test

MAX_PER_ROW: int = 4  # p_max_entry_x_row


QSS: str = Mwc.Widget3.S1Python.py_radiobutton_qss


class DotnetWidget33(QWidget):
    def __init__(self, theme_manager: ThemeManager
                 , parent=None):
        super().__init__(parent)
        self.language_group: QButtonGroup = QButtonGroup(self)
        self.unittest_group: QButtonGroup = QButtonGroup(self)
        self.frameworks_group: QButtonGroup = QButtonGroup(self)

        self.select_sdk: QComboBox = QComboBox()

        self.main_layout: QGridLayout = QGridLayout(self)
        self.main_layout.setSpacing(Mwc.Widget3.S2Dotnet.dnet_pkg_manager_rbtns_spacing) #qui
        #self.main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.dotnet_label = QLabel("Mwc.Widget3.dnet_qlabel_txt")
        self.unittest_label = QLabel("Mwc.Widget3.dnet_unittest_label_txt")
        self.dnet_fmk_label = QLabel("Mwc.Widget3.dnet_frameworks_label_txt")

        self.dotnet_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.unittest_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.dnet_fmk_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.dotnet_label.setStyleSheet(Mwc.Widget3.S1Python.py_qlabel_qss)
        self.unittest_label.setStyleSheet(Mwc.Widget3.S1Python.py_qlabel_qss)
        self.dnet_fmk_label.setStyleSheet(Mwc.Widget3.S1Python.py_qlabel_qss)


        self.bg_image_path = str(Mwc.Images().python_wallpaper_dark)
        self.bg_pixmap = QPixmap(self.bg_image_path)
        self.bg_label = QLabel(self)
        self.bg_label.lower()

        self.main_layout.addWidget(self.dotnet_label, Mwc.Widget3.S2Dotnet.dnet_language_qlabel_coords[0],
                                   Mwc.Widget3.S2Dotnet.dnet_language_qlabel_coords[1])
        self.main_layout.addWidget(self.unittest_label, Mwc.Widget3.S2Dotnet.dnet_unittest_qlabel_coords[0],
                                   Mwc.Widget3.S2Dotnet.dnet_unittest_qlabel_coords[1])

        self.main_layout.addWidget(self.dnet_fmk_label, Mwc.Widget3.S2Dotnet.dnet_frameworks_sep_label_coords[0],
                                   Mwc.Widget3.S2Dotnet.dnet_frameworks_sep_label_coords[1])
        self.slnx_qcbox = QCheckBox(self)
        self.slnx_qcbox.setText(".slnx")
        self.slnx_qcbox.setStyleSheet(Mwc.Widget3.S1Python.py_qcheckbox_qss)
        self.slnx_qcbox.setToolTip("Mwc.Widget3.dnet_use_slnx_tooltip")
        self.main_layout.addWidget(self.slnx_qcbox, Mwc.Widget3.S2Dotnet.dnet_slnx_qcheckbox_coords[0],
                                   Mwc.Widget3.S2Dotnet.dnet_slnx_qcheckbox_coords[1])

        self.setup_sdk_selector(Mwc.Widget3.S2Dotnet.dnet_sdk_qcombobox_coords[0],
                                Mwc.Widget3.S2Dotnet.dnet_sdk_qcombobox_coords[1])
        self.setup_dnet_language_selector(DOTNET_LANGS_ENTRIES, self.language_group, p_max_per_row=MAX_PER_ROW)
        self.setup_dnet_unittest_selector(DOTNET_UNITTEST_ENTRIES, self.unittest_group, p_max_per_row=Mwc.Widget3.S2Dotnet.dnet_UNITTEST_MAX_PER_ROW)
        self.setup_dnt_fmk_selector(FMK_ENTRIES, self.frameworks_group, p_max_per_row=MAX_PER_ROW)


        self.theme_manager: ThemeManager = theme_manager
        self.theme_manager.theme_changed.connect(

            self.apply_theme

        )
        self.apply_theme(self.theme_manager.current_theme)


    def setup_sdk_selector(self, p_row: int, p_col: int) -> None:

        # Temporary placeholder
        self.select_sdk.addItems(["8.0.404", "9.0.100", "10.0.100"])

        self.main_layout.addWidget(
            Mwf.labeled_field(
                ".NET SDK",
                self.select_sdk,
                w1qss="",
                gqss=Mwc.Widget3.S1Python.py_qccombobox_toptxt_qss
            ),
            p_row,
            p_col,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        self.select_sdk.currentIndexChanged.connect(
            lambda: self.on_sdk_changed(self.select_sdk)
        )

        self.on_sdk_changed(self.select_sdk)

    def setup_dnet_language_selector(
            self,
            p_entries: tuple[tuple[str, str, str, str], ...],
            p_btn_group: QButtonGroup,
            p_max_per_row: int = Mwc.Widget3.S1Python.py_MAX_RBTNS_PER_ROW,
            p_row_offset: int = Mwc.Widget3.S2Dotnet.dnet_language_rbtns_coords[0],
            p_col_offset: int = Mwc.Widget3.S2Dotnet.dnet_language_rbtns_coords[1],
    ) -> None:

        self.setStyleSheet(QSS)

        language_widget: QWidget = QWidget()
        language_widget.setSizePolicy(
            QSizePolicy.Policy.Fixed,
            QSizePolicy.Policy.Fixed
        )

        language_layout = QGridLayout(language_widget)
        language_layout.setSpacing(
            Mwc.Widget3.S1Python.py_pkg_manager_rbtns_spacing
        )
        language_layout.setContentsMargins(0, 0, 0, 0)
        language_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        project_language: str = TomlHandler.toml_get( #type: ignore
            p_file=TomlHandler._dest_path(),
            section="languages",
            subsection="dotnet",
            key="language"
        )

        valid_languages: set[str] = {entry[0] for entry in p_entries}

        checked_language: str = (
            project_language
            if project_language in valid_languages
            else p_entries[0][0] if p_entries else ""
        )

        if checked_language and project_language != checked_language:
            TomlHandler.toml_edit(
                "languages",
                "language",
                checked_language,
                subsection="dotnet"
            )

        for i, (key, label, icon_path, tooltip) in enumerate(p_entries):

            row, col = divmod(i, p_max_per_row)

            btn: QRadioButton = QRadioButton(label)
            btn.setProperty("key", key)
            btn.setIcon(QIcon(icon_path))
            btn.setToolTip(tooltip)
            btn.setIconSize(QSize(20, 20))

            p_btn_group.addButton(btn, i)
            language_layout.addWidget(btn, row, col)

            if key == checked_language:
                btn.setChecked(True)

            if i in {1,2}:
                btn.setEnabled(False)
                btn.setToolTip("")

        p_btn_group.buttonClicked.connect(
            self.on_language_changed
        )

        self.main_layout.addWidget(
            language_widget,
            p_row_offset,
            p_col_offset
        )


    def on_language_changed(self, p_button: QRadioButton) -> None:
        key: str = p_button.property("key")

        TomlHandler.toml_edit(
            "languages",
            "language",
            key,
            subsection="dotnet"
        )

    # -----unittest----#

    def setup_dnet_unittest_selector(
            self,
            p_entries: tuple[tuple[str, str, str, str], ...],
            p_btn_group: QButtonGroup,
            p_max_per_row: int = Mwc.Widget3.S2Dotnet.dnet_UNITTEST_MAX_PER_ROW,
            p_row_offset: int = Mwc.Widget3.S2Dotnet.dnet_unittest_rbtns_coords[0],
            p_col_offset: int = Mwc.Widget3.S2Dotnet.dnet_unittest_rbtns_coords[1],
    ) -> None:

        self.setStyleSheet(QSS)

        unittest_widget: QWidget = QWidget()
        unittest_widget.setSizePolicy(
            QSizePolicy.Policy.Fixed,
            QSizePolicy.Policy.Fixed
        )

        unittest_layout = QGridLayout(unittest_widget)
        unittest_layout.setSpacing(
            Mwc.Widget3.S1Python.py_pkg_manager_rbtns_spacing
        )
        unittest_layout.setContentsMargins(0, 0, 0, 0)
        unittest_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        project_unittest_lib: str = TomlHandler.toml_get(  # type: ignore
            p_file=TomlHandler._dest_path(),
            section="languages",
            subsection="dotnet",
            key="unit_test_library"
        )

        valid_unittest_libs: set[str] = {entry[0] for entry in p_entries}

        checked_unittest_lib: str = (
            project_unittest_lib
            if project_unittest_lib in valid_unittest_libs
            else p_entries[0][0] if p_entries else ""
        )

        if checked_unittest_lib and project_unittest_lib != checked_unittest_lib:
            TomlHandler.toml_edit(
                "languages",
                "unit_test_library",
                checked_unittest_lib,
                subsection="dotnet"
            )

        for i, (key, label, icon_path, tooltip) in enumerate(p_entries):

            row, col = divmod(i, p_max_per_row)

            btn: QRadioButton = QRadioButton(label)
            btn.setProperty("key", key)
            btn.setIcon(QIcon(icon_path))
            btn.setToolTip(tooltip)
            btn.setIconSize(QSize(20, 20))

            p_btn_group.addButton(btn, i)
            unittest_layout.addWidget(btn, row, col)

            if key == checked_unittest_lib:
                btn.setChecked(True)

            if not i in {...}:
                btn.setEnabled(False)
                btn.setToolTip("")

        p_btn_group.buttonClicked.connect(
            self.on_unittest_lib_changed
        )

        self.main_layout.addWidget(
            unittest_widget,
            p_row_offset,
            p_col_offset
        )

    def on_unittest_lib_changed(self, p_button: QRadioButton) -> None:
        key: str = p_button.property("key")

        TomlHandler.toml_edit(
            "languages",
            "unit_test_library",
            key,
            subsection="dotnet"
        )

        #------ frameworks --------#

    @staticmethod
    def on_sdk_changed(combobox: QComboBox) -> None:

        version: str = combobox.currentText()


        logger.info(f".NET SDK {version} was selected")

        TomlHandler.toml_edit(
            "languages",
            "sdk_version",
            version,
            subsection="dotnet"
        )
    def setup_dnt_fmk_selector(self,
                            p_entries: tuple[tuple[str, str, str, str], ...],
                            p_btn_group: QButtonGroup,
                            p_max_per_row: int = Mwc.Widget3.S1Python.py_MAX_RBTNS_PER_ROW,
                            p_row_offset: int = Mwc.Widget3.S2Dotnet.dnet_fmk_rbtns_coords[0],
                            p_col_offset:int = Mwc.Widget3.S2Dotnet.dnet_fmk_rbtns_coords[1],
                                       ) -> None:

        self.setStyleSheet(QSS)

        fmk_widget: QWidget = QWidget()
        fmk_widget.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        fmk_layout = QGridLayout(fmk_widget)
        fmk_layout.setSpacing(Mwc.Widget3.S1Python.py_pkg_manager_rbtns_spacing)
        fmk_layout.setContentsMargins(0, 0, 0, 0)
        fmk_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)






        for i, (key, label, icon_path, tooltip) in enumerate(p_entries):
            row, col = divmod(i, p_max_per_row)
            btn_label: str = label

            btn = QRadioButton(btn_label)
            btn.setProperty("key", key)
            btn.setIcon(QIcon(icon_path))
            btn.setIconSize(QSize(20, 20))
            btn.setToolTip(tooltip)
            p_btn_group.addButton(btn, i)
            fmk_layout.addWidget(btn, row, col)

                # Selects the package manager currently stored in the project TOML.
                # If missing, it was initialised from the global default.
            if not i in {...} :# a way to disable them
                btn.setEnabled(False) #disables all except the last
                btn.setToolTip("") # disables all tooltip for un-enabled buttons

        p_btn_group.buttonClicked.connect(self.on_framework_changed)



        self.main_layout.addWidget(fmk_widget, p_row_offset, p_col_offset)

    def on_framework_changed(self, button: QRadioButton) -> None:
        fmk_qbgroup: QButtonGroup = button.group()  # returns the qbgroup the button is part of

        if button.property("was_checked"):# resets
            Mwf.reset_qradio_group(fmk_qbgroup, "selected_framework", p_subsection="common")
            for btn in fmk_qbgroup.buttons():
                btn.setProperty("was_checked", False)


        else:
            key: str = button.property("key")
            TomlHandler.toml_edit("languages", "selected_framework", str(key), subsection="common")

            for btn in fmk_qbgroup.buttons():
                btn.setProperty("was_checked", btn == button)

    def resizeEvent(self, event) -> None:
        self._update_background()
        self.bg_label.setGeometry(self.rect())
        super().resizeEvent(event)




    def _update_background(self) -> None:
        self.bg_label.setPixmap(
            self.bg_pixmap.scaled(
                self.size(),
                Qt.AspectRatioMode.IgnoreAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

    def apply_theme(self, p_theme: str) -> None:
        colours: dict[str,str] = ThemeColors.get(p_theme)

        # QComboBox text
        rgb = colours["text"].removeprefix("rgb(").removesuffix(")")
        color = QColor(*map(int, rgb.split(",")))

        palette: QPalette = self.select_sdk.palette()
        palette.setColor(QPalette.ColorRole.Text, color)
        palette.setColor(QPalette.ColorRole.ButtonText, color)
        palette.setColor(QPalette.ColorRole.WindowText, color)
        self.select_sdk.setPalette(palette)


        # Background
        if p_theme == "dark":
            self.bg_pixmap = QPixmap(str(Mwc.Images().python_wallpaper_dark))
        else:
            self.bg_pixmap = QPixmap(str(Mwc.Images().python_wallpaper_light))
            pass

        self._update_background()

