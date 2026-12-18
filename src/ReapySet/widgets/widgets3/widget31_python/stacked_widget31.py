from pathlib import Path

from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon, QPixmap, Qt, QColor, QPalette
from PySide6.QtWidgets import (
    QWidget, QGridLayout, QRadioButton, QButtonGroup, QComboBox, QSizePolicy, QLabel, QLineEdit, QCheckBox,
    QAbstractButton
)

from ReapySet.common.core_logic.MwFunctions import MwFuncs as Mwf
from ReapySet.common.core_logic.logging import logger
from ReapySet.common.toml_handler import TomlHandler, CONFIG_PATH
from ReapySet.config import MwConfig as Mwc, ThemeColors
from ReapySet.widgets.widgets3.widget31_python.python_interpreter_find import populate_interpreter_combobox
from ReapySet.theme_manager import ThemeManager

# from pathlib import Path
# --- Data: (key, button txt, icon path) ---
widget3_instance = Mwc.Widget3.S1Python()
PMS_ENTRIES: tuple[tuple[str, str, str, str], ...] = widget3_instance.py_PM_RBTNS_ENTRIES
FMK_ENTRIES: tuple[tuple[str, str, str, str], ...] = widget3_instance.py_FMK_RBTNS_ENTRIES

MAX_PER_ROW: int = 4  # p_max_entry_x_row


QSS: str = Mwc.Widget3.S1Python.py_radiobutton_qss


