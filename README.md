# UDI-Check 🏥🔍

**Data quality checks for medical device master data in hospital procurement.**

UDI-Check is a Python tool that validates and cleans the product master data used by hospital purchasing and materials management. It checks that identifiers are valid, finds duplicates, verifies that UDI data is complete, and warns about batches that are about to expire.

> 🚧 **Status:** work in progress. This is a learning and portfolio project, built step by step (see [Roadmap](#roadmap)).

---

## The problem

Hospitals keep thousands of medical devices in their item master: catheters, implants, wound dressings, syringes. In practice this data is often messy:

- the same product is stored twice under slightly different names (`Catheter 14 Fr` vs. `Cath. 14Fr`)
- product numbers contain typos
- batch numbers or expiry dates are missing
- nobody notices that a batch is about to expire

Since the EU **Medical Device Regulation (MDR, 2017/745)**, every medical device carries a **Unique Device Identification (UDI)**. Health institutions must store the UDI of the implantable class III devices they supply or receive (MDR Art. 27(9)). Clean master data is therefore not just good housekeeping. It is a legal and patient-safety requirement.

## What UDI-Check does

| Feature | Description |
|---|---|
| 📥 **Import** | Read an item master from Excel or CSV |
| ✅ **GTIN validation** | Check product numbers with the GS1 check-digit algorithm (weights 3 and 1, modulo 10) |
| 🧩 **UDI parsing** | Split a GS1 UDI barcode into its parts: `(01)` GTIN, `(11)` production date, `(17)` expiry date, `(10)` batch/lot, `(21)` serial number |
| 👯 **Duplicate detection** | Find exact and fuzzy duplicates, with a similarity score and an explanation |
| 🌐 **Registry lookup** | Compare items with the public **AccessGUDID** database (U.S. National Library of Medicine, free API) |
| 📊 **Quality report** | Traffic-light data quality report, expiry warning list, and an Excel export with suggested corrections |
| 🔗 **FHIR export** *(bonus)* | Export cleaned items as FHIR `Device` resources |

### Example

```
Input:  (01)04012345000016(17)271231(10)LOT2026A(21)SN0042

GTIN           04012345000016   ✅ check digit valid
Expiry date    2027-12-31       ✅ more than 90 days left
Batch / lot    LOT2026A
Serial number  SN0042
```

*(Illustrative example with a made-up number.)*

## Roadmap

Each phase ends with something visible: code, tests, and a short explanation.

- [ ] **Phase 1: GTIN and check digit.** `gtin_is_valid()` plus first tests with pytest
- [ ] **Phase 2: UDI parser.** Split GS1 application identifiers (01), (11), (17), (10), (21)
- [ ] **Phase 3: Test data.** A fictional item master of ~200 products with deliberate errors
- [ ] **Phase 4: Duplicate detection.** Text normalisation and fuzzy matching (rapidfuzz)
- [ ] **Phase 5: AccessGUDID lookup.** REST API, JSON, caching
- [ ] **Phase 6: Report and UI.** Streamlit app: upload Excel → quality report → export
- [ ] **Phase 7: Presentation.** Architecture diagram, demo video, documentation
- [ ] **Bonus: FHIR.** Export as FHIR `Device` resources

## Tech stack

Python 3.11+ · pandas · pytest · rapidfuzz · requests · Streamlit · *(later)* FHIR R4

## Project structure

```
udi_check/
├── src/udi_check/      # the package
│   ├── gtin.py         # GTIN check-digit validation (Phase 1)
│   └── udi.py          # GS1 UDI parser (Phase 2)
├── tests/              # pytest tests
├── data/               # fictional sample data only
├── docs/               # notes, diagrams, screenshots
├── requirements.txt
└── README.md
```

## Getting started

```bash
git clone https://github.com/omarchaouch17/udi_check.git
cd udi_check
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Data notice

This project uses **only fictional, generated data**. It contains no real company, supplier, or patient data.

## Background: why I built this

I study **Medical Informatics** at Hochschule Niederrhein (Krefeld, Germany). Before that, I worked with item master data in purchasing: creating products, fixing wrong numbers, cleaning up duplicates. UDI-Check brings both worlds together. It applies data-quality practice from procurement to a real requirement in hospital IT.

## References

- [GS1 check digit calculation](https://www.gs1.org/services/how-calculate-check-digit-manually)
- [EU MDR 2017/745 (EUR-Lex)](https://eur-lex.europa.eu/eli/reg/2017/745/oj)
- [AccessGUDID API (NLM)](https://accessgudid.nlm.nih.gov/resources/developers)
- [HL7 FHIR Device resource](https://hl7.org/fhir/R4/device.html)

## Author

**Omar Chaouch**, Medical Informatics student · [LinkedIn](https://www.linkedin.com/in/omar-chaouch-5200ba18a)

## License

[MIT](LICENSE)
