import io, tempfile, unittest, zipfile
from pathlib import Path
from scripts.autopilot.archive_github_artifacts import safe_extract

class ArchiveSafetyTests(unittest.TestCase):
    def test_extracts_valid_file(self):
        memory=io.BytesIO()
        with zipfile.ZipFile(memory,"w") as z: z.writestr("folder/report.txt","ok")
        with tempfile.TemporaryDirectory() as tmp:
            used=safe_extract(memory.getvalue(),Path(tmp),100)
            self.assertEqual(used,2)
            self.assertEqual((Path(tmp)/"folder/report.txt").read_text(),"ok")
    def test_rejects_zip_slip(self):
        memory=io.BytesIO()
        with zipfile.ZipFile(memory,"w") as z: z.writestr("../escape.txt","bad")
        with tempfile.TemporaryDirectory() as tmp:
            used=safe_extract(memory.getvalue(),Path(tmp),100)
            self.assertEqual(used,0)
            self.assertFalse((Path(tmp).parent/"escape.txt").exists())
if __name__=="__main__": unittest.main()
