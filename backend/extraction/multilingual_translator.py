import json
from pathlib import Path

TRIPLETS_FILE = Path("data/graph_data/triplets.json")
TRIPLETS_MULTI_FILE = Path("data/graph_data/triplets_multilingual.json")


TRANSLATIONS = {
    "SKIM PENSIJILAN myGAP PESTICIDE FREE (myGAP.PF)": {
        "en": "myGAP Pesticide Free Certification Scheme",
        "ta": "myGAP பூச்சிக்கொல்லி இல்லா சான்றிதழ் திட்டம்",
    },
    "Pengenalan": {"en": "Introduction", "ta": "அறிமுகம்"},
    "Kelebihan": {"en": "Benefits", "ta": "நன்மைகள்"},
    "Cara Memohon": {"en": "How to Apply", "ta": "விண்ணப்பிக்கும் முறை"},
    "Kadar Caj Perkhidmatan": {"en": "Service Fee Rate", "ta": "சேவை கட்டண விகிதம்"},
    "Proses Pensijilan": {"en": "Certification Process", "ta": "சான்றிதழ் செயல்முறை"},
    "Sah Laku Sijil & Pembaharuan Sijil": {
        "en": "Certificate Validity and Renewal",
        "ta": "சான்றிதழ் செல்லுபடியாகும் காலம் மற்றும் புதுப்பித்தல்",
    },
    "Senarai Penerima SijilPertanyaan": {
        "en": "Certificate Recipients and Enquiries",
        "ta": "சான்றிதழ் பெற்றவர்கள் மற்றும் விசாரணைகள்",
    },
    "Siapa Yang Perlu Memohon Peperiksaan PA & APA?": {
        "en": "Who Should Apply for the PA and APA Examination?",
        "ta": "PA மற்றும் APA தேர்வுக்கு யார் விண்ணப்பிக்க வேண்டும்?",
    },
    "Perundangan": {"en": "Regulations", "ta": "சட்ட விதிமுறைகள்"},
    "Kelayakan Calon": {"en": "Candidate Eligibility", "ta": "விண்ணப்பதாரர் தகுதி"},
    "Kategori Calon": {"en": "Candidate Category", "ta": "விண்ணப்பதாரர் வகை"},
    "Kadar Fi": {"en": "Fee Rate", "ta": "கட்டண விகிதம்"},
    "Bahan Bacaan Dan Rujukan": {
        "en": "Reading and Reference Materials",
        "ta": "வாசிப்பு மற்றும் குறிப்புப் பொருட்கள்",
    },
    "Permohonan Peperiksaan": {"en": "Examination Application", "ta": "தேர்வு விண்ணப்பம்"},
    "Pegawai Penghubung": {"en": "Contact Officer", "ta": "தொடர்பு அதிகாரி"},
}


def translate_name(name: str) -> dict:
    item = TRANSLATIONS.get(name)

    if item:
        return {
            "ms": name,
            "en": item["en"],
            "ta": item["ta"],
        }

    return {
        "ms": name,
        "en": name,
        "ta": name,
    }


def main():
    triplets = json.loads(TRIPLETS_FILE.read_text(encoding="utf-8"))

    multilingual_triplets = []

    for triplet in triplets:
        subject = translate_name(triplet["subject"])
        object_ = translate_name(triplet["object"])

        multilingual_triplets.append({
            **triplet,

            "subject_ms": subject["ms"],
            "subject_en": subject["en"],
            "subject_ta": subject["ta"],

            "object_ms": object_["ms"],
            "object_en": object_["en"],
            "object_ta": object_["ta"],

            "predicate_ms": triplet["predicate"],
            "predicate_en": triplet["predicate"],
            "predicate_ta": "பிரிவைக் கொண்டுள்ளது",
        })

    TRIPLETS_MULTI_FILE.write_text(
        json.dumps(multilingual_triplets, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    print("Multilingual triplet translation completed.")
    print(f"Triplets translated: {len(multilingual_triplets)}")
    print(f"Saved to: {TRIPLETS_MULTI_FILE}")


if __name__ == "__main__":
    main()