import unittest

from crawl import (
    extract_page_data,
    get_first_paragraph_from_html,
    get_heading_from_html,
    get_images_from_html,
    get_urls_from_html,
    normalize_url,
)


class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        # test url finish with path
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_trailing_slash(self):
        # test url finish with a '/'
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http(self):
        # test http url
        input_url = "http://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_http_trailing_slash(self):
        # test http url finish with a '/'
        input_url = "http://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)


    def test_get_heading_from_html_basic(self):
        input_body = "<html><body><h1>Test Title</h1></body></html>"
        actual = get_heading_from_html(input_body)
        expected = "Test Title"
        self.assertEqual(actual, expected)

    def test_get_heading_from_html_h2(self):
        input_body = "<html><body><h2>Test H2 Title</h2></body></html>"
        actual = get_heading_from_html(input_body)
        expected = "Test H2 Title"
        self.assertEqual(actual, expected)

    def test_get_heading_from_html_no_heading(self):
        input_body = "<html><body><p>No heading here</p></body></html>"
        actual = get_heading_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main_priority(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_main(self):
        input_body = "<html><body><p>Just a paragraph.</p></body></html>"
        actual = get_first_paragraph_from_html(input_body)
        expected = "Just a paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_tags(self):
        input_body = "<html><body><div><span>No paragraphs here.</span></div></body></html>"
        actual = get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = '<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>'
            actual = get_urls_from_html(input_body, input_url)
            expected = ["https://crawler-test.com"]
            self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = (
                '<html><body><a href="/path/one"><span>Boot.dev</span></a></body></html>'
            )
            actual = get_urls_from_html(input_body, input_url)
            expected = ["https://crawler-test.com/path/one"]
            self.assertEqual(actual, expected)

    def test_get_urls_from_html_both(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = '<html><body><a href="/path/one"><span>Boot.dev</span></a><a href="https://other.com/path/one"><span>Boot.dev</span></a></body></html>'
            actual = get_urls_from_html(input_body, input_url)
            expected = ["https://crawler-test.com/path/one", "https://other.com/path/one"]
            self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = '<html><body><img src="https://crawler-test.com/logo.png" alt="Logo"></body></html>'
            actual = get_images_from_html(input_body, input_url)
            expected = ["https://crawler-test.com/logo.png"]
            self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
            actual = get_images_from_html(input_body, input_url)
            expected = ["https://crawler-test.com/logo.png"]
            self.assertEqual(actual, expected)

    def test_get_images_from_html_multiple(self) -> None:
            input_url = "https://crawler-test.com"
            input_body = '<html><body><img src="/logo.png" alt="Logo"><img src="https://cdn.boot.dev/banner.jpg"></body></html>'
            actual = get_images_from_html(input_body, input_url)
            expected = [
                "https://crawler-test.com/logo.png",
                "https://cdn.boot.dev/banner.jpg",
            ]
            self.assertEqual(actual, expected)


    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)
    def test_extract_page_data_no_heading(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_no_paragraph(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_multiple_links_and_images(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>First paragraph.</p>
            <a href="/link1">Link 1</a>
            <a href="https://other.com/link2">Link 2</a>
            <img src="/image1.jpg" alt="Image 1">
            <img src="https://cdn.boot.dev/image2.png">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "First paragraph.",
            "outgoing_links": [
                "https://crawler-test.com/link1",
                "https://other.com/link2",
            ],
            "image_urls": [
                "https://crawler-test.com/image1.jpg",
                "https://cdn.boot.dev/image2.png",
            ],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_multiple_paragraphs(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>First paragraph here.</p>
            <p>Second paragraph here.</p>
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "First paragraph here.",
            "outgoing_links": [],
            "image_urls": [],
        }
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()
