import unittest
from scripts.extract_paper_assets import CAPTION_RE

class SpringerCaptions(unittest.TestCase):
    def test_springer_captions_and_existing_format(self):
        for caption in ('Fig.\u202f1\u2002 Caption', 'Table\u202f2\u2002 Caption', 'Figure 3. Caption', 'Table A1: Caption'):
            self.assertIsNotNone(CAPTION_RE.match(caption), caption)
    def test_body_references_are_not_captions(self):
        for text in ('Table\u00a0 2 lists the questions', 'Table\u00a04 summarizes the branches', 'Figure 5 shows a mechanism'):
            self.assertIsNone(CAPTION_RE.match(text), text)
