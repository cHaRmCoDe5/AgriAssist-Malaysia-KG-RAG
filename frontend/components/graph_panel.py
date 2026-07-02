from streamlit_agraph import agraph, Node, Edge, Config


def show_graph(graph_results):

    if not graph_results:
        return

    nodes = []
    edges = []

    added = set()

    for item in graph_results:

        main = item["main_topic_en"]
        section = item["section_en"]

        if main not in added:
            nodes.append(
                Node(
                    id=main,
                    label=main,
                    size=35,
                    color="#0F766E"
                )
            )
            added.add(main)

        if section not in added:
            nodes.append(
                Node(
                    id=section,
                    label=section,
                    size=20,
                    color="#16A34A"
                )
            )
            added.add(section)

        edges.append(
            Edge(
                source=main,
                target=section,
                label="HAS_SECTION"
            )
        )

    config = Config(
        width="100%",
        height=450,
        directed=True,
        physics=True,
        hierarchical=False,
        nodeHighlightBehavior=True,
        highlightColor="#F59E0B",
        collapsible=True
    )

    agraph(
        nodes=nodes,
        edges=edges,
        config=config
    )