class PythonWidget31(QWidget):
    def __init__(self, theme_manager: ThemeManager
                 , parent=None):
        super().__init__(parent)
        self.pms_group: QButtonGroup = QButtonGroup(self)
        self.frameworks_group: QButtonGroup = QButtonGroup(self)

        self.select_interpreter: QComboBox = QComboBox()

        self.main_layout: QGridLayout = QGridLayout(self)
        self.main_layout.setSpacing(Mwc.Widget3.S1Python.py_pkg_manager_rbtns_spacing)

        self.python_label = QLabel(Mwc.Widget3.S1Python.py_qlabel_txt)
        self.py_fmk_label_txt = QLabel(Mwc.Widget3.S1Python.py_fmk_label_txt)

        self.python_label.setStyleSheet(Mwc.Widget3.S1Python.py_qlabel_qss)
        self.py_fmk_label_txt.setStyleSheet(Mwc.Widget3.S1Python.py_qlabel_qss)


        self.bg_image_path = str(Mwc.Images().python_wallpaper_dark)
        self.bg_pixmap = QPixmap(self.bg_image_path)
        self.bg_label = QLabel(self)
        self.bg_label.lower()

        self.main_layout.addWidget(self.python_label, Mwc.Widget3.S1Python.py_python_qlabel_coords[0],
                                   Mwc.Widget3.S1Python.py_python_qlabel_coords[1])

        self.main_layout.addWidget(self.py_fmk_label_txt, Mwc.Widget3.S1Python.py_frameworks_sep_label_coords[0],
                                   Mwc.Widget3.S1Python.py_frameworks_sep_label_coords[1])
        self.pytest_qcbox = QCheckBox(self)
        self.pytest_qcbox.setText("PyTest")
        self.pytest_qcbox.setStyleSheet(Mwc.Widget3.S1Python.py_qcheckbox_qss)
        self.pytest_qcbox.setToolTip(Mwc.Widget3.S1Python.py_pytest_tooltip)
        self.pytest_qcbox.toggled.connect(
            lambda checked: self._add_src_to_path(p_checked=checked)
        )
        self.main_layout.addWidget(self.pytest_qcbox, Mwc.Widget3.S1Python.py_pytest_qcheckbox_coords[0],
                                   Mwc.Widget3.S1Python.py_pytest_qcheckbox_coords[1])


        self.setup_interpreter_selector(Mwc.Widget3.S1Python.py_interpreter_qcombobox_coords[0],
                                        Mwc.Widget3.S1Python.py_interpreter_qcombobox_coords[1])
        self.setup_py_pms_selector(PMS_ENTRIES, self.pms_group, p_max_per_row=MAX_PER_ROW)
        self.setup_py_fmk_selector(FMK_ENTRIES, self.frameworks_group, p_max_per_row=MAX_PER_ROW)

        self.unb_interp_qlinedit = QLineEdit(self)
        self.unb_interp_qlinedit.setObjectName("unb_sdk_qlinedit")
        self.unb_interp_qlinedit.setMaximumWidth(60)
        self.unb_interp_qlinedit.setSizePolicy(
                            QSizePolicy.Policy.Fixed,
                            QSizePolicy.Policy.Fixed
                                              )
        self.main_layout.addWidget(
            Mwf.labeled_field(Mwc.Widget3.S1Python.py_unb_interp_qlinedit_top_txt, self.unb_interp_qlinedit, w1qss="", gqss="""QLabel { 
                                                                                                                                font-family: Arial;
                                                                                                                                font-weight: bold; 
                                                                                                                                font-size: 9px;
                                                                                                                                color: #efebf0; /* grey */
                                                                                                                                                }"""
                                                                                                                                                ),
            Mwc.Widget3.S1Python.py_unb_interpreter_box_coords[0],
            Mwc.Widget3.S1Python.py_unb_interpreter_box_coords[1],

            alignment=Qt.AlignmentFlag.AlignVCenter)
        self.unb_interp_qlinedit.setPlaceholderText(
            Mwc.Widget3.S1Python.py_unb_interp_qlinedit_inner_txt
        )
        self._update_unb_interpreter_state()

        self.theme_manager: ThemeManager = theme_manager
        self.theme_manager.theme_changed.connect(

            self.apply_theme

        )
        self.apply_theme(self.theme_manager.current_theme)

    def setup_interpreter_selector(self, p_row: int, p_col: int) -> None:
        populate_interpreter_combobox(self.select_interpreter)

        self.main_layout.addWidget(
            Mwf.labeled_field(Mwc.Widget3.S1Python.py_interp_qcbox_top_txt, self.select_interpreter, w1qss="", gqss=Mwc.Widget3.S1Python.py_qccombobox_toptxt_qss
                                                                                                                                                ),
            p_row,
            p_col,
            alignment=Qt.AlignmentFlag.AlignVCenter
        )

        self.select_interpreter.currentIndexChanged.connect(
            lambda: self.on_interpreter_changed(self.select_interpreter)
        )

        self.on_interpreter_changed(self.select_interpreter)

    def setup_py_pms_selector(self,
                            p_entries: tuple[tuple[str, str, str, str], ...],
                            p_btn_group: QButtonGroup,
                            p_max_per_row: int = Mwc.Widget3.S1Python.py_MAX_RBTNS_PER_ROW,
                            p_row_offset: int = Mwc.Widget3.S1Python.py_pkg_manager_rbtns_coords[0],
                            p_col_offset: int = Mwc.Widget3.S1Python.py_pkg_manager_rbtns_coords[1],
                                       ) -> None:

        self.setStyleSheet(QSS)

        pm_widget: QWidget = QWidget()
        pm_widget.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        pm_layout = QGridLayout(pm_widget)
        pm_layout.setSpacing(Mwc.Widget3.S1Python.py_pkg_manager_rbtns_spacing)
        pm_layout.setContentsMargins(0, 0, 0, 0)
        pm_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        project_pm: str = TomlHandler.toml_get( # type: ignore it's always str
            p_file=TomlHandler._dest_path(),
            section="languages",
            subsection="python",
            key="package_manager"
        )

        default_pm: str = TomlHandler.toml_get( # type: ignore it's always str
            p_file=CONFIG_PATH,
            section="python",
            key="default_pm"
        )

        checked_pm: str = project_pm or default_pm or "PY:VENV"

        if not project_pm: # "" in toml is not none but empty string
            TomlHandler.toml_edit(
                "languages",
                "package_manager",
                checked_pm,
                subsection="python"
            )

        for i, (key, label, icon_path, tooltip) in enumerate(p_entries):
            row, col = divmod(i, p_max_per_row)
            btn_label: str = label
            if key == default_pm:
                btn_label += Mwc.default_label # adds default label to the default pm
            btn = QRadioButton(btn_label)
            btn.setProperty("key", key)
            btn.setIcon(QIcon(icon_path))
            btn.setToolTip(tooltip)
            btn.setIconSize(QSize(20, 20))
            p_btn_group.addButton(btn, i)
            pm_layout.addWidget(btn, row, col)
            if key == checked_pm:
                btn.setChecked(True)
                # Selects the package manager currently stored in the project TOML.
                # If missing, it was initialised from the global default.
            """if i == len(entries) - 1:
                btn.setEnabled(False) #disables mojo"""

        p_btn_group.buttonClicked.connect(self.on_package_manager_changed)



        self.main_layout.addWidget(pm_widget, p_row_offset, p_col_offset)

    def _update_unb_interpreter_state(self) -> None:
        selected_pm: QAbstractButton | None = self.pms_group.checkedButton()

        supported: bool = (
                selected_pm is not None
                and selected_pm.property("key") in {
                    "PY:UV",
                    "PY:CONDA",
                    "PY:MAMBA",
                    "PY:PIXI",
                }
        )

        self.unb_interp_qlinedit.setEnabled(supported)


    def on_package_manager_changed(self, p_button: QRadioButton) -> None:
        key = p_button.property("key")

        TomlHandler.toml_edit(
            "languages",
            "package_manager",
            str(key),
            subsection="python"
        )

        self._update_unb_interpreter_state()
        #------ frameworks --------#
    def setup_py_fmk_selector(self,
                            p_entries: tuple[tuple[str, str, str, str], ...],
                            p_btn_group: QButtonGroup,
                            p_max_per_row: int = Mwc.Widget3.S1Python.py_MAX_RBTNS_PER_ROW,
                            p_row_offset: int = Mwc.Widget3.S1Python.py_fmk_rbtns_coords[0],
                            p_col_offset:int = Mwc.Widget3.S1Python.py_fmk_rbtns_coords[1],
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
            if i in {...} :# a way to disable them
                btn.setEnabled(False) #disables all except the last
                btn.setToolTip("") # disables all tooltip for un-enabled buttons

        p_btn_group.buttonClicked.connect(self.on_framework_changed)



        self.main_layout.addWidget(fmk_widget, p_row_offset, p_col_offset)

    def on_framework_changed(self, button: QRadioButton) -> None:
        fmk_qbgroup: QButtonGroup = button.group()  # returns the qbgroup the button is part of

        if button.property("was_checked"):# resets
            Mwf.reset_qradio_group(fmk_qbgroup, "selected_framework", p_subsection="common")
            for i in self.pms_group.buttons():
                i.setEnabled(True)
            self.pytest_qcbox.setEnabled(True)#updates the checkbox on fmk de-pression


        else:
            key: str = button.property("key")
            TomlHandler.toml_edit("languages", "selected_framework", str(key), subsection="common")

            for btn in fmk_qbgroup.buttons():
                btn.setProperty("was_checked", btn == button)

            if button.property("key") == "PY:PYSCRIPT":
                for i in self.pms_group.buttons(): #disables all pms if pyscript since it's not compatible
                    i.setEnabled(False)
                self.pytest_qcbox.setEnabled(False)
                self.pytest_qcbox.setChecked(False)
                TomlHandler.toml_edit("languages", "unit_test_lib", "", subsection="common")

            elif button.property("key") == "PY:PLACEHOLDER":
                ...
            else:
                for i in self.pms_group.buttons():
                    i.setEnabled(True)
                self.pytest_qcbox.setEnabled(True)

    def resizeEvent(self, event) -> None:
        self._update_background()
        self.bg_label.setGeometry(self.rect())
        super().resizeEvent(event)

    @staticmethod
    def on_interpreter_changed(p_combobox: QComboBox) -> None:
        label: str = p_combobox.currentText().removeprefix("Python ")
        path = p_combobox.currentData()
        logger.info(f"{label} interpreter was selected, path: {path}")
        TomlHandler.toml_edit("languages", "interpreter_version", label, subsection="python")
        TomlHandler.toml_edit("languages", "interpreter_path", path, subsection="python")


    def _add_src_to_path(self, p_checked)->None:

        proj_path: str = TomlHandler.toml_get(TomlHandler._dest_path(), #type: ignore
                             "global",
                             "project_path"

                            )
        path = Path(proj_path)

        if p_checked:
            TomlHandler.toml_edit(
                "global",
                "add_src_to_path",
                True,

            )

        else:

            TomlHandler.toml_edit(
                "global",
                "add_src_to_path",
                False,

                                    )
        TomlHandler.toml_edit(
            "languages",
            "unit_test_lib",
            "PY:PYTEST" if p_checked else "",
            subsection="common",

                                )

    def _update_background(self) -> None:
        self.bg_label.setPixmap(
            self.bg_pixmap.scaled(
                self.size(),
                Qt.AspectRatioMode.IgnoreAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

    def apply_theme(self, p_theme: str) -> None:
        c = ThemeColors.get(p_theme)

        # QComboBox text
        rgb = c["text"].removeprefix("rgb(").removesuffix(")")
        color = QColor(*map(int, rgb.split(",")))

        palette = self.select_interpreter.palette()
        palette.setColor(QPalette.ColorRole.Text, color)
        palette.setColor(QPalette.ColorRole.ButtonText, color)
        palette.setColor(QPalette.ColorRole.WindowText, color)
        self.select_interpreter.setPalette(palette)

        # QLineEdit
        self.unb_interp_qlinedit.setStyleSheet(
            Mwc.Widget1.qlineedit_qss(p_theme)
        )

        # Background
        if p_theme == "dark":
            self.bg_pixmap = QPixmap(str(Mwc.Images().python_wallpaper_dark))
        else:
            self.bg_pixmap = QPixmap(str(Mwc.Images().python_wallpaper_light))
            pass

        self._update_background()






