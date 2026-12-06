import importlib.util, unittest
from pathlib import Path
import fitz
spec = importlib.util.spec_from_file_location('assets', Path(__file__).resolve().parents[1] / 'scripts/extract_paper_assets.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class ExtendedDataTests(unittest.TestCase):
    def test_distinct_main_and_extended_numbering(self):
        doc = fitz.open()
        for caption in ['Fig. 1 | Main', 'Extended Data Fig. 1 | Extra', 'Extended Data Table 1 | Data']:
            p = doc.new_page(); p.insert_text((30, 30), caption)
        self.assertEqual(m.paper_caption_locations(doc), {'figures': {'1': 1, 'ED1': 2}, 'tables': {'ED1': 3}})
        doc.close()
    def test_prose_is_not_extended_caption(self):
        for line in ['Extended Data Fig. 2a: even though the distribution', 'Extended Data Fig. 2 shows results', 'Extended Data Fig. 5. For each head', 'See Extended Data Fig. 1 | Results']:
            self.assertIsNone(m.EXTENDED_CAPTION_RE.match(line))
