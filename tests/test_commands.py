import unittest

from commands import normalize_command, resolve_command


class CommandRouterTests(unittest.TestCase):
    def test_known_uzbek_and_english_phrases(self):
        self.assertEqual(resolve_command("Bloknotni och!"), "open_notepad")
        self.assertEqual(resolve_command("open calculator"), "open_calculator")
        self.assertEqual(resolve_command("brauzerni och"), "open_browser")
        self.assertEqual(resolve_command("SALOM"), "greet")

    def test_russian_greeting(self):
        self.assertEqual(resolve_command("Привет!"), "greet")

    def test_whitespace_and_punctuation_are_normalized(self):
        self.assertEqual(normalize_command("  NOTEPAD,   OPEN! "), "notepad open")
        self.assertEqual(resolve_command("  NOTEPAD,   OPEN! "), "open_notepad")

    def test_unknown_or_ambiguous_phrases_are_rejected(self):
        self.assertIsNone(resolve_command("please do not open browser"))
        self.assertIsNone(resolve_command("delete browser history"))
        self.assertIsNone(resolve_command("run powershell"))

    def test_non_text_input_is_rejected(self):
        self.assertEqual(normalize_command(None), "")
        self.assertIsNone(resolve_command(None))


if __name__ == "__main__":
    unittest.main()
