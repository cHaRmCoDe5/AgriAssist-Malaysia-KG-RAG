from bs4 import BeautifulSoup


class MainContentExtractor:
    """
    Extract the real main article content from DOA HTML pages.
    Avoids visitor counter, menus, sidebar, footer, and repeated navigation.
    """

    PRIORITY_SELECTORS = [
        ".item-page",
        ".com-content-article",
        ".com-content-article__body",
        ".articleBody",
        ".article-body",
        ".entry-content",
        ".page-content",
        ".contentpaneopen",
        "#content",
        "article",
        "main",
    ]

    BAD_KEYWORDS = [
        "BILANGAN PELAWAT",
        "Jumlah Pelawat",
        "Hari Ini",
        "Minggu Ini",
        "Bulan Ini",
        "Laman Utama",
        "Info Jabatan",
        "Aktiviti & Sumber",
        "IMBAS SAYA",
        "PAUTAN POPULAR",
        "BERITA",
        "SUMBER",
    ]

    GOOD_KEYWORDS = [
        "Skim Pensijilan",
        "myGAP",
        "Pesticide Free",
        "Cara Memohon",
        "Kadar Caj",
        "Proses Pensijilan",
        "Peperiksaan",
        "PA & APA",
        "Kelayakan Calon",
        "Kadar Fi",
        "Pegawai Penghubung",
    ]

    def clean_block_text(self, block):
        return block.get_text("\n", strip=True)

    def score_block(self, block):
        text = self.clean_block_text(block)
        score = len(text)

        for keyword in self.GOOD_KEYWORDS:
            if keyword.lower() in text.lower():
                score += 5000

        for keyword in self.BAD_KEYWORDS:
            if keyword.lower() in text.lower():
                score -= 3000

        return score

    def extract(self, soup: BeautifulSoup):
        candidates = []

        for selector in self.PRIORITY_SELECTORS:
            for block in soup.select(selector):
                text = self.clean_block_text(block)

                if len(text) > 80:
                    candidates.append(block)

        if not candidates:
            for block in soup.find_all(["div", "section", "article", "main"]):
                text = self.clean_block_text(block)

                if len(text) > 150:
                    candidates.append(block)

        if candidates:
            best_block = max(candidates, key=self.score_block)
            return best_block

        body = soup.find("body")
        return body if body else soup


if __name__ == "__main__":
    from pathlib import Path
    from backend.ingestion.smart_cleaner import SmartHTMLCleaner

    test_file = Path("data/raw_html/page_004_index.php_pages_view_1138_mid-396.html")

    html = test_file.read_text(encoding="utf-8", errors="ignore")

    cleaner = SmartHTMLCleaner()
    soup = cleaner.clean(html)

    extractor = MainContentExtractor()
    content = extractor.extract(soup)

    print("=" * 60)
    print(content.get_text("\n", strip=True)[:3000])