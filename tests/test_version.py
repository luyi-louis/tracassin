import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('version', ROOT / 'tools/integrer_version.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class VersionTests(unittest.TestCase):
    def test_page_shows_the_version_of_the_recipe(self):
        self.assertRegex(module.build(check=True), r'^\d+\.\d+\.\d+$')

    def test_stale_page_refused_then_written(self):
        with tempfile.TemporaryDirectory() as temp:
            page = Path(temp) / 'page.html'
            page.write_text("const APP_VERSION='0.0.1';\n", encoding='utf-8')
            with self.assertRaisesRegex(ValueError, '0.0.1'):
                module.build(html_path=page, check=True)
            version = module.build(html_path=page)
            self.assertEqual(page.read_text(encoding='utf-8'), f"const APP_VERSION='{version}';\n")


if __name__ == '__main__':
    unittest.main()
