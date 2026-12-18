import os
import sys
from collections.abc import Callable

from PySide6.QtCore import QObject, QProcess, QTimer


def init_macos_term_path(p_parent: QObject, p_on_finished: Callable[[], None]) -> QProcess | None:
    """Retrieve the shell PATH without blocking Qt's event loop."""
    if sys.platform != "darwin":
        QTimer.singleShot(0, p_on_finished)
        return None

    shell: str = os.environ.get("SHELL", "/bin/zsh")
    process: QProcess = QProcess(p_parent)
    timeout: QTimer = QTimer(process)
    timeout.setSingleShot(True)
    completed: bool = False

    def complete(p_output: str | None = None) -> None:
        nonlocal completed #nonlocal is
        # Errors, timeout and normal exit must notify the caller only once.
        if completed:
            return
        completed = True
        timeout.stop()

        if p_output is not None:
            start_marker: str = "__REAPYSET_PATH_START__"
            end_marker: str = "__REAPYSET_PATH_END__"

            start: int = p_output.find(start_marker)
            end: int = p_output.find(end_marker, start + len(start_marker))

            if start != -1 and end != -1:
                shell_path: str = p_output[start + len(start_marker):end].strip()
                if shell_path:
                    os.environ["PATH"] = shell_path

        # Keep the inherited PATH if the shell fails or returns invalid output.
        p_on_finished()

    def on_finished(p_exit_code: int, p_exit_status: QProcess.ExitStatus) -> None:
        if completed:
            return
        if p_exit_code == 0 and p_exit_status == QProcess.ExitStatus.NormalExit:
            output: str = bytes(process.readAllStandardOutput().data()).decode("utf-8", errors="replace")
            complete(output)
        else:
            complete()

    def on_error(_error: QProcess.ProcessError) -> None:
        process.kill()
        complete()

    def on_timeout() -> None:
        process.kill()
        complete()

    process.finished.connect(on_finished)
    process.errorOccurred.connect(on_error)
    timeout.timeout.connect(on_timeout)

    timeout.start(5000)
    process.start(shell, [
        "-lic", # Keep interactive shell configuration, including .zshrc.
        'printf "__REAPYSET_PATH_START__%s__REAPYSET_PATH_END__" "$PATH"',
    ])
    return process
