import unittest
from app.services.storage.upload_validation import MAX_FILE_BYTES, MAX_FILES_PER_SUBMISSION, validate_upload


class UploadValidationTests(unittest.TestCase):
    def test_accepts_jpeg(self):
        self.assertEqual(validate_upload("plan.jpg", "image/jpeg", b"\xff\xd8\xffx").content_type, "image/jpeg")

    def test_accepts_pdf(self):
        self.assertEqual(validate_upload("plan.pdf", "application/pdf", b"%PDF-1.7 test").content_type, "application/pdf")

    def test_rejects_unsupported_type(self):
        with self.assertRaisesRegex(ValueError, "Unsupported file type"):
            validate_upload("script.exe", "application/octet-stream", b"MZ")

    def test_rejects_mime_spoofing(self):
        with self.assertRaisesRegex(ValueError, "do not match"):
            validate_upload("fake.jpg", "image/jpeg", b"%PDF-1.7")

    def test_rejects_empty_file(self):
        with self.assertRaisesRegex(ValueError, "Empty files"):
            validate_upload("empty.pdf", "application/pdf", b"")

    def test_rejects_over_10_mb(self):
        with self.assertRaisesRegex(ValueError, "10 MB"):
            validate_upload("large.pdf", "application/pdf", b"%PDF-" + b"x" * MAX_FILE_BYTES)

    def test_rejects_eleventh_file(self):
        with self.assertRaisesRegex(ValueError, "maximum of 10"):
            validate_upload("plan.pdf", "application/pdf", b"%PDF-test", MAX_FILES_PER_SUBMISSION)

    def test_strips_path_from_filename(self):
        self.assertEqual(validate_upload("../../plan.pdf", "application/pdf", b"%PDF-test").filename, "plan.pdf")


if __name__ == "__main__":
    unittest.main()
