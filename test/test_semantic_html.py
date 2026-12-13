import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ["index.html", "analytics.html", "settings.html"]


class StrictHTML5Validator(HTMLParser):
    VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

    def __init__(self):
        super().__init__()
        self.stack = []
        self.errors = []
        self.tags_seen = set()
        self.ids = []
        self.labels_for = set()
        self.inputs = []
        self.has_doctype = False

    def handle_decl(self, decl):
        if decl.strip().lower() == "doctype html":
            self.has_doctype = True

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        self.tags_seen.add(tag)

        if "id" in attr_dict:
            self.ids.append(attr_dict["id"])

        if tag == "label" and "for" in attr_dict:
            self.labels_for.add(attr_dict["for"])

        if tag in {"input", "select", "textarea"}:
            self.inputs.append((tag, attr_dict))

        if tag not in self.VOID_TAGS:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.VOID_TAGS:
            return
        if not self.stack:
            self.errors.append(f"Unexpected closing tag </{tag}>")
            return
        top = self.stack.pop()
        if top != tag:
            self.errors.append(f"Mismatched tag: expected </{top}>, got </{tag}>")


class EnterpriseDashboardValidationTests(unittest.TestCase):
    def test_all_pages_pass_strict_html5_and_landmarks(self):
        required_landmarks = {"header", "nav", "main", "section", "aside", "footer"}

        for page in PAGES:
            with self.subTest(page=page):
                content = (ROOT / page).read_text(encoding="utf-8")
                parser = StrictHTML5Validator()
                parser.feed(content)

                self.assertTrue(parser.has_doctype, f"{page}: Missing <!DOCTYPE html>")
                self.assertEqual(parser.errors, [], f"{page}: HTML syntax errors: {parser.errors}")
                self.assertEqual(parser.stack, [], f"{page}: Unclosed tags: {parser.stack}")
                self.assertEqual(len(parser.ids), len(set(parser.ids)), f"{page}: Duplicate element IDs found")

                for landmark in required_landmarks:
                    self.assertIn(landmark, parser.tags_seen, f"{page}: Missing <{landmark}>")

                # Every form input must have a matching <label for="..."> or aria-label
                for tag, attrs in parser.inputs:
                    input_id = attrs.get("id")
                    has_label = input_id in parser.labels_for or "aria-label" in attrs
                    self.assertTrue(has_label, f"{page}: <{tag}> missing associated label")

    def test_settings_form_has_fieldsets_and_validation(self):
        content = (ROOT / "settings.html").read_text(encoding="utf-8")
        self.assertIn("<fieldset>", content)
        self.assertIn("<legend>", content)
        self.assertIn("required", content)
        self.assertIn("minlength=", content)
        self.assertIn("aria-describedby=", content)


if __name__ == "__main__":
    unittest.main(verbosity=2)
