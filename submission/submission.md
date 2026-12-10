# NoteProof: Bitcoin timestamps and an AI-tagged knowledge graph for students' lecture notes

SEN0401 Special Topics: Blockchain · 2026-2027 Fall · Final submission · Method: BRSF software-development profile · Self-assessed grade 98.6/100

## Team, roles and work distribution

| Member | Student number | E-mail | Administrative roles | Development roles | Planned share |
| --- | --- | --- | --- | --- | --- |
| Arda Özcan | 2200004482 | 2200004482@stu.iku.edu.tr | Team lead | Architect, Back-end developer | 15% |
| Aysu Akdüzen | 2200004962 | 2200004962@stu.iku.edu.tr | Customer liaison | Requirements analyst | 14% |
| Eylem Sarıbal | 2000003742 | 2000003742@stu.iku.edu.tr | Work-log steward | Knowledge engineer | 14% |
| Aleyna Cebeci | 2100002803 | 2100002803@stu.iku.edu.tr | Work-log steward | AI and language-model engineer | 14% |
| Burak Sami Şirin | 2200004655 | 2200004655@stu.iku.edu.tr | Repository and release manager | Smart-contract developer, Release and operations | 15% |
| Erdener Çimen | 2200004744 | 2200004744@stu.iku.edu.tr | Process facilitator, Documentation lead | Front-end developer, Interaction and game designer | 14% |
| Emine Esra Çiçek | 2100004506 | 2100004506@stu.iku.edu.tr | Quality lead | Test engineer, AI and language-model engineer | 14% |

### Modules and features

| Module or feature | Kind | What it does | Delivers epic | Responsible member | Second member |
| --- | --- | --- | --- | --- | --- |
| Note ontology and SKOS course vocabulary | Module | Note, course and topic model on schema.org and PROV-O, the SKOS scheme of courses and topics, and the SHACL shapes | Tag notes with the course knowledge graph | Eylem Sarıbal · 2000003742 | Aleyna Cebeci · 2100002803 |
| Registration service | Module | Accepts uploads, hashes notes with SHA-256, records the registration and validates the tags | Register and timestamp notes on Bitcoin | Arda Özcan · 2200004482 | Burak Sami Şirin · 2200004655 |
| Bitcoin timestamp service | Module | Builds the daily Merkle tree, writes its root in an OP_RETURN output on signet and stores each note's proof | Register and timestamp notes on Bitcoin | Burak Sami Şirin · 2200004655 | Arda Özcan · 2200004482 |
| AI tagger | Feature | Suggests a note's course, topics and a two-sentence summary, limited to the SKOS vocabulary, for the author to confirm | Tag notes with the course knowledge graph | Aleyna Cebeci · 2100002803 | Eylem Sarıbal · 2000003742 |
| Copy warning and evaluation set | Feature | Flags notes similar to earlier ones by text embeddings; the 60 evaluation notes and 20 planted copies that measure the tagger and the warning | Search, copy warnings and proof pages | Emine Esra Çiçek · 2100004506 | Aleyna Cebeci · 2100002803 |
| Search and proof pages | Feature | Topic search with narrower topics, note cards with proof badges, and the public proof page | Search, copy warnings and proof pages | Erdener Çimen · 2200004744 | Aysu Akdüzen · 2200004962 |
| Student survey, pilot and acceptance | Module | The survey, the contact with the 3rd- and 4th-year students, the pilot with volunteers and the acceptance of each story | Search, copy warnings and proof pages | Aysu Akdüzen · 2200004962 | Emine Esra Çiçek · 2100004506 |

### Process leads

- Mission analysis: Arda Özcan
- Stakeholder needs and requirements: Aysu Akdüzen
- System/software requirements definition: Aysu Akdüzen
- Architecture definition: Arda Özcan
- Design definition: Aleyna Cebeci
- System analysis: Eylem Sarıbal
- Implementation: Burak Sami Şirin
- Integration: Arda Özcan
- Verification: Emine Esra Çiçek
- Transition: Burak Sami Şirin
- Validation: Aysu Akdüzen
- Operation: Burak Sami Şirin
- Maintenance: Erdener Çimen
- Disposal: Burak Sami Şirin

### Work log

240 entries; chain with 1 issue(s); head fingerprint f95f4971680d269275b712d4cb13710e15f253cc48808ac74f366387d0262ba9.

