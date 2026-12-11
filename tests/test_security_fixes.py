import importlib.util
import io
import os
import sys
import tempfile
import types
import unittest
from unittest.mock import MagicMock, patch

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_module(name, rel_path):
    path = os.path.join(REPO_ROOT, rel_path)
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _make_fake_tkinter():
    fake_tk = types.ModuleType("tkinter")
    fake_tk.Tk = MagicMock()
    fake_tk.Toplevel = MagicMock()
    fake_tk.Label = MagicMock()
    fake_tk.Entry = MagicMock()
    fake_tk.Button = MagicMock()
    fake_tk.IntVar = MagicMock(side_effect=lambda *a, **kw: MagicMock())

    def make_checkbutton(*args, **kwargs):
        widget = {"text": kwargs.get("text", ""), "anchor": kwargs.get("anchor", "")}
        mock_widget = MagicMock()
        mock_widget.__getitem__.side_effect = widget.__getitem__
        mock_widget.__setitem__.side_effect = widget.__setitem__
        return mock_widget

    fake_tk.Checkbutton = MagicMock(side_effect=make_checkbutton)
    fake_tk.messagebox = types.ModuleType("tkinter.messagebox")
    fake_tk.messagebox.showinfo = MagicMock(return_value="ok")
    fake_tk.messagebox.showwarning = MagicMock(return_value="ok")
    fake_tk.messagebox.showerror = MagicMock(return_value="ok")
    fake_tk.messagebox.askyesno = MagicMock(return_value=True)
    fake_tk.messagebox.askokcancel = MagicMock(return_value=True)
    fake_tk.messagebox.askretrycancel = MagicMock(return_value=False)
    fake_tk.simpledialog = types.ModuleType("tkinter.simpledialog")
    fake_tk.simpledialog.askstring = MagicMock(return_value="")

    fake_ttk = types.ModuleType("tkinter.ttk")
    fake_ttk.Style = MagicMock()
    fake_font = types.ModuleType("tkinter.font")
    fake_filedialog = types.ModuleType("tkinter.filedialog")
    fake_colorchooser = types.ModuleType("tkinter.colorchooser")

    return {
        "tkinter": fake_tk,
        "tkinter.messagebox": fake_tk.messagebox,
        "tkinter.simpledialog": fake_tk.simpledialog,
        "tkinter.ttk": fake_ttk,
        "tkinter.font": fake_font,
        "tkinter.filedialog": fake_filedialog,
        "tkinter.colorchooser": fake_colorchooser,
    }


class TestTkinterVoteSecurity(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = os.path.join(self.tmpdir.name, "test_vote.db")
        self.fake_modules = _make_fake_tkinter()
        self.patcher = patch.dict(sys.modules, self.fake_modules)
        self.patcher.start()
        self.tv = _load_module(
            "tkinter_vote_test",
            "Learning/Part-1/Lib/site-packages/tkinter_vote.py",
        )
        self.tv.DB_PATH = self.db_path
        self.tv.Common.lstNames = []
        self.tv.Common.lstVars = []
        self.tv.Common.createTable()

    def tearDown(self):
        self.patcher.stop()
        self.tmpdir.cleanup()

    def test_parameterized_queries_prevent_sqli(self):
        payload = 'Alice"); DROP TABLE names; --'
        self.tv.Common.doSql("INSERT INTO names(name) VALUES (?)", (payload,))
        rows = self.tv.Common.getData("SELECT name FROM names WHERE name = ?", (payload,))
        self.assertEqual(rows, [(payload,)])

        # Confirm table still exists and contains the literal payload
        all_rows = self.tv.Common.getData("SELECT name FROM names")
        self.assertEqual(all_rows, [(payload,)])

    def test_show_builds_checkboxes_without_eval_or_exec(self):
        self.tv.Common.doSql("INSERT INTO names(name) VALUES (?)", ("Candidate 1",))
        mock_root = MagicMock()
        last_idx = self.tv.Common.show(mock_root)
        self.assertEqual(last_idx, 0)
        self.assertEqual(len(self.tv.Common.lstNames), 1)
        self.assertEqual(len(self.tv.Common.lstVars), 1)
        self.assertEqual(self.tv.Common.lstNames[0]["text"], "Candidate 1")


class TestTkintertoySecurity(unittest.TestCase):
    def setUp(self):
        self.fake_modules = _make_fake_tkinter()
        self.patcher = patch.dict(sys.modules, self.fake_modules)
        self.patcher.start()
        self.tt = _load_module(
            "tkintertoy_tt_test",
            "Learning/Part-1/Lib/site-packages/tkintertoy/tt.py",
        )

    def tearDown(self):
        self.patcher.stop()

    def test_pop_message_rejects_arbitrary_code(self):
        win = self.tt.Window(master=MagicMock())
        with self.assertRaises(ValueError):
            win.popMessage("evil", mtype="__import__('os').system('echo pwned')")

    def test_pop_message_allows_valid_type(self):
        win = self.tt.Window(master=MagicMock())
        result = win.popMessage("Hello", mtype="showinfo", title="Notice")
        self.assertEqual(result, "ok")
        self.fake_modules["tkinter.messagebox"].showinfo.assert_called_once_with(
            "Notice", "Hello"
        )


class TestInputHardening(unittest.TestCase):
    def test_caserex_invalid_key_handled_gracefully(self):
        caserex = _load_module("caserex_hardening_test", "IEEE Extreme/caserex.py")
        with patch("builtins.input", side_effect=["ifmmp", "not_an_int"]), \
             patch("sys.stdout", new_callable=io.StringIO) as mock_stdout:
            caserex.decrypt()
            self.assertIn("Invalid key", mock_stdout.getvalue())

    def test_test_py_empty_input_does_not_raise_index_error(self):
        script_path = os.path.join(REPO_ROOT, "Learning/Part-1/Python/test.py")
        import subprocess
        proc = subprocess.run(
            [sys.executable, script_path],
            input="+\n\n#\n",
            capture_output=True,
            text=True,
            timeout=5,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertNotIn("IndexError", proc.stderr)
        self.assertIn("Not a valid number", proc.stdout)

    def test_calcfinalq2_eof_exits_cleanly(self):
        script_path = os.path.join(REPO_ROOT, "Learning/Part-1/Python/calcfinalq2.py")
        import subprocess
        proc = subprocess.run(
            [sys.executable, script_path],
            input="+\nabc\n#\n",
            capture_output=True,
            text=True,
            timeout=5,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertIn("Not a valid number", proc.stdout)


if __name__ == "__main__":
    unittest.main()
