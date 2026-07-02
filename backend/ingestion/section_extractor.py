from bs4 import BeautifulSoup


class SectionExtractor:
    """
    Split cleaned main HTML content into section-level documents.
    """

    HEADING_TAGS = ["h1", "h2", "h3", "h4"]
    CONTENT_TAGS = ["p", "li", "table"]

    def extract(self, content: BeautifulSoup):
        sections = []

        current_title = "Introduction"
        current_text = []

        elements = content.find_all(self.HEADING_TAGS + self.CONTENT_TAGS)

        for element in elements:
            if element.name in self.HEADING_TAGS:
                if current_text:
                    sections.append({
                        "title": current_title,
                        "content": "\n".join(current_text).strip()
                    })

                current_title = element.get_text(" ", strip=True)
                current_text = []

            elif element.name == "p":
                text = element.get_text(" ", strip=True)
                if len(text) > 20:
                    current_text.append(text)

            elif element.name == "li":
                text = element.get_text(" ", strip=True)
                if len(text) > 3:
                    current_text.append("• " + text)

            elif element.name == "table":
                table_lines = []

                for row in element.find_all("tr"):
                    cols = [
                        col.get_text(" ", strip=True)
                        for col in row.find_all(["td", "th"])
                    ]

                    if cols:
                        table_lines.append(" | ".join(cols))

                if table_lines:
                    current_text.extend(table_lines)

        if current_text:
            sections.append({
                "title": current_title,
                "content": "\n".join(current_text).strip()
            })

        return sections


if __name__ == "__main__":
    sample_html = """
    <article>
        <h1>myGAP Certification</h1>
        <p>This is the introduction about myGAP certification.</p>

        <h2>Benefits</h2>
        <p>Farmers can improve productivity.</p>
        <p>Farmers can increase export opportunities.</p>

        <h2>How to Apply</h2>
        <ul>
            <li>Fill in the application form.</li>
            <li>Prepare required documents.</li>
            <li>Submit to the Department of Agriculture.</li>
        </ul>

        <h2>Fee</h2>
        <table>
            <tr>
                <th>Service</th>
                <th>Fee</th>
            </tr>
            <tr>
                <td>Certification</td>
                <td>Refer to DOA fee schedule</td>
            </tr>
        </table>
    </article>
    """

    soup = BeautifulSoup(sample_html, "html.parser")

    extractor = SectionExtractor()
    results = extractor.extract(soup)

    for section in results:
        print("=" * 60)
        print("SECTION:", section["title"])
        print(section["content"])