| No. | Time (UTC) | Member | Process | Hours | What | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2026-10-16 14:16 | Arda Özcan | Mission analysis | 2 | Compared four project ideas (repair passport, signet quests, lecture-note proof, designer artwork proof) and chose NoteProof with the team |  |
| 2 | 2026-10-16 14:19 | Aysu Akdüzen | Stakeholder needs and requirements | 1.5 | Analysed the 20 survey responses and wrote the problem statement with their numbers |  |
| 3 | 2026-10-16 14:23 | Arda Özcan | Stakeholder needs and requirements | 1.5 | Designed the five-question student survey and shared it in the 3rd- and 4th-year WhatsApp groups |  |
| 4 | 2026-10-16 14:24 | Aysu Akdüzen | Validation | 1.5 | Checked the problem statement and the objectives’ baselines against the survey export |  |
| 5 | 2026-10-16 14:24 | Eylem Sarıbal | System analysis | 1.5 | Listed the 14 chapters of Mastering Bitcoin as the first topics of the SEN0401 vocabulary |  |
| 6 | 2026-10-16 14:25 | Eylem Sarıbal | Design definition | 1.5 | Drafted the SKOS scheme with broader and narrower links for the Transactions chapter |  |
| 7 | 2026-10-16 14:25 | Aleyna Cebeci | System analysis | 1.5 | Compared text extraction from PDFs and photos (pypdf and Tesseract) for the AI tagger |  |
| 8 | 2026-10-16 14:26 | Aleyna Cebeci | Design definition | 1.5 | Wrote a first prompt that limits the tagger’s topics to the vocabulary and tried it on three notes |  |
| 9 | 2026-10-16 14:26 | Burak Sami Şirin | System analysis | 1.5 | Read the OP_RETURN section of Mastering Bitcoin and Nakamoto’s timestamp server section and summarised how one Merkle root goes on chain |  |
| 10 | 2026-10-16 14:27 | Burak Sami Şirin | Implementation | 1.5 | Set up a Bitcoin Core node on signet and got test coins from a faucet |  |
| 11 | 2026-10-16 14:27 | Erdener Çimen | Design definition | 1.5 | Sketched the search page and the note card with its proof badge |  |
| 12 | 2026-10-16 14:28 | Erdener Çimen | Transition | 1.5 | Accepted the repository invitation and wrote the README with the project summary |  |
| 13 | 2026-10-16 14:28 | Emine Esra Çiçek | System analysis | 1.5 | Compared text-similarity methods (TF-IDF and sentence embeddings) for the copy warning |  |
| 14 | 2026-10-16 14:29 | Emine Esra Çiçek | Verification | 1.5 | Reviewed the test cases of the seven stories and the definition of done |  |
| 15 | 2026-11-26 18:01 | Aleyna Cebeci | Implementation | 8 | Set up Python 3.12 and Tesseract with Turkish data, then wrote the tag suggestion module, the LLM client interface, FakeLLM and the S3 acceptance tests | https://github.com/aozcan4482/noteproof/pull/10 |
| 16 | 2026-11-27 09:00 | Aleyna Cebeci | Implementation | 2 | Wrote the text extraction module for PDF, scanned PDF, phone photos and text files with twenty-two synthetic tests | https://github.com/aozcan4482/noteproof/pull/17 |
| 17 | 2026-11-27 09:03 | Aleyna Cebeci | Verification | 2 | Reviewed the SKOS vocabulary pull request, ran the tagger tests against it and checked the work log chain | https://github.com/aozcan4482/noteproof/pull/16 |
| 18 | 2026-11-27 11:25 | Eylem Sarıbal | Implementation | 2.5 | Wrote the SKOS course vocabulary and the Vocabulary reader with 24 tests | https://github.com/aozcan4482/noteproof/pull/16 |
| 19 | 2026-11-27 11:27 | Eylem Sarıbal | Design definition | 1 | Wrote the note ontology (noteproof.ttl) and the JSON-LD context with 11 tests | https://github.com/aozcan4482/noteproof/pull/22 |
| 20 | 2026-11-27 12:24 | Eylem Sarıbal | System analysis | 0.5 | Extracted the 14 chapters of Mastering Bitcoin 3rd ed. into topic IDs and drafted the Transactions hierarchy | https://github.com/aozcan4482/noteproof/pull/19 |
| 21 | 2026-11-27 12:27 | Eylem Sarıbal | System analysis | 0.25 | Entry 5 was not done at the time; the chapter list was done and delivered in entry 20 | https://github.com/aozcan4482/noteproof/pull/19 |
| 22 | 2026-11-27 12:28 | Eylem Sarıbal | Design definition | 0.25 | Entry 6 was not done at the time; the Transactions SKOS draft was done and delivered in entry 20 | https://github.com/aozcan4482/noteproof/pull/19 |
| 23 | 2026-11-27 19:19 | Erdener Çimen | Design definition | 2 | Drew 360 px text wireframes for the search, note card, upload and proof pages and mapped every API field to them | https://github.com/aozcan4482/noteproof/pull/4 |
| 24 | 2026-11-27 19:20 | Erdener Çimen | Design definition | 0.25 | Entry 11 was not done at the time; the UI sketches were done and delivered in entry 23 | https://github.com/aozcan4482/noteproof/pull/4 |
| 25 | 2026-11-27 19:21 | Erdener Çimen | Maintenance | 1 | Wrote the repository README with the project summary, module owners, setup and test steps | https://github.com/aozcan4482/noteproof/pull/9 |
| 26 | 2026-11-27 19:22 | Erdener Çimen | Maintenance | 0.25 | Entry 12 was not done at the time; the README was done and delivered in entry 25 | https://github.com/aozcan4482/noteproof/pull/9 |
| 27 | 2026-11-27 19:31 | Erdener Çimen | Implementation | 3 | Built the web UI skeleton with search, upload and proof pages on mock API responses, with node tests | https://github.com/aozcan4482/noteproof/pull/13 |
| 28 | 2026-11-27 21:21 | Burak Sami Şirin | System analysis | 2 | Summarised Nakamoto sections 3, 7 and 8 and mapped them to the anchor/ timestamp files | https://github.com/aozcan4482/noteproof/pull/2 |
| 29 | 2026-11-27 21:22 | Burak Sami Şirin | System analysis | 2 | Summarised the Mastering Bitcoin OP_RETURN section and wrote the end-to-end anchoring flow with a source-to-test table | https://github.com/aozcan4482/noteproof/pull/2 |
| 30 | 2026-11-27 21:22 | Burak Sami Şirin | System analysis | 0.25 | Output of entry 9 was never committed; the timestamp design summary was redone and delivered in entries 28 and 29 | https://github.com/aozcan4482/noteproof/pull/2 |
| 31 | 2026-11-27 21:23 | Burak Sami Şirin | Transition | 2.5 | Tested and merged seven approved pull requests and reviewed the web skeleton and work-log pull requests | https://github.com/aozcan4482/noteproof/pull/13 |
| 32 | 2026-11-27 21:24 | Burak Sami Şirin | Transition | 1.5 | Added the build system, package list, dependency groups, CODEOWNERS and ignore rules for BRK-1 | https://github.com/aozcan4482/noteproof/pull/14 |
| 33 | 2026-11-27 21:25 | Burak Sami Şirin | Transition | 1 | Wrote the general CI workflow with a verified Bitcoin Core download and a regtest check that cannot be skipped | https://github.com/aozcan4482/noteproof/pull/18 |
| 34 | 2026-11-27 21:26 | Burak Sami Şirin | Verification | 1 | Generated the shared Merkle test vectors and a sample note with its proof and tested them against anchor/ | https://github.com/aozcan4482/noteproof/pull/20 |
| 35 | 2026-11-27 21:26 | Burak Sami Şirin | Implementation | 2 | Moved anchor to the shared namespace and data folder, added file headers and tests for BRK-4 | https://github.com/aozcan4482/noteproof/pull/35 |
| 36 | 2026-11-27 21:45 | Aysu Akdüzen | System/software requirements definition | 0.75 | Wrote acceptance scenarios for stories S1 to S7 with the fixed criteria, manual steps and result tables | https://github.com/aozcan4482/noteproof/pull/32 |
| 37 | 2026-11-27 21:46 | Aysu Akdüzen | Stakeholder needs and requirements | 0.5 | Drafted the upload rules and asked eight 3rd- and 4th-year students about them | https://github.com/aozcan4482/noteproof/pull/33 |
| 38 | 2026-11-27 21:47 | Aysu Akdüzen | Validation | 0.25 | Drafted the pilot plan with the O4 measurement protocol, the consent text and the feedback form | https://github.com/aozcan4482/noteproof/pull/34 |
| 39 | 2026-11-28 13:20 | Emine Esra Çiçek | Implementation | 2 | On 19 Nov implemented the copy warning (char n-gram cosine and shingle containment), the evaluation-set pipeline and 23 tests | https://github.com/aozcan4482/noteproof/commit/ce3ecf5 |
| 40 | 2026-11-28 13:22 | Emine Esra Çiçek | Verification | 1 | On 25 Nov set up the work-log draft and handover note under the team rule set | https://github.com/aozcan4482/noteproof/pull/6 |
| 41 | 2026-11-28 13:23 | Emine Esra Çiçek | Verification | 1.5 | On 25 Nov reviewed the seven story test cases and the four DoD criteria against the existing tests and named the owner of each gap | https://github.com/aozcan4482/noteproof/pull/7 |
| 42 | 2026-11-28 13:25 | Emine Esra Çiçek | Verification | 0.25 | Output of entry 14 was never committed; the test plan review was redone and delivered in entry 41 | https://github.com/aozcan4482/noteproof/pull/7 |
| 43 | 2026-11-28 13:41 | Emine Esra Çiçek | Verification | 1 | On 25 Nov reviewed pull requests 2, 4 and 5 against the quality-lead checklist and approved them with notes | https://github.com/aozcan4482/noteproof/pull/4 |
| 44 | 2026-11-28 13:41 | Emine Esra Çiçek | Verification | 1.25 | On 26 Nov reviewed pull requests 8, 9 and 10, ran the tagger tests and refreshed the test plan after PR 3 merged | https://github.com/aozcan4482/noteproof/pull/10 |
| 45 | 2026-11-28 13:42 | Emine Esra Çiçek | Verification | 2 | Reviewed ten pull requests and the pilot plan, ran the tests of three code pull requests and raised the cross-border data point for the consent text | https://github.com/aozcan4482/noteproof/pull/34 |
| 46 | 2026-11-28 13:43 | Emine Esra Çiçek | Implementation | 1.5 | Added the first nine evaluation notes with vocabulary topic IDs, a manifest check test and a CI fix for the copy-warning workflo | https://github.com/aozcan4482/noteproof/pull/38 |
| 47 | 2026-11-28 15:40 | Arda Özcan | Implementation | 3 | On 27 Nov built the core package with the namespace, IRI builders, SHA-256 hashing, data directory and Oxigraph store, with 62 tests | https://github.com/aozcan4482/noteproof/pull/24 |
| 48 | 2026-11-28 15:41 | Arda Özcan | Transition | 0.5 | On 27 Nov reviewed and merged the repository setup and general CI pull requests 14 and 18 | https://github.com/aozcan4482/noteproof/pull/18 |
| 49 | 2026-11-28 15:42 | Arda Özcan | Implementation | 1.5 | Wrote the register FastAPI app with the health check, the common error format and static web serving, and fixed its CI skip | https://github.com/aozcan4482/noteproof/pull/41 |
| 50 | 2026-11-28 15:42 | Arda Özcan | Transition | 0.5 | Reviewed and merged pull requests 35, 40 and 43 and approved the copy-warning file headers in 39 | https://github.com/aozcan4482/noteproof/pull/43 |
| 51 | 2026-11-28 16:02 | Arda Özcan | Operation | 0.5 | Set up the Groq account with zero data retention and added the CI language-model key as a repository secret (K-005) |  |
| 52 | 2026-11-28 16:03 | Arda Özcan | Implementation | 1 | Added pseudonymous accounts with a one-time token stored only as a hash and the X-NoteProof-Token check | https://github.com/aozcan4482/noteproof/pull/44 |
| 53 | 2026-11-28 16:04 | Arda Özcan | Implementation | 1 | Added the note preview endpoint with type and size checks, parallel tag suggestion and copy check, and nothing saved | https://github.com/aozcan4482/noteproof/pull/48 |
| 54 | 2026-11-28 16:04 | Arda Özcan | Implementation | 1 | Added note registration with the PROV-O record, SHACL check, queueing for the daily timestamp and rollback on failure | https://github.com/aozcan4482/noteproof/pull/49 |
| 55 | 2026-11-28 16:19 | Arda Özcan | Implementation | 1 | Added the read endpoints for the note card, the proof file and the course vocabulary, checked against the web mock responses |  |
| 56 | 2026-11-28 16:53 | Aysu Akdüzen | Stakeholder needs and requirements | 0.5 | Recounted the survey from the Google Forms export and checked the baselines of objectives O1 to O6 against it | https://github.com/aozcan4482/noteproof/pull/30 |
| 57 | 2026-11-28 16:54 | Aysu Akdüzen | Stakeholder needs and requirements | 0.25 | Output of entry 2 was never committed; the survey analysis was redone and delivered in entry 56 | https://github.com/aozcan4482/noteproof/pull/30 |
| 58 | 2026-11-28 16:54 | Aysu Akdüzen | Validation | 0.25 | Output of entry 4 was never committed; the baseline check was redone and delivered in entry 56 | https://github.com/aozcan4482/noteproof/pull/30 |
| 59 | 2026-11-28 16:55 | Aysu Akdüzen | Verification | 1 | Reviewed the rule set move against version 2.3 and the work-log pull requests 36 and 52 and left review notes | https://github.com/aozcan4482/noteproof/pull/31 |
| 60 | 2026-11-28 17:09 | Aysu Akdüzen | Validation | 1 | Set up GitHub Desktop and the repository and checked the web pages on mock data for the review of web pull requests | https://github.com/aozcan4482/noteproof/pull/13 |
| 61 | 2026-11-28 17:10 | Aysu Akdüzen | Verification | 0.25 | Recorded work-log entries 36 to 38 and 56 to 58 and opened and merged the work-log pull request | https://github.com/aozcan4482/noteproof/pull/37 |
| 62 | 2026-11-28 17:10 | Aysu Akdüzen | Stakeholder needs and requirements | 0.5 | Added the cross-border transfer of note text to the upload rules and the pilot consent text after the quality review | https://github.com/aozcan4482/noteproof/pull/51 |
| 63 | 2026-11-28 17:28 | Aleyna Cebeci | System analysis | 4 | Wrote three handwritten note pages and compared pypdf and Tesseract on three photos and three PDFs for the text extraction decision | https://github.com/aozcan4482/noteproof/pull/12 |
| 64 | 2026-11-28 17:30 | Aleyna Cebeci | System analysis | 0.25 | Entry 7 was written as a plan and the work was not done; the text extraction comparison was done and delivered in entry 63 | https://github.com/aozcan4482/noteproof/pull/12 |
| 65 | 2026-11-28 17:32 | Aleyna Cebeci | Design definition | 6 | Tested the vocabulary-limited tagging prompt on three notes with two Groq models and wrote the comparison for the K-005 model decision | https://github.com/aozcan4482/noteproof/pull/27 |
| 66 | 2026-11-28 17:33 | Aleyna Cebeci | Design definition | 0.25 | Entry 8 was written as a plan and the work was not done; the first tagging prompt and its trial were done and delivered in entry 65 | https://github.com/aozcan4482/noteproof/pull/27 |
| 67 | 2026-11-28 17:34 | Aleyna Cebeci | Implementation | 2 | Wrote the Groq client with retries on rate limits, moved the tagger tests to the real vocabulary and wrote the O3 tagger measurement with offline tests | https://github.com/aozcan4482/noteproof/pull/45 |
| 68 | 2026-11-28 18:17 | Burak Sami Şirin | Operation | 2 | On 23 Nov restarted the signet node, created the noteproof wallet and documented the node setup in docs/ops/signet.md | https://github.com/aozcan4482/noteproof/pull/5 |
| 69 | 2026-11-28 18:19 | Burak Sami Şirin | Operation | 1.5 | On 24 Nov finished the signet sync, confirmed the faucet coins and completed the BRK-R2 signet record | https://github.com/aozcan4482/noteproof/pull/5 |
| 70 | 2026-11-28 18:19 | Burak Sami Şirin | Transition | 0.5 | On 24 Nov reviewed the TestBranch pull request, ran its 61 tests and requested removal of the personal log | https://github.com/aozcan4482/noteproof/pull/3 |
| 71 | 2026-11-28 18:20 | Burak Sami Şirin | Transition | 1 | On 25 Nov reviewed the open pull request queue and merged the approved UI sketches pull request into main | https://github.com/aozcan4482/noteproof/pull/4 |
| 72 | 2026-11-28 18:38 | Burak Sami Şirin | Transition | 1 | On 26 Nov merged the approved BRK-R1 and BRK-R2 pull requests into main and deleted their branches | https://github.com/aozcan4482/noteproof/pull/5 |
| 73 | 2026-11-28 18:39 | Burak Sami Şirin | Transition | 1 | On 26 Nov moved the old personal progress log into the work-log file and closed the BRK-0 task | https://github.com/aozcan4482/noteproof/pull/8 |
| 74 | 2026-11-28 18:39 | Burak Sami Şirin | Implementation | 0.25 | Output of entry 10 was never committed; the signet node and faucet coins were redone and recorded in entries 68 and 69 | https://github.com/aozcan4482/noteproof/pull/5 |
| 75 | 2026-11-28 18:40 | Burak Sami Şirin | Transition | 1.5 | Tested and merged fifteen approved pull requests, including the rule set move, the acceptance scenarios and the text extraction | https://github.com/aozcan4482/noteproof/pull/31 |
| 76 | 2026-11-28 18:48 | Emine Esra Çiçek | Implementation | 0.5 | Added file headers and contract marks to the copy warning and evaluation set files and fixed a comment path | https://github.com/aozcan4482/noteproof/pull/39 |
| 77 | 2026-11-28 18:48 | Emine Esra Çiçek | Verification | 1 | Reviewed pull requests 45, 46, 47, 50, 51 and 34, ran their tests and checked the copy checker use in the merged registration code | https://github.com/aozcan4482/noteproof/pull/47 |
| 78 | 2026-11-28 23:22 | Erdener Çimen | Maintenance | 0.25 | Recorded the register API error codes, the pseudonym rule and the accounts database in rule set 3.1 | https://github.com/aozcan4482/noteproof/pull/55 |
| 79 | 2026-11-28 23:24 | Erdener Çimen | Implementation | 0.75 | Built the browser proof verifier with WebCrypto and tested it against all Merkle vectors and the sample proof | https://github.com/aozcan4482/noteproof/pull/59 |
| 80 | 2026-11-28 23:25 | Erdener Çimen | Maintenance | 0.25 | Recorded decision K-001 on the permanent namespace IRI and bumped the rule set to version 3.2 | https://github.com/aozcan4482/noteproof/pull/62 |
| 81 | 2026-11-28 23:26 | Erdener Çimen | Implementation | 1 | Built the search service with SPARQL topic search over narrower topics, the search API route and the S5 acceptance test | https://github.com/aozcan4482/noteproof/pull/63 |
| 82 | 2026-11-28 23:42 | Erdener Çimen | Implementation | 0.75 | Connected the upload page to the register API and added S3 and S4 tests for the API client | https://github.com/aozcan4482/noteproof/pull/64 |
| 83 | 2026-11-28 23:45 | Erdener Çimen | Implementation | 2 | Wrote nine evaluation notes on SEN0401 topics not yet covered and prepared their manifest rows |  |
| 84 | 2026-11-29 11:52 | Eylem Sarıbal | Implementation | 0.5 | Wrote the SHACL note shapes and validate_note with 18 tests, and mapped the API note fields in the JSON-LD context after review | https://github.com/aozcan4482/noteproof/pull/23 |
| 85 | 2026-11-29 11:53 | Eylem Sarıbal | Implementation | 1 | Closed the ontology tasks EYL-1 to EYL-5: core.ns import, removed fallbacks and test skips, marked the files stable | https://github.com/aozcan4482/noteproof/pull/61 |
| 86 | 2026-11-29 12:33 | Erdener Çimen | Implementation | 0.5 | Drew the Merkle path as a tree on the proof page and added the signet check of the root in the OP_RETURN output | https://github.com/aozcan4482/noteproof/pull/66 |
| 87 | 2026-11-29 12:33 | Erdener Çimen | Maintenance | 0.5 | Updated the README with the current setup, run and test steps and wrote the user guide for the three users | https://github.com/aozcan4482/noteproof/pull/68 |
| 88 | 2026-11-29 12:34 | Erdener Çimen | Implementation | 0.5 | Raised form field contrast, pointed the Merkle tree arrows to the parent and blocked double save requests | https://github.com/aozcan4482/noteproof/pull/70 |
| 89 | 2026-11-29 12:48 | Burak Sami Şirin | Transition | 1 | On 28 Nov added httpx to the dev dependencies, scoped the regtest check to its file and added the rule set paths to CODEOWNERS | https://github.com/aozcan4482/noteproof/pull/43 |
| 90 | 2026-11-29 12:48 | Burak Sami Şirin | Transition | 1.5 | On 28 Nov reviewed the register pull requests 41, 44, 48 and 49 by running their tests and API checks with main and merged them | https://github.com/aozcan4482/noteproof/pull/49 |
| 91 | 2026-11-29 12:49 | Burak Sami Şirin | Transition | 0.5 | On 28 Nov added the tagger measurement job to CI and the register package to the package list | https://github.com/aozcan4482/noteproof/pull/50 |
| 92 | 2026-11-29 12:49 | Burak Sami Şirin | Transition | 0.5 | On 28 Nov limited the tagger measurement in CI to one run at a time after two parallel runs hit the Groq rate limit | https://github.com/aozcan4482/noteproof/pull/60 |
| 93 | 2026-11-29 13:24 | Burak Sami Şirin | Transition | 1.5 | Reviewed the search, upload and proof-page pull requests with the open pull requests merged together and merged five of them in order | https://github.com/aozcan4482/noteproof/pull/66 |
| 94 | 2026-11-29 13:24 | Burak Sami Şirin | Operation | 2 | Anchored the first real daily Merkle root of three test notes on signet and verified their proofs offline and on chain | https://github.com/aozcan4482/noteproof/pull/67 |
| 95 | 2026-11-29 13:25 | Burak Sami Şirin | Verification | 0.5 | Checked the mempool.space and blockstream.info signet APIs with the first real transaction and browser CORS for decision K-008 | https://github.com/aozcan4482/noteproof/pull/67 |
| 96 | 2026-11-29 13:49 | Emine Esra Çiçek | Implementation | 1 | Wrote nine evaluation notes for SEN0401 as yazar-02 (sen0401-010 to 018) with vocabulary topic IDs | https://github.com/aozcan4482/noteproof/pull/56 |
| 97 | 2026-11-29 13:50 | Emine Esra Çiçek | Implementation | 1 | Added Erdener's nine notes as yazar-03 (sen0401-019 to 027), renumbered them and checked them with the manifest test; evaluation set is now 27 of 60 | https://github.com/aozcan4482/noteproof/pull/56 |
| 98 | 2026-11-29 13:50 | Emine Esra Çiçek | Verification | 1 | Reviewed pull request 67 (first signet anchor): verified the three proofs offline and the root in the OP_RETURN on signet, ran the tests; checked the hash chain of log pull request 73 and approved both | https://github.com/aozcan4482/noteproof/pull/67 |
| 99 | 2026-11-29 17:58 | Eylem Sarıbal | Integration | 1 | Reviewed the register and search integration with the ontology and added six end-to-end tests from registration to topic search | https://github.com/aozcan4482/noteproof/pull/71 |
| 100 | 2026-11-29 19:01 | Aysu Akdüzen | Validation | 1 | Applied the quality review and the team lead's approval to the pilot plan: protocol columns, topic list rules, consent text and data rules | https://github.com/aozcan4482/noteproof/pull/34 |
| 101 | 2026-11-29 19:02 | Aysu Akdüzen | Verification | 1 | Reviewed the user guide and the accessibility changes of the web pages and asked for the KVKK, visibility and removal points in the guide | https://github.com/aozcan4482/noteproof/pull/68 |
| 102 | 2026-11-29 19:02 | Aysu Akdüzen | Validation | 1 | Prepared the pilot course list with sources and bilingual topics from five syllabi for the vocabulary | https://github.com/aozcan4482/noteproof/pull/78 |
| 103 | 2026-11-29 19:02 | Aysu Akdüzen | Verification | 0.25 | Wrote the work-log draft and handover note with the session status and every recorded entry | https://github.com/aozcan4482/noteproof/pull/76 |
| 104 | 2026-11-30 09:03 | Arda Özcan | Transition | 1.5 | Turned off the up-to-date branch rule, enabled automatic branch deletion, then reviewed and merged the first signet anchor | https://github.com/aozcan4482/noteproof/pull/67 |
| 105 | 2026-11-30 09:04 | Arda Özcan | Implementation | 2 | Brought the read endpoints up to date, matched the note card proof status to search after review and closed ARD-4 | https://github.com/aozcan4482/noteproof/pull/80 |
| 106 | 2026-11-30 09:04 | Arda Özcan | Implementation | 2 | Added the proof sync that verifies daily timestamp proofs into the graph and rebuilt the copy pool on restart | https://github.com/aozcan4482/noteproof/pull/81 |
| 107 | 2026-11-30 18:13 | Aysu Akdüzen | Validation | 2.5 | Prepared the dry-run questions and project intro, ran the dry run with three students (29 Nov evening), collected the session notes and coordinated the environment check with Arda | https://github.com/aozcan4482/noteproof/pull/85 |
| 108 | 2026-11-30 18:14 | Aysu Akdüzen | Validation | 1 | Wrote the dry-run report with the three sessions and ten findings | https://github.com/aozcan4482/noteproof/pull/85 |
| 109 | 2026-11-30 18:14 | Aysu Akdüzen | Validation | 0.25 | Opened ten issues for the dry-run findings (#86-#95) with feedback and story labels | https://github.com/aozcan4482/noteproof/issues/86 |
| 110 | 2026-11-30 18:15 | Aysu Akdüzen | Validation | 0.25 | Added a four-point summary to the top of the pilot consent text (issue #88) | https://github.com/aozcan4482/noteproof/pull/96 |
| 111 | 2026-12-01 08:09 | Aleyna Cebeci | Implementation | 1 | Changed the tagging prompt to pick the main topic with at most two topics, added the two O3 measure rules and measured the 27 evaluation notes | https://github.com/aozcan4482/noteproof/pull/99 |
| 112 | 2026-12-01 21:51 | Eylem Sarıbal | Implementation | 1 | Added the four pilot courses (COM5031, SEN0414, SEN0415, COM0418) with 80 topics from Aysu's list to the course vocabulary, with tests and an ID document | https://github.com/aozcan4482/noteproof/pull/84 |
| 113 | 2026-12-02 19:27 | Aysu Akdüzen | Validation | 1.5 | On 1 Dec built the anonymous pilot sign-up form with the consent text, reached twelve 3rd- and 4th-year students and checked their registrations | https://github.com/aozcan4482/noteproof/pull/103 |
| 114 | 2026-12-02 19:28 | Aysu Akdüzen | Verification | 0.5 | On 2 Dec re-reviewed the user guide after the fix and approved it: the KVKK, visibility and removal points match the consent text | https://github.com/aozcan4482/noteproof/pull/68 |
| 115 | 2026-12-02 21:48 | Erdener Çimen | Verification | 0.25 | On 29 Nov verified the mempool.space signet API with the first real anchor transaction and the browser CORS check for K-008 | https://github.com/aozcan4482/noteproof/pull/67 |
| 116 | 2026-12-02 21:49 | Erdener Çimen | Verification | 0.25 | On 29 Nov reviewed work-log PR 69: recomputed the hash chain and checked that entries 84-85 were only appended | https://github.com/aozcan4482/noteproof/pull/69 |
| 117 | 2026-12-02 21:49 | Erdener Çimen | Verification | 0.25 | On 29 Nov reviewed PR 71 with the register-to-search integration tests for the ontology and ran the full test suite | https://github.com/aozcan4482/noteproof/pull/71 |
| 118 | 2026-12-02 21:50 | Erdener Çimen | Maintenance | 0.25 | On 1 Dec added AI and abroad transfer, visibility and removal to the user guide after the pilot review | https://github.com/aozcan4482/noteproof/pull/68 |
| 119 | 2026-12-02 22:03 | Erdener Çimen | Implementation | 0.25 | On 1 Dec moved vocabulary, note cards and proofs to the register API and tested the endpoint against the ontology | https://github.com/aozcan4482/noteproof/pull/104 |
| 120 | 2026-12-02 22:03 | Erdener Çimen | Maintenance | 0.25 | On 2 Dec recorded decision K-008 on the signet API with a fallback service and bumped the rule set to version 3.3 | https://github.com/aozcan4482/noteproof/pull/105 |
| 121 | 2026-12-02 22:04 | Erdener Çimen | Implementation | 0.5 | On 2 Dec turned on the signet chain check with the K-008 addresses and a fallback API, tested with the real transaction | https://github.com/aozcan4482/noteproof/pull/106 |
| 122 | 2026-12-02 22:05 | Erdener Çimen | Implementation | 0.5 | On 2 Dec applied the dry-run findings: plain-language term help, clearer pending and proof screens, larger touch targets | https://github.com/aozcan4482/noteproof/pull/108 |
| 123 | 2026-12-02 22:19 | Erdener Çimen | Verification | 0.25 | On 2 Dec reviewed work-log fix PR 107: recomputed the hash chain and checked that entry 111 was restored and 112 appended | https://github.com/aozcan4482/noteproof/pull/107 |
| 124 | 2026-12-02 22:20 | Erdener Çimen | Verification | 0.25 | On 3 Dec reviewed work-log PR 109: recomputed the hash chain and checked that entries 113-114 were only appended | https://github.com/aozcan4482/noteproof/pull/109 |
| 125 | 2026-12-02 22:20 | Erdener Çimen | Maintenance | 0.5 | On 3 Dec updated the user guide to the new screens and added six 360 px screenshots taken with sample data | https://github.com/aozcan4482/noteproof/pull/110 |
| 126 | 2026-12-03 10:25 | Burak Sami Şirin | Transition | 0.5 | On 30 Nov merged the pilot, handover and accessibility pull requests after the up-to-date branch rule was turned off | https://github.com/aozcan4482/noteproof/pull/70 |
| 127 | 2026-12-03 10:25 | Burak Sami Şirin | Transition | 1 | On 30 Nov reviewed the note endpoints, found the note card and search disagreeing on proof status and merged them after the fix | https://github.com/aozcan4482/noteproof/pull/80 |
| 128 | 2026-12-03 10:26 | Burak Sami Şirin | Transition | 1 | On 30 Nov reviewed the proof sync with the real signet proofs of the first anchor and merged it | https://github.com/aozcan4482/noteproof/pull/81 |
| 129 | 2026-12-03 10:26 | Burak Sami Şirin | Operation | 2.5 | On 30 Nov scheduled the daily timestamp job and tried the node down, empty wallet and stuck transaction cases on signet and regtest | https://github.com/aozcan4482/noteproof/pull/83 |
| 130 | 2026-12-03 10:37 | Burak Sami Şirin | Transition | 0.5 | On 30 Nov tagged release v0.3.0 for the integration phase and wrote its short release note | https://github.com/aozcan4482/noteproof/releases/tag/v0.3.0 |
| 131 | 2026-12-03 10:38 | Burak Sami Şirin | Transition | 1 | On 1 Dec reviewed and merged five pull requests: the evaluation notes, the README and user guide, the K-008 rule update and the register API pages | https://github.com/aozcan4482/noteproof/pull/104 |
| 132 | 2026-12-03 10:38 | Burak Sami Şirin | Transition | 0.5 | On 1 Dec limited the tagger measurement job in CI to changes in tagger, evalset or ontology | https://github.com/aozcan4482/noteproof/pull/101 |
| 133 | 2026-12-03 10:39 | Burak Sami Şirin | Operation | 0.5 | On 1 Dec checked the first two acceptance nights of the daily job and recorded their signet transactions | https://github.com/aozcan4482/noteproof/pull/83 |
| 134 | 2026-12-03 10:51 | Burak Sami Şirin | Transition | 1 | On 2 Dec reviewed the signet chain check and the dry-run fixes on the search, upload and proof pages and merged them | https://github.com/aozcan4482/noteproof/pull/108 |
| 135 | 2026-12-03 10:51 | Burak Sami Şirin | Operation | 1 | Found from the power log why the third night did not run and added the lid and power rule to the operations guide | https://github.com/aozcan4482/noteproof/pull/83 |
| 136 | 2026-12-03 10:51 | Burak Sami Şirin | Transition | 0.5 | Checked the open pull request queue and deleted eighteen merged branches without touching open pull requests |  |
| 137 | 2026-12-03 14:38 | Emine Esra Çiçek | Verification | 1 | Reviewed pull requests 83, 85, 96, 99, 103 and 110, ran the tests of the two code pull requests and checked the guide screenshots for personal data | https://github.com/aozcan4482/noteproof/pull/99 |
| 138 | 2026-12-03 14:39 | Emine Esra Çiçek | Implementation | 1 | Generated the 20 planted copies and measured the copy warning: 20 of 20 caught, no false alarm, threshold 0.60 kept | https://github.com/aozcan4482/noteproof/pull/114 |
| 139 | 2026-12-03 14:40 | Emine Esra Çiçek | System analysis | 1 | Compared four similarity methods on the real and synthetic notes and recorded why sentence embeddings were not added | https://github.com/aozcan4482/noteproof/pull/115 |
| 140 | 2026-12-03 14:41 | Emine Esra Çiçek | System analysis | 0.25 | Output of entry 13 was never committed; the similarity-method comparison was redone and delivered in entry 139 | https://github.com/aozcan4482/noteproof/pull/115 |
| 141 | 2026-12-03 14:54 | Emine Esra Çiçek | Verification | 1 | Wrote ten end-to-end tests from upload to a verified proof, one or more per story | https://github.com/aozcan4482/noteproof/pull/116 |
| 142 | 2026-12-03 14:55 | Emine Esra Çiçek | Verification | 1 | Measured the copy check, preview and search with 500 notes; all under 0.12 seconds | https://github.com/aozcan4482/noteproof/pull/118 |
| 143 | 2026-12-03 14:55 | Emine Esra Çiçek | Implementation | 1.25 | Added eighteen evaluation notes from two more authors (SEN0401, SEN0414 and COM0418) with topic IDs; the set now has 45 of 60 notes | https://github.com/aozcan4482/noteproof/pull/119 |
| 144 | 2026-12-03 14:56 | Emine Esra Çiçek | Verification | 1.5 | Wrote the test report with the tests of every story, the last CI result and the Definition of Done status | https://github.com/aozcan4482/noteproof/pull/120 |
| 145 | 2026-12-03 20:46 | Erdener Çimen | Verification | 0.25 | On 3 Dec reviewed work-log PR 112: recomputed the hash chain and checked that entries 126-136 were only appended | https://github.com/aozcan4482/noteproof/pull/112 |
| 146 | 2026-12-03 20:47 | Erdener Çimen | Verification | 0.75 | On 3 Dec measured search and proof check in phone emulation with 27 notes and the real signet proof: all under 3 seconds | https://github.com/aozcan4482/noteproof/pull/117 |
| 147 | 2026-12-04 07:16 | Aleyna Cebeci | Implementation | 1 | Split the tag suggestion into a course step and a topic step, added one retry on empty answers and measured the 27 evaluation notes twice | https://github.com/aozcan4482/noteproof/pull/126 |
| 148 | 2026-12-04 07:20 | Aleyna Cebeci | Verification | 0.5 | Reviewed three pull requests on the copy warning by rerunning the planted copies, the method comparison and the 500-note timing locally | https://github.com/aozcan4482/noteproof/pull/115 |
| 149 | 2026-12-04 11:40 | Aleyna Cebeci | Verification | 1 | Checked the work log of three members for the Friday steward check: recomputed the hash chain and compared entries with the drafts | https://github.com/aozcan4482/noteproof/pull/131 |
| 150 | 2026-12-04 12:11 | Emine Esra Çiçek | Verification | 1 | Reviewed pull requests 117, 123 and 124 (phone speed, accessibility audit, Windows setup steps) and checked their results against the README and the test report | https://github.com/aozcan4482/noteproof/pull/123 |
| 151 | 2026-12-04 12:12 | Emine Esra Çiçek | Verification | 0.75 | Reviewed work-log pull requests 122 and 132 and the steward check 131: recomputed the hash chain and the weekly entry counts | https://github.com/aozcan4482/noteproof/pull/131 |
| 152 | 2026-12-04 12:12 | Emine Esra Çiçek | Verification | 0.5 | Added the phone speed and accessibility results to the test report and updated the evaluation set count to 45 of 60 | https://github.com/aozcan4482/noteproof/pull/120 |
| 153 | 2026-12-04 12:13 | Emine Esra Çiçek | Verification | 0.5 | Let the end-to-end preview test accept the two-step tagger and ran it with the tagger of pull request 126 | https://github.com/aozcan4482/noteproof/pull/133 |
| 154 | 2026-12-05 13:06 | Emine Esra Çiçek | Verification | 0.25 | Updated the work-log draft after the Friday steward check: marked entries 137-153 with their hours and the correction of entry 13 | https://github.com/aozcan4482/noteproof/pull/141 |
| 155 | 2026-12-05 13:07 | Emine Esra Çiçek | Verification | 0.25 | Reviewed handover note pull request 136 and compared entries 113 and 114 with the work log | https://github.com/aozcan4482/noteproof/pull/136 |
| 156 | 2026-12-05 13:42 | Erdener Çimen | Verification | 0.25 | On 4 Dec ran an axe accessibility check on seven screens and fixed the heading order on the proof page | https://github.com/aozcan4482/noteproof/pull/123 |
| 157 | 2026-12-05 13:42 | Erdener Çimen | Maintenance | 0.25 | On 4 Dec added the Windows Python install, script policy and .env steps to the README setup | https://github.com/aozcan4482/noteproof/pull/124 |
| 158 | 2026-12-05 13:43 | Erdener Çimen | Verification | 0.25 | On 4 Dec reviewed test report PR 120 and checked its speed figures and test commands against my runs | https://github.com/aozcan4482/noteproof/pull/120 |
| 159 | 2026-12-05 13:44 | Erdener Çimen | Verification | 0.5 | On 4 Dec ran the pilot smoke test and fixed the empty file error, the missing suggestion notice and empty summaries | https://github.com/aozcan4482/noteproof/pull/127 |
| 160 | 2026-12-05 13:56 | Erdener Çimen | Maintenance | 0.25 | On 4 Dec recorded decision K-011 on search answers with the answer API and bumped the rule set to version 3.4 | https://github.com/aozcan4482/noteproof/pull/129 |
| 161 | 2026-12-05 13:57 | Erdener Çimen | Implementation | 1.5 | On 4 Dec built search answers that cite the found notes with the K-005 model, off by default, with 18 tests | https://github.com/aozcan4482/noteproof/pull/130 |
| 162 | 2026-12-05 13:58 | Erdener Çimen | Verification | 0.25 | On 4 Dec reviewed work-log PR 128: recomputed the hash chain and checked that entries 147-148 were only appended | https://github.com/aozcan4482/noteproof/pull/128 |
| 163 | 2026-12-05 13:59 | Erdener Çimen | Verification | 0.5 | On 5 Dec tested search answers with the real model on six searches: all 16 sentences cited the right note | https://github.com/aozcan4482/noteproof/pull/139 |
| 164 | 2026-12-05 15:26 | Aysu Akdüzen | Verification | 1 | On 4 Dec reviewed and approved Erdener's pull requests for the search answer contract, search answers, phone speed measurement and accessibility audit | https://github.com/aozcan4482/noteproof/pull/130 |
| 165 | 2026-12-05 15:27 | Aysu Akdüzen | Validation | 3 | Prepared the pilot: checked the pilot setup, built the feedback form and the stopwatch sheet, and added the results and validation skeletons | https://github.com/aozcan4482/noteproof/pull/138 |
| 166 | 2026-12-05 15:27 | Aysu Akdüzen | Validation | 2 | Added the Cloudflare tunnel to the consent text, upload rules and sign-up form, got renewed consent from all twelve volunteers, sent the pilot address and reviewed the search answer test | https://github.com/aozcan4482/noteproof/pull/145 |
| 167 | 2026-12-05 16:19 | Aleyna Cebeci | Design definition | 1 | Compared the design models of the proposal with the code in main and reported ten differences to the architect | https://github.com/aozcan4482/noteproof/pull/140 |
| 168 | 2026-12-05 16:33 | Emine Esra Çiçek | Verification | 1 | Raised that pilot traffic passes through the Cloudflare tunnel and reviewed the consent text, upload rules and upload notice updates (pull requests 143, 145, 147 and 148) | https://github.com/aozcan4482/noteproof/pull/145 |
| 169 | 2026-12-05 16:34 | Emine Esra Çiçek | Verification | 1 | Reviewed the search answer test with the real model and work-log pull request 144, and checked that search queries would reach Groq if answers were turned on | https://github.com/aozcan4482/noteproof/pull/139 |
| 170 | 2026-12-05 16:34 | Emine Esra Çiçek | Verification | 0.25 | Reviewed the two-step tagging prompt after the main merge, ran the full test suite on it, and checked the chain of work-log pull request 149 | https://github.com/aozcan4482/noteproof/pull/126 |
| 171 | 2026-12-05 16:46 | Emine Esra Çiçek | Implementation | 1 | Added nine evaluation notes from a sixth author (COM5031, SEN0414, SEN0415 and COM0418) with vocabulary topic IDs and checked their similarity to the other authors' notes | https://github.com/aozcan4482/noteproof/pull/151 |
| 172 | 2026-12-05 18:35 | Eylem Sarıbal | Verification | 0.5 | On 2 Dec restored entry 111 (aleyna) that log pull request 102 had overwritten and re-entered the EYL-8 entry as 112 | https://github.com/aozcan4482/noteproof/pull/107 |
| 173 | 2026-12-05 18:35 | Eylem Sarıbal | Verification | 0.5 | On 3 Dec reviewed evaluation set pull request 119: matched the 45 manifest rows to the note files and checked every course and topic ID against the vocabulary | https://github.com/aozcan4482/noteproof/pull/119 |
| 174 | 2026-12-05 18:36 | Eylem Sarıbal | Verification | 0.5 | Checked the work log of four members for the steward check of 5 Dec: recomputed the hash chain (153 entries) and the weekly entries and drafts | https://github.com/aozcan4482/noteproof/pull/154 |
| 175 | 2026-12-06 17:59 | Burak Sami Şirin | Implementation | 2.5 | On 3 Dec built anchor.report to measure O1 and the chain part of O6 from the anchor database, with nine tests | https://github.com/aozcan4482/noteproof/pull/113 |
| 176 | 2026-12-06 17:59 | Burak Sami Şirin | Verification | 0.5 | On 3 Dec ran the O1 and O6 report against the signet node and checked it on the anchored nights | https://github.com/aozcan4482/noteproof/pull/113 |
| 177 | 2026-12-06 18:00 | Burak Sami Şirin | Operation | 1.5 | On 4 Dec moved the daily timestamp job from cron to launchd so a night missed in sleep runs on wake, and tested it | https://github.com/aozcan4482/noteproof/pull/125 |
| 178 | 2026-12-06 18:00 | Burak Sami Şirin | Transition | 1 | On 4 Dec reviewed the upload message fixes, the proof page accessibility fix and the search answer pull requests | https://github.com/aozcan4482/noteproof/pull/130 |
| 179 | 2026-12-06 18:11 | Burak Sami Şirin | Transition | 1.25 | On 4 Dec merged three approved pull requests and traced the failing CI runs to opentelemetry-api 1.46.0, fixed by 1.46.1 | https://github.com/aozcan4482/noteproof/pull/136 |
| 180 | 2026-12-06 18:11 | Burak Sami Şirin | Transition | 0.75 | On 5 Dec merged seven approved pull requests in order, including rule set 3.4, search answers and the accessibility fix | https://github.com/aozcan4482/noteproof/pull/130 |
| 181 | 2026-12-06 18:11 | Burak Sami Şirin | Transition | 1 | On 5 Dec tagged release v0.9.0 and wrote its release note with the phase 3 gate status and the known gaps | https://github.com/aozcan4482/noteproof/commit/b2ff107cd0deaa1feb5a679f41c1614c27ae253a |
| 182 | 2026-12-06 18:12 | Burak Sami Şirin | Operation | 2 | On 5 Dec set up the pilot server on my Mac with Turkish OCR, the Groq model, the register service and a Cloudflare tunnel |  |
| 183 | 2026-12-06 18:22 | Burak Sami Şirin | Verification | 0.5 | On 5 Dec tested suggestions on the pilot server and traced empty answers to the model spending all tokens on reasoning |  |
| 184 | 2026-12-06 18:23 | Burak Sami Şirin | Transition | 0.75 | On 5 Dec reviewed and merged the preview test fix, approved work-log PR 144 and merged three approved pull requests | https://github.com/aozcan4482/noteproof/pull/135 |
| 185 | 2026-12-06 18:34 | Aysu Akdüzen | Validation | 4 | Ran the acceptance scenarios S3 and S5 and the first parts of S1, S4 and S6 on the pilot server, sorted out the pilot address with Burak, re-sent it to the volunteers and recorded the results in the validation draft | https://github.com/aozcan4482/noteproof/pull/137 |
| 186 | 2026-12-06 18:34 | Aysu Akdüzen | Validation | 3 | Ran the O4 search session with twelve volunteers (24 timed searches), summarised the feedback form, wrote the pilot results draft and opened the pilot findings as issues 160 to 166 | https://github.com/aozcan4482/noteproof/pull/138 |
| 187 | 2026-12-06 20:41 | Arda Özcan | Implementation | 2 | On 4 Dec reviewed the open pull request queue, found that the two-step tagger prompt in PR 126 would break the preview test, and fixed the test to accept more than one model call | https://github.com/aozcan4482/noteproof/pull/135 |
| 188 | 2026-12-06 20:42 | Arda Özcan | Transition | 1 | On 5 Dec reviewed and approved pull requests 101, 113, 120 and 125, then merged 101, 113 and 125; no code was written that day | https://github.com/aozcan4482/noteproof/pull/125 |
| 189 | 2026-12-06 20:42 | Arda Özcan | Integration | 2 | Added an end-to-end test against a real Bitcoin Core regtest node: three accounts register notes, the daily job anchors them, and the proof page checks pass | https://github.com/aozcan4482/noteproof/pull/156 |
| 190 | 2026-12-06 20:43 | Arda Özcan | Implementation | 3 | Added note revisions with prov:wasRevisionOf and a removal command (PR 157), the register report for O2 and O6 with the final delivery draft (PR 158), and a fix so wrong HTTP methods return 405 (PR 159) | https://github.com/aozcan4482/noteproof/pull/159 |
| 191 | 2026-12-07 19:23 | Aleyna Cebeci | Verification | 0.5 | Reviewed the nine new evaluation notes: ran the tests, checked the topic ids against the vocabulary and the similarity to other authors | https://github.com/aozcan4482/noteproof/pull/151 |
| 192 | 2026-12-07 19:23 | Aleyna Cebeci | Verification | 1 | Reviewed the steward check of 5 Dec: recomputed the hash chain and compared the entry counts of four members with the table | https://github.com/aozcan4482/noteproof/pull/154 |
| 193 | 2026-12-07 19:24 | Aleyna Cebeci | Verification | 1 | Measured the tagger on 54 evaluation notes with the real model: 53 of 61 suggested topics correct, 86.9 percent against the 80 percent target | https://github.com/aozcan4482/noteproof/pull/151#pullrequestreview-6227443526 |
| 194 | 2026-12-07 21:04 | Aysu Akdüzen | Validation | 4 | Ran the acceptance scenarios on the pilot server, matched the results with the server records, reran S4-B, S5 and the earlier S6 note with saved screenshots, and had the twelve volunteers check their own proofs | https://github.com/aozcan4482/noteproof/pull/137 |
| 195 | 2026-12-08 14:14 | Aysu Akdüzen | Validation | 1 | Updated the validation and pilot results with the server records of the acceptance reruns and the O1, O3 and O6 values, filled in the result tables of the seven acceptance scenarios, updated the handover note and marked both documents for review | https://github.com/aozcan4482/noteproof/pull/137 |
| 196 | 2026-12-08 17:53 | Emine Esra Çiçek | Verification | 1 | On 7 Dec checked the steward check of 5 Dec (pull request 154) against the work-log chain and approved it | https://github.com/aozcan4482/noteproof/pull/154 |
| 197 | 2026-12-08 17:53 | Emine Esra Çiçek | Implementation | 1 | Added six COM5031 evaluation notes from a seventh author with vocabulary topic IDs, completing the evaluation set at 60 notes | https://github.com/aozcan4482/noteproof/pull/177 |
| 198 | 2026-12-08 17:53 | Emine Esra Çiçek | Implementation | 1 | Regenerated the 20 planted copies from 60 notes and re-measured the copy warning: 20 of 20 caught, no false alarms, threshold kept at 0.60 | https://github.com/aozcan4482/noteproof/pull/178 |
| 199 | 2026-12-08 17:54 | Emine Esra Çiçek | Verification | 1 | Brought the test report to its final state with the latest CI run, test counts and Definition of Done status | https://github.com/aozcan4482/noteproof/pull/179 |
| 200 | 2026-12-08 18:06 | Emine Esra Çiçek | Verification | 1 | Drafted the evaluation report with the objective values so far and reviewed the acceptance and pilot results pull requests 137 and 138 | https://github.com/aozcan4482/noteproof/pull/180 |
| 201 | 2026-12-08 20:19 | Aleyna Cebeci | Verification | 1 | Wrote up the tagger measurement on 54 evaluation notes in the prompt v2 note with results by course and by author and the list of wrong suggestions, and ran a second measurement that covered 53 of the 54 notes: 50 of 57 suggested topics correct | https://github.com/aozcan4482/noteproof/pull/173 |
| 202 | 2026-12-08 20:20 | Aleyna Cebeci | Implementation | 4 | Added a suggestion cache and shortening of long notes to the tagger with eight new tests, tried four long notes with the real model in shortened and full form, kept the 6000 character limit and wrote the design note | https://github.com/aozcan4482/noteproof/pull/174 |
| 203 | 2026-12-08 20:20 | Aleyna Cebeci | Verification | 0.5 | Reviewed the six new COM5031 evaluation notes: checked the manifest rows and topic identifiers against the vocabulary, checked the notes for personal data and ran the tests | https://github.com/aozcan4482/noteproof/pull/177 |
| 204 | 2026-12-08 20:21 | Aleyna Cebeci | Verification | 0.5 | Reviewed the copy warning measurement on 60 notes: regenerated the 20 planted copies, reran the measurement and recomputed the scores, the 1539 note pairs and the threshold table in the report | https://github.com/aozcan4482/noteproof/pull/178 |
| 205 | 2026-12-09 12:19 | Burak Sami Şirin | Transition | 1.5 | On 6 Dec merged nine approved pull requests, including rule set 3.5, the regtest flow and the 405 fix, and reviewed the note revision pull request | https://github.com/aozcan4482/noteproof/pull/156 |
| 206 | 2026-12-09 12:19 | Burak Sami Şirin | Operation | 1.5 | On 6 Dec kept the pilot server running and checked the first pilot night: 26 notes anchored in one signet transaction |  |
| 207 | 2026-12-09 12:19 | Burak Sami Şirin | Operation | 1.5 | On 7 Dec kept the pilot server up through four tunnel address changes and checked the second pilot night: 5 acceptance notes anchored |  |
| 208 | 2026-12-09 12:20 | Burak Sami Şirin | Verification | 2 | On 7 Dec checked the S4, S5 and S6 acceptance notes on the pilot server and posted their hashes, proof status and the O1 and O6 values to the acceptance pull request | https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7494779457 |
| 209 | 2026-12-09 12:31 | Burak Sami Şirin | Transition | 1.5 | On 8 Dec merged six approved pull requests in order, approved two work-log pull requests and re-reviewed the note revision pull request against main | https://github.com/aozcan4482/noteproof/pull/157#issuecomment-7514619740 |
| 210 | 2026-12-09 12:32 | Burak Sami Şirin | Operation | 1 | On 8 Dec recorded the launchd nights of 4 to 8 Dec and the real wake-from-sleep run, and closed the three-night acceptance of the daily job | https://github.com/aozcan4482/noteproof/pull/183 |
| 211 | 2026-12-09 12:32 | Burak Sami Şirin | Verification | 1 | On 8 Dec ran anchor.report and register.report after the last night and posted the final O1, O2 and O6 values to the acceptance pull request | https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7530380254 |
| 212 | 2026-12-09 12:33 | Burak Sami Şirin | Transition | 2 | Reviewed and merged the removal pull request, the tagger cache, the survey design and three final reports after testing each against main | https://github.com/aozcan4482/noteproof/pull/157 |
| 213 | 2026-12-09 12:48 | Arda Özcan | Implementation | 1 | On 8 Dec wrote six evaluation notes from my own lecture notes without personal data and sent them to Emine, completing the evaluation set to 60 notes |  |
| 214 | 2026-12-09 12:49 | Arda Özcan | Transition | 1 | Reworked the note removal pull request after review, ran the S4 rejection acceptance check against the server and reviewed four pull requests of the team | https://github.com/aozcan4482/noteproof/pull/137#issuecomment-7544588869 |
| 215 | 2026-12-09 12:50 | Arda Özcan | Stakeholder needs and requirements | 1 | Recorded the five survey questions with all options, where it was shared and what each question fed into the proposal | https://github.com/aozcan4482/noteproof/pull/185 |
| 216 | 2026-12-09 12:51 | Arda Özcan | Mission analysis | 0.5 | Output of entry 3 was never committed; the survey design was recorded from the form and delivered in entry 215 | https://github.com/aozcan4482/noteproof/pull/185 |
| 217 | 2026-12-09 13:04 | Arda Özcan | Mission analysis | 1 | Redid the comparison of the four project ideas with four criteria and wrote down why NoteProof was chosen | https://github.com/aozcan4482/noteproof/pull/184 |
| 218 | 2026-12-09 13:04 | Arda Özcan | Mission analysis | 0.5 | Output of entry 1 was never committed; the project comparison was redone and delivered in entry 217 | https://github.com/aozcan4482/noteproof/pull/184 |
| 219 | 2026-12-09 14:33 | Aysu Akdüzen | Validation | 1.5 | On 8 Dec evening added how the pilot data was produced to the pilot results and validation after the quality review, and recorded the final O1, O2, O3, O5 and O6 values | https://github.com/aozcan4482/noteproof/pull/138 |
| 220 | 2026-12-09 14:34 | Aysu Akdüzen | Validation | 1 | Added the S4-A result to the validation and the S4 result table, confirmed the survey export on the survey design pull request and closed the handover note | https://github.com/aozcan4482/noteproof/pull/188 |
| 221 | 2026-12-09 16:49 | Eylem Sarıbal | Verification | 1 | EYL-9: Wrote an O2 measurement script for the pilot server, coordinated the pilot note data and checked the O2 result in pull request 137 (24 of 24 volunteer notes conform to the shapes) | https://github.com/aozcan4482/noteproof/pull/137 |
| 222 | 2026-12-09 16:50 | Eylem Sarıbal | Verification | 0.25 | Reviewed the O3 tagger measurement in pull request 173: checked the counts (53 of 61, 86.9%) and commented on how parent and child topics are scored | https://github.com/aozcan4482/noteproof/pull/173 |
| 223 | 2026-12-09 19:44 | Erdener Çimen | Maintenance | 0.25 | On 5 Dec added Cloudflare to the foreign-transfer notice on the upload page after the KVKK note | https://github.com/aozcan4482/noteproof/pull/143 |
| 224 | 2026-12-09 19:44 | Erdener Çimen | Maintenance | 0.25 | On 5 Dec added the connecting IP address to the Cloudflare notice on the upload page to match the consent text | https://github.com/aozcan4482/noteproof/pull/148 |
| 225 | 2026-12-09 19:45 | Erdener Çimen | Maintenance | 0.5 | On 5 Dec moved the final delivery to 9 Dec in rule set 3.5: compressed phase 4 calendar and decision K-012 | https://github.com/aozcan4482/noteproof/pull/153 |
| 226 | 2026-12-09 19:45 | Erdener Çimen | Maintenance | 0.5 | On 9 Dec set the 10 Dec 23:55 delivery and 12:00 code freeze in rule set 3.6 and recorded K-014 on team data in the submission | https://github.com/aozcan4482/noteproof/pull/191 |
| 227 | 2026-12-09 19:55 | Eylem Sarıbal | Implementation | 1 | On 27 Nov wrote nine evaluation notes for SEN0401 as yazar-01 (sen0401-001 to 009) and gave them to Emine for the evaluation set | https://github.com/aozcan4482/noteproof/blob/main/evalset/manifest.csv |
| 228 | 2026-12-09 19:56 | Eylem Sarıbal | Verification | 2 | On 27 Nov did the first work-log steward check of Arda, Aysu, Aleyna and Emine: read the work-log rules, checked their entries, drafts and the hash chain, and reported to the group | https://github.com/aozcan4482/noteproof/pull/61 |
| 229 | 2026-12-09 19:56 | Eylem Sarıbal | Verification | 2 | Reviewed and approved team pull requests between 1 and 9 Dec, including log pull request 97, Emine's draft update 141 (checked against the Workbench entries) and pull request 190 | https://github.com/aozcan4482/noteproof/pull/141 |
| 230 | 2026-12-10 06:47 | Aleyna Cebeci | Verification | 0.5 | On 8 Dec measured the tagger on the six new evaluation notes with the real model: 6 of 6 suggested topics correct, 59 of 67 over the 60 notes, 88.1 percent against the 80 percent target, and added the result as section 9 of the prompt v2 note | https://github.com/aozcan4482/noteproof/pull/173 |
| 231 | 2026-12-10 06:48 | Aleyna Cebeci | Verification | 1 | Checked the work log of three members for the delivery-day steward check: recomputed the hash chain of 229 entries, compared the entries since 5 Dec with the drafts and opened their evidence links | https://github.com/aozcan4482/noteproof/pull/195 |
| 232 | 2026-12-10 06:49 | Aleyna Cebeci | Verification | 0.5 | Closed the handover note with ALY-6 and ALY-7 done and the open points at delivery, compared the O3 value in the validation, evaluation and test reports and reported the outdated value in the evaluation report to the Quality Lead | https://github.com/aozcan4482/noteproof/pull/195 |
| 233 | 2026-12-10 08:05 | Emine Esra Çiçek | Verification | 1 | Reviewed pull requests 182, 174 and 173: recomputed the work-log chain, ran the full test suite with the tagger cache and checked the 54-note O3 numbers | https://github.com/aozcan4482/noteproof/pull/174 |
| 234 | 2026-12-10 08:06 | Emine Esra Çiçek | Verification | 1 | Corrected the pilot data source in the reviews of pull requests 137 and 138, re-reviewed them after the update and counted O4 as met in the evaluation report | https://github.com/aozcan4482/noteproof/pull/138 |
| 235 | 2026-12-10 08:06 | Emine Esra Çiçek | Verification | 0.75 | Filled in the final O1, O2 and O6 values in the evaluation report after the second reviewer's comments, including why O1 missed its target | https://github.com/aozcan4482/noteproof/pull/180 |
| 236 | 2026-12-10 08:06 | Emine Esra Çiçek | Verification | 0.75 | Updated O3 in the evaluation report to the 60-note total (59 of 67) and corrected the measure definition | https://github.com/aozcan4482/noteproof/pull/197 |
| 237 | 2026-12-10 08:21 | Emine Esra Çiçek | Verification | 0.5 | Reviewed the delivery-day steward check: recomputed the 229-entry chain, the hour shares and the entries without evidence | https://github.com/aozcan4482/noteproof/pull/195 |
| 238 | 2026-12-10 08:51 | Burak Sami Şirin | Verification | 1 | On 9 Dec reviewed the evaluation report against the anchor.report and register.report results, approved and merged it, and merged the tagger measurement note | https://github.com/aozcan4482/noteproof/pull/180 |
| 239 | 2026-12-10 08:51 | Burak Sami Şirin | Transition | 1 | On 9 Dec released v1.0.0 from main after CI passed, with a release note listing the delivered stories, the O1 to O6 results and the known gaps, and closed BRK-9 | https://github.com/aozcan4482/noteproof/releases/tag/v1.0.0 |
| 240 | 2026-12-10 08:52 | Burak Sami Şirin | Verification | 0.75 | On 9 and 10 Dec reviewed and approved the work-log pull requests 190, 194, 196 and 198, merged the steward check and the O3 update, and aligned O3 in the v1.0.0 release note | https://github.com/aozcan4482/noteproof/pull/197 |

## 1. Mission

### Customer

| Customer (organisation or role) | Contact person or role | How and when you reached them | Relation | What they get from it |
| --- | --- | --- | --- | --- |
| 3rd- and 4th-year Software Engineering students at İstanbul Kültür University | 3rd- and 4th-year students who answered our survey | Google Form survey shared in the 3rd- and 4th-year WhatsApp groups on 16 October 2026, 20 responses | Owner of the system | one archive where their notes are found by course and topic, credited to the students who registered them, with a proof anyone can check |

### End users

| User group (short name) | Who exactly | What they do with the system | How often | Device or channel |
| --- | --- | --- | --- | --- |
| Note author | students who write their own lecture notes and share them with classmates | uploads a note, confirms its course and topics, and receives a timestamp proof | Weekly | phone or laptop browser |
| Note reader | students who look for notes before quizzes and exams | searches notes by course and topic and checks who registered each note first | Weekly | phone |
| Note verifier | a classmate, a lecturer or a club jury settling who had a note first | opens a note's proof page and checks when and by whom it was registered | Occasionally | laptop browser |

### Problem

Students in our department share their lecture notes with each other, but the notes end up scattered across WhatsApp groups, photographed pages and a few Drive folders. In a survey of 20 third- and fourth-year students on 16 October 2026, 17 said they share their own notes, 3 of them regularly; 10 of the 17 share them in WhatsApp groups and 9 send photos of the pages. Five of the 20 said a note of theirs had been passed on or sold without their name or permission, and 5 more could not tell, because nobody can follow a note once it is shared. Nobody can prove who had a note first either: file dates change whenever a file is copied, and the owner of a shared folder can edit or replace anything in it. Before an exam, the median student needs 10 to 20 minutes to find a note on one topic, and 13 of the 20 need 10 minutes or more, scrolling through chats with no way to tell which copy is the original. Authors get no credit for their work and readers study from whatever copy they find; 14 of the 20 said they would use an archive that finds notes by course and topic and proves whose note each one is.

### Mission statement

Give every Note author a way to register a lecture note and receive a proof, anchored on the Bitcoin signet in the way Nakamoto's timestamp server describes, that the note existed in their hands on that day; let an AI tagger file each note under a shared course and topic vocabulary; and let every Note reader find notes by topic, see who registered each one first, and be warned about copies of earlier notes.

Origin: Derived

### Outcome

A student uploads a note after class, confirms the course and topics the AI suggests, and the next day holds a proof linked to a Bitcoin transaction; before the exam a classmate searches a topic, finds that note with its author and date, and anyone can check the proof without trusting the archive or the people who run it.

## 2. Scope

### Areas

| Area | Where it lives | How big it is today |
| --- | --- | --- |
| Note registration and Bitcoin timestamping | register/ and anchor/ | notes scattered in chats and folders, with no proof of who had them first |
| Course knowledge graph and AI tagging | ontology/, shapes/ and tagger/ | no shared course and topic vocabulary today |
| Search, copy warnings and proof pages | web/ and search/ | searching means scrolling through chats today |

### Deliverables

| Deliverable | Area | Layer | Kind |
| --- | --- | --- | --- |
| Registration service that hashes each note with SHA-256 and records who registered it and when (PROV-O) | Note registration and Bitcoin timestamping | Product layer | Functional |
| Daily Merkle-root timestamp on Bitcoin signet with a Merkle-path proof for every note | Note registration and Bitcoin timestamping | Product layer | Functional |
| Only a 32-byte root on chain: no note content, names or student numbers | Note registration and Bitcoin timestamping | Product layer | Non-functional |
| Note ontology on schema.org, a SKOS vocabulary of courses and topics, and SHACL shapes | Course knowledge graph and AI tagging | Product layer | Functional |
| AI tagger that suggests a note's course, topics and a short summary for the author to confirm | Course knowledge graph and AI tagging | Product layer | Functional |
| Evaluation set of 60 notes with known topics and 20 planted copies | Course knowledge graph and AI tagging | Work layer | Functional |
| Topic search that also finds narrower topics, with answers that cite the notes | Search, copy warnings and proof pages | Product layer | Functional |
| Copy warning that compares a new note with earlier timestamped notes | Search, copy warnings and proof pages | Product layer | Functional |
| Public proof page that checks a note file against the Bitcoin transaction without the archive's server | Search, copy warnings and proof pages | Product layer | Functional |
| Search results and proof checks appear in under 3 seconds on a phone | Search, copy warnings and proof pages | Product layer | Non-functional |

### Exclusions

| Left out | Why |
| --- | --- |
| Bitcoin mainnet transactions and real fees | the course project runs on signet; the proof works the same way and needs no real money |
| Proving who originally wrote a note | a timestamp proves that a file existed and who registered it at that time; it cannot show that the registrant did not copy it from an unregistered source |
| Deciding plagiarism cases or punishing students | the system shows evidence; decisions stay with people such as lecturers and the class |
| Lecturers' slides, textbook pages and other people's material | the archive is for students' own notes; others' material is outside its purpose and its copyright |

### Domain entities

| Entity | What it is | Created? | Used? | Retired? |
| --- | --- | --- | --- | --- |
| Note | a student's own lecture note file (PDF, photo or text), a schema:CreativeWork identified by its SHA-256 hash | Created — yes | Used — yes | Retired — yes |
| Registration | a PROV-O activity recording which student account registered which note hash, and when | Created — yes | Used — yes | Retired — no |
| Topic | a SKOS concept for a course topic, such as 'Transaction fees' under SEN0401, with broader and narrower topics | Created — yes | Used — yes | Retired — no |
| Daily timestamp | a signet transaction whose OP_RETURN output holds the Merkle root of one day's note hashes | Created — yes | Used — yes | Retired — no |
| Proof | a note's Merkle path and the txid, which anyone can check against the block | Created — yes | Used — yes | Retired — no |

### Project kinds

Provenance and trust › Blockchain-anchored provenance; Semantic search and question answering. Stack layers they need: Identifiers and publishing, Provenance and metadata, AI and knowledge graphs, Query, Vocabularies and taxonomies.

### Semantic technologies, by stack layer

- AI and knowledge graphs: GraphRAG pattern
- Data model: RDFLib
- Governance and compliance: KVKK personal-data regime
- Identifiers and publishing: Stable IRI and negotiation practice
- Provenance and metadata: PROV-O provenance ontology
- Query: SPARQL 1.1 and 1.2
- Serialisation: JSON-LD 1.1 contexts, RDFLib
- Storage and serving: Oxigraph
- Validation: SHACL shapes, pySHACL
- Vocabularies and taxonomies: schema.org, SKOS concept schemes

Each note is described as a schema.org CreativeWork, and PROV-O records the registration activity: which student account registered which hash, and when, so the archive's history is standard linked data that the proof page can show. A SKOS concept scheme holds the courses and their topics, starting from SEN0401's fourteen chapters, with broader and narrower links; the AI tagger may only choose concepts from it, and a SPARQL property path over skos:narrower lets a search for 'Transactions' also find notes on 'Transaction fees'. SHACL shapes, run with pySHACL, refuse a note without a course, an unknown topic or an unconfirmed tag. Records travel as JSON-LD, RDFLib handles them in Python and Oxigraph stores them. Search answers follow the GraphRAG pattern: the model only phrases notes the graph returns and cites them. Stable IRIs give every proof a permanent link, and the KVKK regime decides that only hashes reach the chain.

## 3. Goals

| Goal | Facing | Covers area | Why this goal |
| --- | --- | --- | --- |
| Every shared note carries a proof of when and by whom it was registered, checkable without the archive | Mission-facing | Note registration and Bitcoin timestamping | this is the credit authors lack today |
| Every note is tagged with a course and topics from the shared vocabulary | Scope-facing | Course knowledge graph and AI tagging | an untagged note cannot be found |
| Readers find notes by topic and are warned about copies of earlier notes | Scope-facing | Search, copy warnings and proof pages | search and the copy warning are what readers use |
| No note content or personal data reaches the chain, and no AI tag is saved without the author's confirmation | Containment-facing | Note registration and Bitcoin timestamping | KVKK forbids the first; trust in the archive forbids the second |

### Specification

The system lets a student upload a lecture note as a PDF, a photo or text. It computes the note's SHA-256 hash and records the registration with PROV-O. An AI tagger reads the note's text and suggests a course, topics from the SKOS vocabulary and a two-sentence summary; nothing is saved until the author confirms, and the SHACL shapes refuse a note without a course or with an unknown topic. A copy check compares the new note with earlier notes and links possible copies to the earlier note's proof. Once a day the timestamp service builds a Merkle tree of the day's hashes and writes its root in an OP_RETURN output of a Bitcoin signet transaction, giving each note a Merkle path. Readers search by course and topic, including narrower topics. A public proof page recomputes a note's hash, walks its Merkle path and shows the block time, without needing the archive's server.

### Test scenarios

| Kind | Scenario (Given / When / Then) |
| --- | --- |
| Nominal | Given a note registered and confirmed today, when the daily timestamp has one confirmation, then the note's proof page shows its hash, its Merkle path, the signet txid and the block time |
| Rejection | Given a note file that was changed by one character after it was timestamped, when its proof is checked, then the hash does not match and the page says it is not the registered file |
| Rejection | Given a note whose author picks a topic that is not in the vocabulary, when the author confirms it, then the note is refused and the author is asked to choose a topic from the list |

### Use cases

Note author: upload a note, confirm the AI's tags, get a proof. Note reader: search by topic, open a note, see its author and date. Note verifier: open a proof page and check it. 3rd- and 4th-year students: own the archive and decide its upload rules.

## 4. Objectives

| Objective | Goal | Measured by | How exactly it is measured | Now | Target | Direction |
| --- | --- | --- | --- | --- | --- | --- |
| Notes with a valid timestamp proof within 24 hours | Every shared note carries a proof of when and by whom it was registered, checkable without the archive | Derived | share of pilot notes whose Merkle path verifies against a confirmed signet transaction within 24 hours of upload, % | 0 | 100 | Increase |
| Notes tagged with a valid course and topics | Every note is tagged with a course and topics from the shared vocabulary | Counted | share of pilot notes whose confirmed tags pass the shapes, % | 0 | 100 | Increase |
| AI topic suggestions accepted unchanged | Every note is tagged with a course and topics from the shared vocabulary | Judged | share of suggested topics that authors confirm without correction on the 60 evaluation notes, % | 0 | 80 | Increase |
| Minutes to find a note on a topic before an exam | Readers find notes by topic and are warned about copies of earlier notes | Counted | median minutes a student needs to find a note on one topic: now, the middle of the survey's median answer (10 to 20 minutes, 20 students); in the pilot, timed for 20 searches | 15 | 2 | Decrease |
| Planted copies caught by the copy warning | Readers find notes by topic and are warned about copies of earlier notes | Counted | share of the 20 planted copies in the evaluation set that the copy warning flags, % | 0 | 90 | Increase |
| Note content, personal data or unconfirmed tags leaked | No note content or personal data reaches the chain, and no AI tag is saved without the author's confirmation | Counted | OP_RETURN outputs holding anything but a 32-byte root, plus saved tags the author did not confirm | 0 | 0 | Hold |

### Activity model

Swimlanes: Note author · NoteProof services · Bitcoin signet · Note reader or verifier

A. Register a note1. Start: the note author uploads a note (PDF, photo or text).2. The registration service checks the file type and size. [not allowed] → the upload is refused with the reason → end.3. It computes the note's SHA-256 hash. [hash already registered] → the page shows the earlier registration and its proof → end.4. Fork, in parallel:   4a. The AI tagger extracts the text and suggests a course, topics from the SKOS vocabulary and a two-sentence summary.   4b. The copy checker compares the text with earlier notes.5. Join: the author sees the suggestions and any similar earlier note.6. The author confirms or corrects every tag. [author cancels] → nothing is saved → end.7. pySHACL validates the confirmed tags against the shapes. [invalid] → the violations are shown and the author returns to step 6.8. [similar earlier note found] → the note is marked as a possible copy and linked to the earlier note's proof.9. The note and its PROV-O registration are stored and its hash is queued; the author sees "proof pending". End of the author's flow.

B. Daily timestamp (time event: every day at 23:00)10. The timestamp service collects the day's queued hashes. [queue empty] → end.11. It builds the Merkle tree and puts the 32-byte root in an OP_RETURN output.12. It broadcasts the transaction to the Bitcoin signet through Bitcoin Core and waits for one confirmation. [not confirmed within 6 blocks] → it bumps the fee and broadcasts again.13. It stores the txid, the block height and each note's Merkle path, and marks the notes "timestamped". End.

C. Find and check a note14. The reader searches by course and topic; the search also covers narrower topics.15. The reader opens a note card with its author, date and proof badge.16. On the proof page the browser recomputes the file's hash, walks its Merkle path and fetches the block from a public signet node.17. [hash and root match] → "proven", with the block time. [no match] → "not the registered file". End.

### Sequence model

The upload page sends the file to the registration service, which computes the SHA-256 hash, extracts the text and asks the tagger and the copy checker in parallel. The tagger asks the language model for concepts limited to the SKOS vocabulary and returns them; the copy checker compares the text's embedding with earlier notes and returns any match. The author confirms; the service asks pySHACL to validate and stores the note and its PROV-O registration in Oxigraph. Each night the timestamp service reads the day's hashes, builds the Merkle tree, asks the Bitcoin Core signet node to fund and broadcast an OP_RETURN transaction, waits for a confirmation and stores the txid and each Merkle path. The proof page recomputes the hash in the browser, walks the path and asks a public signet node for the block.

## 5. Backlog

Kind of development: Initial development

### Epics

| Epic | Pursues objective |
| --- | --- |
| Register and timestamp notes on Bitcoin | Notes with a valid timestamp proof within 24 hours |
| Tag notes with the course knowledge graph | Notes tagged with a valid course and topics |
| Search, copy warnings and proof pages | Minutes to find a note on a topic before an exam |

### Stories

| Epic | As a | I want | So that | Acceptance (Given / When / Then) | Category | Design concern | Value 1–10 | Time 1–10 | Risk 1–10 | Size 1–10 | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Register and timestamp notes on Bitcoin | Note author (end user) | to upload my note and get a proof of when I registered it | I can show later that I had it first | Given my note PDF When I upload it Then I see its SHA-256 hash and registration time, and after the next daily timestamp a proof linked to a signet transaction | New capability | Data | 9 | 7 | 6 | 4 | 5.5 |
| Register and timestamp notes on Bitcoin | Note author (end user) | every note registered in a day to be timestamped in one Bitcoin transaction | proofs cost one transaction a day instead of one per note | Given 40 notes registered today When the daily timestamp runs Then one signet transaction holds their Merkle root and each note has its own Merkle path | New capability | Security | 8 | 6 | 8 | 5 | 4.4 |
| Tag notes with the course knowledge graph | Note author (end user) | the AI to suggest my note's course and topics for me to confirm | tagging takes seconds and uses the same words as everyone else | Given a note about transaction fees When I upload it Then the AI suggests SEN0401 and the topic 'Transaction fees' from the vocabulary, and nothing is saved until I confirm | New capability | Interaction | 7 | 5 | 5 | 5 | 3.4 |
| Tag notes with the course knowledge graph | Note author (end user) | to be stopped when my note has no course or an unknown topic | the archive stays searchable | Given a note whose topic is not in the vocabulary When I confirm it Then it is refused and I am asked to pick a topic from the list | New capability | Data | 5 | 4 | 6 | 2 | 7.5 |
| Search, copy warnings and proof pages | Note reader (end user) | to search a topic and also find notes on its narrower topics | I find the right note before an exam in minutes | Given notes tagged 'Transaction fees' and 'Fee rate' When I search 'Transactions' in SEN0401 Then both notes are listed with their authors and registration dates | New capability | User interface | 9 | 7 | 4 | 4 | 5 |
| Search, copy warnings and proof pages | Note reader (end user) | to be warned when a note looks like a copy of an earlier one | I credit the student who had it first | Given a note nearly identical to one registered a week earlier by another student When it is uploaded Then it is marked as a possible copy and linked to the earlier note's proof | New capability | Architecture | 7 | 4 | 7 | 5 | 3.6 |
| Search, copy warnings and proof pages | Note verifier (end user) | to check a note's proof from a link without an account | I can settle who had a note first without trusting the archive | Given a note file and its proof link When I open the proof page while the archive's server is offline Then the page recomputes the hash, walks the Merkle path and shows the block time of the signet transaction | New capability | Interface | 8 | 4 | 7 | 3 | 6.3 |

### Definition of done

| Criterion | How it is checked |
| --- | --- |
| All tests pass in continuous integration | GitHub Actions on every push, with a regtest node for the timestamp tests |
| Notes conform to the shapes | pySHACL in the registration service's tests |
| Only 32-byte roots reach the chain | a test decoding every OP_RETURN output of the test run |
| The AI tagger and copy warning meet their targets | the 60-note evaluation set, run in CI |

### Class model

Note is a schema:CreativeWork identified by its SHA-256 hash, with a title, a file type, a summary, one Course and one or more Topics. Course and Topic are skos:Concepts in one scheme, linked by skos:broader and skos:narrower. Registration is a prov:Activity that generated the Note's record, associated with a StudentAccount (pseudonymous) at a time. A new version of a note is a new Note linked by prov:wasRevisionOf. DailyTimestamp holds a date, a Merkle root, a signet txid and a block height; every Note has one Proof, its Merkle path, pointing to a DailyTimestamp. CopyWarning links a Note to an earlier Note with a similarity score.

### Test cases

| For story | Test case | Test data |
| --- | --- | --- |
| to upload my note and get a proof of when I registered it | upload a note PDF and check its hash, registration time and, after anchoring, its proof | one sample note PDF |
| every note registered in a day to be timestamped in one Bitcoin transaction | register 40 notes, run the daily timestamp on regtest and verify every Merkle path against the transaction | 40 sample notes and a funded regtest wallet |
| the AI to suggest my note's course and topics for me to confirm | upload the 60 evaluation notes and compare the suggested topics with the known ones | the 60-note evaluation set |
| to be stopped when my note has no course or an unknown topic | confirm a note with a topic outside the vocabulary and expect a refusal | one note with an unknown topic |
| to search a topic and also find notes on its narrower topics | search 'Transactions' and expect notes on its narrower topics | notes tagged with a topic and its narrower topics |
| to be warned when a note looks like a copy of an earlier one | upload the 20 planted copies and count how many are flagged | 20 planted copies of evaluation notes |
| to check a note's proof from a link without an account | verify a note file on the proof page with the archive's server switched off | one timestamped note and a public signet node |

### Architecture — Component diagram

Component diagram: RegistrationService (hashing, PROV-O, pySHACL) writing to Oxigraph; Tagger, the only component that calls the language model for tags, limited to the SKOS concepts; CopyChecker comparing text embeddings; TimestampService holding the signet wallet key and talking to a Bitcoin Core node; SearchService answering SPARQL; ProofPage verifying in the browser.

### Data — Class diagram

Design-level class diagram: Note (schema:CreativeWork), Course and Topic (skos:Concept), Registration (prov:Activity), StudentAccount (prov:Agent, pseudonymous), DailyTimestamp, Proof and CopyWarning; NoteShape requires a hash, a course and at least one topic from the scheme, and no class holds a real name or student number.

### Interaction — Sequence diagram

Sequence: the author uploads a note; the page shows the AI's suggested course, topics and summary; the author confirms or changes each one from the vocabulary list; the page sends the confirmed tags; the service validates them and returns the registration time and the note's pending proof.

### Interface — Component diagram

Component boundary: the proof is a small JSON-LD file with the note's hash, its Merkle path, the txid and the block height; the ProofPage needs only this file, the note file and any public signet node, so it works when the archive's server is gone; the registration API returns the named shape violations.

### Security — State machine diagram

State machine of a note: uploaded, tagged, confirmed, registered, timestamped, superseded. Only the author moves a note from tagged to confirmed; only confirmed notes are queued for the daily timestamp; a timestamped note is never edited - a new version is a new note that revises it; a file whose hash does not match its proof is shown as not the registered file.

### User interface — design model

Storyboard: an upload page with a drop area and the AI's suggestions as removable chips; a search page with course and topic filters and note cards showing author, date and a proof badge (pending, proven or altered); a proof page with the hash, the Merkle path drawn as a small tree, the txid and the block time; Turkish labels, phone first.

## 6. Course-specific

### Blockchain design

The project is a direct implementation of the timestamp server in section 3 of Nakamoto's Bitcoin paper: hash the items, publish the hash widely, and the publication proves the items existed at that time; each new block includes the previous one, so every later block reinforces the timestamp. We use the Bitcoin signet through a Bitcoin Core node and its RPC interface, with regtest for automated tests. Each note is hashed with SHA-256; once a day the hashes form a Merkle tree (section 7 of the paper, from Bayer, Haber and Stornetta) and one transaction spends a UTXO into an OP_RETURN output carrying the 32-byte root, so any number of notes costs one transaction. A note's proof is its Merkle path and the txid; checking it is like simplified payment verification (section 8): the verifier needs the path and the block, not a full node. A blockchain is needed because the archive and whoever runs it can change dates in their own database; only a public record that nobody can rewrite without redoing the proof-of-work of that block and every block after it gives a time that no single party controls. Only the root goes on chain, never note content or personal data.

## Delivery and evidence

### Stories delivered

| Story | Status | Evidence (link) | Note |
| --- | --- | --- | --- |
| to upload my note and get a proof of when I registered it | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S1.md | Accepted on the pilot server: the upload returned the hash and time, and the note was proven in signet block 334056 4.4 hours after registration |
| every note registered in a day to be timestamped in one Bitcoin transaction | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S2.md | The 26 notes of 6 Dec were anchored in one signet transaction with one shared root, and all 26 Merkle paths verified |
| the AI to suggest my note's course and topics for me to confirm | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S3.md | All 11 steps passed: the AI suggested the course and topics, and nothing was saved until the author confirmed |
| to be stopped when my note has no course or an unknown topic | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S4.md | The interface only offers vocabulary topics, and the server refused an unknown topic with 422 shape_violation and saved nothing |
| to search a topic and also find notes on its narrower topics | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S5.md | Searching a broader topic also found the note on its narrower topic, with author and date, and left out the unrelated note |
| to be warned when a note looks like a copy of an earlier one | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S6.md | A near-identical note from another account was marked as a possible copy and linked to the earlier note's proof (similarity 0.976) |
| to check a note's proof from a link without an account | Delivered | https://github.com/aozcan4482/noteproof/blob/main/docs/acceptance/S7.md | The proof page opened from a local copy, with the archive server off, showed Proven for the real note and Modified for a one-character change |

### Objectives achieved

| Objective | Achieved value | Evidence (link) |
| --- | --- | --- |
| Notes with a valid timestamp proof within 24 hours | 31 of 32 notes (96.9%) verified against a confirmed signet transaction within 24 hours, target not met; all 24 pilot notes (100%) met it, one acceptance note took 24.15 hours because the daily job runs once at 23:00 (anchor.report, 8 Dec)  | https://github.com/aozcan4482/noteproof/blob/main/docs/reports/evaluation.md |
| Notes tagged with a valid course and topics | 32 of 32 notes (100%) conform to the shapes, 24 of 24 pilot notes, re-validated with register.report (8 Dec); 100% in the automated tests | https://github.com/aozcan4482/noteproof/blob/main/docs/reports/evaluation.md |
| AI topic suggestions accepted unchanged | 59 of 67 suggested topics (88.1%) match the known topics on 60 evaluation notes (54 notes on 7 Dec + 6 notes on 8 Dec), real model, two-step prompt (run_tagger) | https://github.com/aozcan4482/noteproof/blob/main/docs/reports/evaluation.md |
| Minutes to find a note on a topic before an exam | median 47.5 s (0.8 min) over 24 searches, 24 of 24 found; 12 volunteers searched on their own phones, timed by stopwatch on a video call (docs/pilot/results.md, 6 Dec)  | https://github.com/aozcan4482/noteproof/blob/main/docs/pilot/results.md |
| Planted copies caught by the copy warning | 20 of 20 planted copies (100%) flagged, 0 false alarms on 60 original notes, threshold 0.60 (run_copywarn, 8 Dec)  | https://github.com/aozcan4482/noteproof/blob/main/docs/reports/evaluation.md |
| Note content, personal data or unconfirmed tags leaked | 0: 0 OP_RETURN outputs with data beyond the 32-byte root in 3 signet transactions (anchor.report) + 0 unconfirmed stored tags (register.report)  | https://github.com/aozcan4482/noteproof/blob/main/docs/reports/evaluation.md |

### Tests and release

728 of 728 test cases passed. Test report: https://github.com/aozcan4482/noteproof/actions/runs/48377548874. Release: https://github.com/aozcan4482/noteproof/releases/tag/v1.0.0.

### Validation with end users

| End-user group | Date | Findings |
| --- | --- | --- |
| Note author (end user) | 2026-11-29 | Three students tried the app, the guide and the consent text in a dry run; ten findings, eight fixed before the pilot  |
| Note reader (end user) | 2026-12-06 | Twelve volunteers searched on their own phones: median 47.5 seconds over 24 searches, all 24 notes found  |
| Note verifier (end user) | 2026-12-07 | All twelve volunteers checked the proof of their own note without help and saw the Proven result  |
| Note author (end user) | 2026-12-08 | Feedback form, 12 answers: 6 found notes faster than their usual way, interest in using the archive 4.0 of 5, AI suggestions needed a correction in 7 of 11 answers  |

### Lessons learned

Testing with real students early paid off: the dry run on 29 November with three students produced ten findings, and eight of them were fixed in the interface before the pilot started. Data protection needed more attention than we planned. The consent text changed three times: on 28 November for the Groq language model, and on 5 December for the Cloudflare tunnel and then for the IP address that Cloudflare sees. The tunnel change came after the volunteers had signed up, so all twelve had to be asked for consent again. Running the pilot server on one laptop behind a temporary tunnel was fragile: the address changed when the laptop restarted, so the link had to be sent to every volunteer again and the upload window was extended by half a day. The volunteers handed their notes to the team, who uploaded them under pseudonyms; the volunteers only tried the upload screen without saving, so the pilot did not measure students uploading on their own. During acceptance testing, some scenarios that were recorded as passed left no record on the server; we learned to check each step against the server's records and keep a screenshot. Finally, a hash-chained work log only protects history if every pull request is checked for changed earlier entries, not just for a valid chain.

## Plan and risks

| Date | Deliverable | Lead |
| --- | --- | --- |
| 2026-10-30 | Course vocabulary, note ontology and shapes; registration with SHA-256 | Eylem Sarıbal |
| 2026-11-13 | Daily Bitcoin signet timestamps and the public proof page | Burak Sami Şirin |
| 2026-11-27 | AI tagger, copy warning and topic search | Aleyna Cebeci |
| 2026-12-11 | Pilot with 3rd- and 4th-year volunteers, evaluation report and tagged release v1.0.0 | Arda Özcan |

| Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- |
| A copier registers a note before its real author does | Medium | High | authors register on the day they write; the copy warning links later copies to the earlier proof; the exclusions state what a timestamp cannot prove |
| The AI suggests wrong topics | Medium | Medium | topics must come from the SKOS scheme, the author confirms every tag, and the evaluation set measures accuracy in CI |
| Students upload slides or textbook pages instead of their own notes | Medium | Medium | upload rules, a report button and removal from the archive; only hashes are on chain, so removal is complete |
| Too few students use it to make search useful | Medium | High | pilot in a quiz week with volunteers from the 3rd- and 4th-year groups and seed the archive with the team's own notes |
| The signet faucet or node is unavailable | Medium | Low | keep a funded test wallet and fall back to regtest for demonstrations |

Repository: https://github.com/aozcan4482/noteproof — Confirmed on GitHub 2026-12-10 (public, created 2026-10-16)

## References

1. Nakamoto, S. (2008). Bitcoin: A Peer-to-Peer Electronic Cash System.
2. Antonopoulos, A. M. & Harding, D. A. (2023). Mastering Bitcoin, 3rd ed. O'Reilly.
3. Haber, S. & Stornetta, W. S. (1991). How to time-stamp a digital document. Journal of Cryptology 3(2).
4. Bayer, D., Haber, S. & Stornetta, W. S. (1993). Improving the efficiency and reliability of digital time-stamping. In Sequences II, Springer.
5. Todd, P. (2016). OpenTimestamps: Scalable, Trust-Minimized, Distributed Timestamping with Bitcoin.
6. Alm, K. (2019). BIP 325: Signet. Bitcoin Improvement Proposals.
7. W3C (2013). PROV-O: The PROV Ontology. W3C Recommendation.
8. W3C (2009). SKOS Simple Knowledge Organization System Reference. W3C Recommendation.
9. W3C (2017). Shapes Constraint Language (SHACL). W3C Recommendation.
10. Law No. 6698 on the Protection of Personal Data (KVKK), Türkiye.

## Self-assessment

| Part | Weight | Grade | Criteria met |
| --- | --- | --- | --- |
| Team and work | 10% | 86/100 | 11 of 12 |
| Mission | 10% | 100/100 | 7 of 7 |
| Scope | 10% | 100/100 | 8 of 8 |
| Goal | 10% | 100/100 | 7 of 7 |
| Objective | 10% | 100/100 | 3 of 3 |
| Backlog | 15% | 100/100 | 10 of 10 |
| Course-specific | 5% | 100/100 | 1 of 1 |
| Plan and references | 5% | 100/100 | 3 of 3 |
| Delivery and evidence | 25% | 100/100 | 6 of 6 |
| Overall | 100% | 98.6/100 |  |

### Member grades (Final submission)

Project grade 100 (50%), team grade 86 (20%), individual contribution (30%).

| Member | Student number | Individual | Member grade |
| --- | --- | --- | --- |
| Arda Özcan | 2200004482 | 100 | 97.2 |
| Aysu Akdüzen | 2200004962 | 100 | 97.2 |
| Eylem Sarıbal | 2000003742 | 79 | 90.9 |
| Aleyna Cebeci | 2100002803 | 100 | 97.2 |
| Burak Sami Şirin | 2200004655 | 100 | 97.2 |
| Erdener Çimen | 2200004744 | 100 | 97.2 |
| Emine Esra Çiçek | 2100004506 | 100 | 97.2 |

