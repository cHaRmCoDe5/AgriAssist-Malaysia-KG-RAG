NODE_LABELS = {
    "Certification Scheme": "CertificationScheme",
    "Certification": "CertificationScheme",

    "Application": "Application",

    "Eligibility": "Eligibility",

    "Exam Category": "ExamCategory",

    "Fee": "Fee",

    "Legal Requirement": "Regulation",

    "Regulation": "Regulation",

    "Contact Officer": "ContactOfficer",

    "General Concept": "Section"
}


def get_node_label(entity_type):

    return NODE_LABELS.get(
        entity_type,
        "Section"
    )