import importlib.util,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import fitz
spec=importlib.util.spec_from_file_location('assets',Path(__file__).resolve().parents[1]/'scripts/extract_paper_assets.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class MultiPageTests(unittest.TestCase):
 def test_fig_abbreviation_and_continuation_pixels(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);doc=fitz.open()
   for label,color in [('Fig. 1. Overview',(1,0,0)),('Table 1. Results',(0,1,0)),('Table 1 - Continued',(0,0,1))]:
    p=doc.new_page();p.insert_text((30,30),label);p.draw_rect((30,50,130,150),color=color,fill=color)
   doc.save(root/'paper.pdf');doc.close()
   cfg=dict(slug='multipart',title='Test',source_urls=['https://example.org/p.pdf'],expected_pages=3,output_dir='Papers/Test',render_scale=2,figures=[dict(id=1,page=1,rect=[30,50,130,150])],tables=[dict(id=1,page=2,rect=[30,50,130,150],continuation_parts=[dict(page=3,rect=[30,50,130,150])])])
   with patch.object(m,'BASE_DIR',root):out,_,_=m.extract_one(cfg,root/'paper.pdf')
   pix=fitz.Pixmap(out/'tables/Table_01.png');self.assertEqual((pix.width,pix.height),(200,416));self.assertEqual(pix.pixel(100,100),(0,255,0));self.assertEqual(pix.pixel(100,316),(0,0,255))
   with fitz.open(root/'paper.pdf') as p:
    cfg['tables'][0]['continuation_parts'][0]['rect']=[-1,0,130,150]
    with self.assertRaisesRegex(ValueError,'Invalid continuation rectangle'):m.validate_manifest(cfg,p)
