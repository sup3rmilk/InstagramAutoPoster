from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock
from poster import select_photo, publish


class QueueTests(unittest.TestCase):
    def test_selection(self):
        with TemporaryDirectory() as folder:
            base = Path(folder)
            (base / ".gitkeep").touch()
            with self.assertRaises(ValueError):
                select_photo(base)
            photo = base / "image.JPG"
            photo.touch()
            self.assertEqual(select_photo(base), photo)
            with self.assertRaises(ValueError):
                select_photo(base, "../image.JPG")

    def test_login_failure(self):
        client = Mock()
        client.login.return_value = False
        with self.assertRaises(RuntimeError):
            publish(Path("example.jpg"), "", client)
        client.uploadPhoto.assert_not_called()

    def test_original_survives(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "image.jpg"
            path.write_bytes(b"sample")
            client = Mock()
            client.uploadPhoto.return_value = False
            with self.assertRaises(RuntimeError):
                publish(path, "", client)
            client.uploadPhoto.return_value = True
            publish(path, "", client)
            self.assertEqual(path.read_bytes(), b"sample")
