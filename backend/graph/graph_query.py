import os
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")


class GraphQuery:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            NEO4J_URI,
            auth=(NEO4J_USERNAME, NEO4J_PASSWORD),
        )

    def close(self):
        self.driver.close()

    def get_sections(self, topic: str):
        query = """
        MATCH (main)-[:HAS_SECTION]->(section)
        WHERE
            toLower(main.name_en) CONTAINS toLower($topic)
            OR toLower(main.name_ms) CONTAINS toLower($topic)
            OR toLower(main.name_ta) CONTAINS toLower($topic)
        RETURN
            main.name_en AS main_topic_en,
            main.name_ms AS main_topic_ms,
            main.name_ta AS main_topic_ta,
            labels(main) AS main_type,
            section.name_en AS section_en,
            section.name_ms AS section_ms,
            section.name_ta AS section_ta,
            labels(section) AS section_type
        ORDER BY section_en
        """

        with self.driver.session() as session:
            result = session.run(query, topic=topic)
            return [record.data() for record in result]

    def search_nodes(self, keyword: str):
        query = """
        MATCH (n)
        WHERE
            toLower(n.name_en) CONTAINS toLower($keyword)
            OR toLower(n.name_ms) CONTAINS toLower($keyword)
            OR toLower(n.name_ta) CONTAINS toLower($keyword)
        RETURN
            n.name_en AS name_en,
            n.name_ms AS name_ms,
            n.name_ta AS name_ta,
            n.type AS type,
            labels(n) AS labels
        ORDER BY name_en
        """

        with self.driver.session() as session:
            result = session.run(query, keyword=keyword)
            return [record.data() for record in result]

    def get_all_relationships(self):
        query = """
        MATCH (a)-[r]->(b)
        RETURN
            a.name_en AS source_en,
            a.name_ms AS source_ms,
            a.name_ta AS source_ta,
            labels(a) AS source_type,
            type(r) AS relationship,
            b.name_en AS target_en,
            b.name_ms AS target_ms,
            b.name_ta AS target_ta,
            labels(b) AS target_type
        ORDER BY source_en, target_en
        """

        with self.driver.session() as session:
            result = session.run(query)
            return [record.data() for record in result]


def print_sections(title: str, results: list[dict]):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    if not results:
        print("No results found.")
        return

    for item in results:
        print("Main EN:", item["main_topic_en"])
        print("Main MS:", item["main_topic_ms"])
        print("Main TA:", item["main_topic_ta"])
        print("Main Type:", item["main_type"])
        print("Section EN:", item["section_en"])
        print("Section MS:", item["section_ms"])
        print("Section TA:", item["section_ta"])
        print("Section Type:", item["section_type"])
        print("-" * 70)


def print_nodes(title: str, results: list[dict]):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    if not results:
        print("No results found.")
        return

    for item in results:
        print("Name EN:", item["name_en"])
        print("Name MS:", item["name_ms"])
        print("Name TA:", item["name_ta"])
        print("Type:", item["type"])
        print("Labels:", item["labels"])
        print("-" * 70)


def print_relationships(results: list[dict]):
    print("\n" + "=" * 70)
    print("ALL RELATIONSHIPS")
    print("=" * 70)

    for item in results:
        print(
            f"{item['source_en']} "
            f"--[{item['relationship']}]-> "
            f"{item['target_en']}"
        )


def main():
    graph = GraphQuery()

    try:
        mygap_sections = graph.get_sections("myGAP")
        print_sections("SECTIONS FOR myGAP", mygap_sections)

        pa_apa_sections = graph.get_sections("PA")
        print_sections("SECTIONS FOR PA & APA", pa_apa_sections)

        fee_nodes = graph.search_nodes("fee")
        print_nodes("SEARCH RESULTS FOR fee", fee_nodes)

        eligibility_nodes = graph.search_nodes("eligibility")
        print_nodes("SEARCH RESULTS FOR eligibility", eligibility_nodes)

        all_relationships = graph.get_all_relationships()
        print_relationships(all_relationships)

    finally:
        graph.close()


if __name__ == "__main__":
    main()