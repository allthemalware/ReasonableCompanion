import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest import mock


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _load_gui():
    """Load the interface module without needing a display or Tk itself."""
    fake_tk = types.ModuleType("tkinter")
    fake_tk.filedialog = types.ModuleType("tkinter.filedialog")
    fake_tk.font = types.ModuleType("tkinter.font")
    fake_tk.messagebox = types.ModuleType("tkinter.messagebox")
    modules = {
        "tkinter": fake_tk,
        "tkinter.filedialog": fake_tk.filedialog,
        "tkinter.font": fake_tk.font,
        "tkinter.messagebox": fake_tk.messagebox,
    }
    with mock.patch.dict(sys.modules, modules), \
            mock.patch.object(sys, "path", [str(PROJECT_ROOT)] + sys.path):
        spec = importlib.util.spec_from_file_location(
            "reasonable_companion_gui", PROJECT_ROOT / "reasonable_companion_gui.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


gui = _load_gui()


class _Value:
    def __init__(self, value):
        self.value = value

    def get(self):
        return self.value


def _form(**values):
    form = types.SimpleNamespace(
        start_id="", end_id="", output_dir="/tmp/packs", wine_prefix="",
        wine_user="", sync_cloud=True, rack_extensions=True, verbose=False,
        auth_method="login", username="me@example.com", password="secret",
        access_token="", refresh_token="",
    )
    for name, value in values.items():
        setattr(form, name, value)
    for name, value in vars(form).items():
        setattr(form, name, _Value(value))
    return form


class ArgumentTests(unittest.TestCase):
    def test_the_password_is_kept_out_of_the_arguments(self):
        args, password = gui.ReasonableCompanionApp._arguments(_form(), False)
        self.assertEqual(password, "secret")
        self.assertNotIn("secret", args)
        self.assertNotIn("--password", args)
        self.assertEqual(args[-3:], ["--login", "--username", "me@example.com"])

    def test_the_password_reaches_the_downloader(self):
        app = types.SimpleNamespace(output_queue=mock.Mock(), _ask=mock.Mock())
        with mock.patch.object(gui.download_packs, "main", return_value=0) as run:
            gui.ReasonableCompanionApp._run(app, ["--login", "--username", "me"], "secret")
        run.assert_called_once_with(
            ["--login", "--username", "me"], confirm=app._ask, password="secret"
        )

    def test_token_sign_in_has_no_password(self):
        form = _form(auth_method="token", access_token="token")
        args, password = gui.ReasonableCompanionApp._arguments(form, True)
        self.assertIsNone(password)
        self.assertIn("--token", args)


if __name__ == "__main__":
    unittest.main()
