from bs4 import BeautifulSoup


class SmartHTMLCleaner:
    REMOVE_TAGS = [
        "script",
        "style",
        "noscript",
        "header",
        "footer",
        "nav",
        "aside",
        "form",
        "iframe",
        "svg",
        "canvas",
    ]

    REMOVE_CLASSES = [
        "menu",
        "navbar",
        "navigation",
        "breadcrumb",
        "sidebar",
        "footer",
        "header",
        "search",
        "social",
        "cookie",
        "popup",
        "modal",
    ]

    def clean(self, html: str):
        soup = BeautifulSoup(html, "html.parser")

        for tag in self.REMOVE_TAGS:
            for item in soup.find_all(tag):
                item.decompose()

        for cls in self.REMOVE_CLASSES:
            for item in soup.find_all(class_=lambda x: x and cls.lower() in x.lower()):
                item.decompose()

        return soup


if __name__ == "__main__":
    sample_html = """
    <html>
        <body>
            <nav>Main menu</nav>
            <main>
                <h1>myGAP</h1>
                <p>This is real article content.</p>
            </main>
            <footer>Footer text</footer>
        </body>
    </html>
    """

    cleaner = SmartHTMLCleaner()
    soup = cleaner.clean(sample_html)

    print("=" * 60)
    print(soup.get_text("\n", strip=True))