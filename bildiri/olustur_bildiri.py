"""ICMUSTED 2026 bildirisini kongrenin Word şablonundan üretir (şablonun biçimi korunur).

    py -X utf8 -I bildiri/olustur_bildiri.py
    → bildiri/ICMUSTED2026_bildiri.docx

Metni değiştirmek için aşağıdaki İÇERİK bölümünü düzenleyip yeniden çalıştırın.
Biçim (yazı tipi, boyut, kenar, üst/alt bilgi, numaralandırma) şablondaki örnek paragraflardan kopyalanır.
Köşeli parantezli [ ... ] alanlar yazarların dolduracağı yerlerdir.
"""
import copy
import pathlib

import docx
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

KLASOR = pathlib.Path(__file__).resolve().parent
SABLON = KLASOR / "kongre" / "Full_Text_Template_ICMUSTED2026.docx"
CIKTI = KLASOR / "ICMUSTED2026_bildiri.docx"
TABLO_GENISLIK = 9070  # A4 - 2x2,5 cm (dxa)

# ----------------------------------------------------------------------------- İÇERİK
BASLIK = ("Source-Grounded Retrieval-Augmented Generation For Turkish Regulatory Texts: "
          "Comparing Retrieval Strategies And Large Language Models")
YAZARLAR = [("Eren Coskun", "1"), ("Kenan Tasavli", "2")]
KURUMLAR = ["1Department of Computer Engineering, Bursa Technical University, Bursa, Turkiye",
            "2Department of Artificial Intelligence and Machine Learning, Bursa Technical University, Bursa, Turkiye"]  # Kenan teyit etmeli
SORUMLU = "Corresponding author: Eren Coskun (e-mail: eren.coskun@iletisimyazilim.com)"

OZET = (
    "Large language models (LLMs) are increasingly used to answer questions about financial regulations, "
    "but without access to the source text they often give unsupported answers and incorrect legal citations. "
    "This study builds and evaluates a source-grounded retrieval-augmented generation (RAG) system for Turkish "
    "banking regulations. A structured corpus of 13 regulatory documents (laws, regulations, communiques and board "
    "decisions) was constructed, comprising 565 article-level units with paragraph and page references. A test set "
    "of 100 questions written from customer, bank staff and expert perspectives was prepared; 14 of the questions "
    "cannot be answered from the corpus and 6 contain a false premise. Two chunking strategies (article and paragraph "
    "level) and four retrieval methods were compared, and paragraph-level chunks with the multilingual-e5-large "
    "embedding model gave the best result (Hit@5 = 0.93). Three LLMs, gpt-6.1-terra, deepseek-flash and the locally served Gemma 4, were evaluated "
    "with and without the retrieved context. Answers were scored blindly by a closed-source LLM judge, and a sample "
    "of the judgments was verified by the authors. Retrieval raised answer accuracy from 27.3-47.7 to 78.5-84.9 "
    "points, increased the share of correct citations from 9-42% to 92-94%, reduced wrong citations to 1.2% for all "
    "models, and enabled the models to state that the answer is not in the sources for 93-100% of the unanswerable "
    "questions. The small locally hosted model benefited the most. The results show that a simple RAG pipeline makes "
    "LLM answers on Turkish banking regulations substantially more accurate and traceable."
)
ANAHTAR = "Retrieval-augmented generation, Banking regulation, Turkish language processing, Large language models, Citation accuracy"
ETIKET = {"ozet": "Abstract", "anahtar": "Keywords: ", "kaynak": "References", "tablo": "Table"}

# Gövde: ("h1", metin) | ("h2", metin) | ("p", metin veya [(metin, {"b":..,"i":..}), ...]) | ("tablo", no, başlık, satırlar)
GOVDE = [
    ("h1", "1. INTRODUCTION"),
    ("p", "Banking in Turkiye is governed by a large and frequently amended body of laws, regulations, communiques "
          "and board decisions issued by the Grand National Assembly, the Banking Regulation and Supervision Agency "
          "(BRSA) and the Central Bank of the Republic of Turkiye (CBRT). Customers and bank employees regularly need "
          "precise answers from these texts, such as the maximum fee a bank may charge, the minimum payment rate of a "
          "credit card or the retention period of ATM camera records. Large language models (LLMs) answer such "
          "questions fluently, but when they rely only on their parametric knowledge they may produce outdated or "
          "invented rules and cite articles that do not exist. Even commercial legal research tools built on LLMs "
          "have been shown to hallucinate in a considerable share of queries [1]."),
    ("p", "Retrieval-augmented generation (RAG) addresses this problem by retrieving relevant passages from a document "
          "collection and conditioning the model's answer on them [2]. In the regulatory domain, English datasets and "
          "shared tasks have been proposed for retrieving obligations and generating grounded answers [3], [4]. "
          "Related work has studied how to evaluate citations in generated text [5], how to teach models to refuse "
          "when the context does not contain the answer [6] and how to measure abstention behaviour [7]. Practical "
          "studies have also compared retrieval configurations [8] and reported common failure points of RAG systems "
          "[9]. For Turkish, recent work has compared chunking and embedding strategies [10], but to the best of our "
          "knowledge there is no evaluation of source-cited question answering on Turkish banking regulations that "
          "also measures abstention on unanswerable questions."),
    ("p", "The contributions of this study are: (i) a structured corpus of 13 Turkish banking regulations and a "
          "100-question test set with gold article and paragraph labels, including unanswerable and false-premise "
          "questions; (ii) a comparison of two chunking strategies and four retrieval methods; and (iii) an "
          "evaluation of three LLMs with and without retrieval in terms of answer accuracy, abstention, citation "
          "accuracy and faithfulness to the retrieved sources."),

    ("h1", "2. MATERIAL AND METHOD"),
    ("h2", "2.1. Corpus"),
    ("p", "The corpus covers consumer-facing areas of banking: general banking law, credit cards, consumer loans, "
          "deposits, fees, electronic banking, personal data protection and anti-money laundering (Table 1). The "
          "official PDF versions were downloaded from the legislation portal of the Presidency and the websites of "
          "the BRSA and the CBRT. Each document was parsed with PyMuPDF into article-level units; each unit keeps its "
          "paragraphs and sub-paragraphs, page range, title and position in the document hierarchy, and repealed "
          "articles are marked. The corpus contains 565 units and about 98,000 words. Four of the units are "
          "repealed articles and are excluded from retrieval; the remaining 561 active units contain 1,651 "
          "paragraphs, and 44 of them have no paragraph division. The corpus was frozen as version 1.0 with "
          "checksums, and all experiments read only this version."),
    ("tablo", 1, "Documents in the corpus (BRSA: Banking Regulation and Supervision Agency, CBRT: Central Bank of the "
                 "Republic of Turkiye, MASAK: Financial Crimes Investigation Board)",
     [["Document", "Type", "Units"],
      ["Banking Law No. 5411", "Law", "214"],
      ["Bank Cards and Credit Cards Law No. 5464", "Law", "57"],
      ["Personal Data Protection Law No. 6698", "Law", "39"],
      ["Regulation on Credit Operations of Banks (BRSA)", "Regulation", "21"],
      ["Regulation on the Acceptance of Deposits and Participation Funds (BRSA)", "Regulation", "15"],
      ["Regulation on Information Systems and Electronic Banking Services of Banks (BRSA)", "Regulation", "49"],
      ["Regulation on Bank Cards and Credit Cards (BRSA)", "Regulation", "50"],
      ["Regulation on Measures Against Laundering Proceeds of Crime and Financing of Terrorism (MASAK)", "Regulation", "64"],
      ["Communique on Fees Charged to Financial Consumers No. 2020/7 (CBRT)", "Communique", "20"],
      ["Annex 1 of Communique No. 2020/7: Product and Service Classes (CBRT)", "Annex", "6"],
      ["Communique on Maximum Interest Rates in Credit Card Transactions No. 2020/16 (CBRT)", "Communique", "20"],
      ["Board Decision No. 11605 on Credit Card Minimum Payment Rates (BRSA)", "Board decision", "6"],
      ["Board Decision No. 11366 on Restructuring of Card Debts and Consumer Loans (BRSA)", "Board decision", "4"],
      ["Total", "", "565"]], [6370, 1600, 1100]),

    ("h2", "2.2. Test Set"),
    ("p", "The two authors each wrote 50 questions. Every question has a gold answer, a list of key facts and one or "
          "more gold supporting units (document, article, paragraph, page and a verbatim quote). The questions are "
          "written from three perspectives, customer (49), bank staff (27) and expert (24), and are labelled easy "
          "(34), medium (41) or hard (25). Six question types were used (Table 2). Unanswerable questions concern "
          "realistic topics whose answer is not in the corpus; the correct behaviour is to state that the sources do "
          "not contain the answer. False-premise questions contain an incorrect assumption that must be corrected. "
          "An automatic check confirmed that every gold quote occurs verbatim in the cited unit, and all questions "
          "were reviewed again before freezing the set."),
    ("tablo", 2, "Question types in the test set",
     [["Question type", "Description", "Count"],
      ["Single-article fact", "Answer is a fact in one article", "32"],
      ["Single-article condition", "Answer depends on a condition or exception in one article", "20"],
      ["Multi-article, same document", "Answer combines two or more articles of one document", "14"],
      ["Multi-document", "Answer combines provisions of different documents", "14"],
      ["False premise", "Question contains an incorrect assumption", "6"],
      ["Unanswerable", "Answer is not in the corpus", "14"],
      ["Total", "", "100"]], [2600, 5470, 1000]),

    ("h2", "2.3. Chunking and Retrieval"),
    ("p", "Two chunk sets were derived from the 561 active units. The article-level set contains one chunk per unit "
          "(561 chunks). In the paragraph-level set each paragraph forms a chunk and each unit without paragraphs "
          "forms a single chunk (1,695 chunks); 11 fragments shorter than 15 characters were removed during "
          "cleaning, leaving 1,684 chunks. Each chunk starts with a short label giving its article and paragraph "
          "number. Four retrieval methods were applied to each set: BM25 with "
          "Turkish-aware lowercasing [11]; dense retrieval with BAAI/bge-m3 [12]; dense retrieval with "
          "intfloat/multilingual-e5-large [13], using its query and passage prefixes; and a hybrid of BM25 and the "
          "better dense model of each set combined by reciprocal rank fusion with k = 60 [14]. Dense vectors were "
          "stored in a Qdrant collection with cosine similarity."),
    ("p", "Retrieval was evaluated on the 86 answerable questions with Hit@k (a gold unit is among the first k "
          "results), Recall@5 (share of the gold units found in the first five results) and mean reciprocal rank at "
          "10 (MRR@10). The configuration used in the rest of the study was selected with a composite score "
          "(0.30 Hit@1 + 0.30 Recall@5 + 0.25 MRR@10 + 0.15 nDCG@5, where nDCG is the normalized discounted "
          "cumulative gain); all of these values are given in Table 3."),

    ("h2", "2.4. Answer Generation"),
    ("p", "Three LLMs with different access and cost profiles were compared: gpt-6.1-terra (OpenAI API, reasoning "
          "model, default temperature), deepseek-flash (DeepSeek API, thinking mode, temperature 0) and Gemma 4 "
          "26B-A4B quantized to 4 bits with activation-aware weight quantization (AWQ) and served on a local server with vLLM (temperature 0). Claude models were "
          "not candidates because a Claude model was used as the judge. Each model answered all 100 questions in two "
          "settings. In the closed-book setting no document was given; the system prompt asked the model to answer "
          "from its knowledge of Turkish banking law, to say that it does not know when unsure, to correct false "
          "premises and to cite the law and article it relied on. In the RAG setting the first five paragraphs "
          "returned by the selected retriever were added to the prompt, each with the document name, article, "
          "paragraph and page; the model was instructed to answer only from these sources, to state when they do not "
          "contain the answer and to cite the document and article. All prompts were in Turkish, and all models "
          "received exactly the same retrieved context."),

    ("h2", "2.5. Evaluation"),
    ("p", "Answers were scored with the LLM-as-a-judge approach [15], [16]. For each setting the 300 answers were "
          "anonymized, shuffled and divided among three instances of a closed-source judge model (Claude Sonnet "
          "5.5). The judge saw the question, the gold answer, the key facts and the gold citations, and in the RAG "
          "setting also the five passages given to the model. It assigned accuracy (1: all key facts correct, 0.5: "
          "main fact correct but a key fact missing or a secondary claim wrong, 0: wrong, missing or refused), a "
          "refusal flag, a citation label (correct, partial, wrong, none) and, for RAG, faithfulness (all factual "
          "claims supported by the given passages, partially supported or unsupported). A stronger model of the same "
          "family (Claude Opus 5.5) audited the items the judges marked as uncertain, all partial citations, all "
          "unfaithful and zero-score answers and a random sample (88 of 300 in the RAG setting); 27 labels were "
          "corrected, mostly to apply one consistent rule for extra citations. Finally, one of the authors manually checked "
          "a stratified sample of 20 judgments covering all models, score levels and unanswerable questions, and "
          "agreed with all 20 (95% confidence interval lower bound of about 83%)."),
    ("p", "The reported metrics are: accuracy, the mean score on the 86 answerable questions multiplied by 100; fully "
          "correct, the share of answerable questions with score 1; abstention, the share of the 14 unanswerable "
          "questions correctly declined; over-refusal, the share of answerable questions the model declined; correct "
          "and wrong citation rates on answerable questions; and faithfulness, the share of answers with factual "
          "claims that are fully supported by the passages."),

    ("h1", "3. RESULTS"),
    ("h2", "3.1. Retrieval"),
    ("p", "Table 3 shows the retrieval results for the article and paragraph chunk sets. Dense models clearly "
          "outperform BM25; the rich inflectional morphology of Turkish makes exact word matching unreliable without "
          "stemming. The hybrid method did not improve on the dense models because the weaker BM25 ranking pulled "
          "relevant passages down. Paragraph chunks with multilingual-e5-large gave the best Hit@1, Hit@5, MRR@10, "
          "nDCG@5 and composite score (0.792) and was selected; article chunks with bge-m3 had a slightly higher "
          "Recall@5. With the selected "
          "configuration a gold article appears among the first five paragraphs for 96.5% of the answerable "
          "questions, and 87.4% of all gold articles are retrieved."),
    ("tablo", 3, "Retrieval results on 86 answerable questions",
     [["Chunks", "Method", "Hit@1", "Hit@5", "Recall@5", "MRR@10", "nDCG@5", "Composite"],
      ["Paragraph", "BM25", "0.384", "0.593", "0.497", "0.463", "0.428", "0.444"],
      ["Paragraph", "bge-m3", "0.698", "0.895", "0.792", "0.788", "0.736", "0.754"],
      ["Paragraph", "multilingual-e5-large", "0.744", "0.930", "0.823", "0.824", "0.772", "0.792"],
      ["Paragraph", "Hybrid (BM25 + e5)", "0.593", "0.779", "0.677", "0.677", "0.618", "0.643"],
      ["Article", "BM25", "0.453", "0.674", "0.612", "0.544", "0.500", "0.531"],
      ["Article", "bge-m3", "0.663", "0.884", "0.839", "0.755", "0.688", "0.742"],
      ["Article", "multilingual-e5-large", "0.651", "0.884", "0.800", "0.753", "0.663", "0.723"],
      ["Article", "Hybrid (BM25 + bge-m3)", "0.616", "0.814", "0.750", "0.702", "0.636", "0.681"]],
     [1000, 2560, 918, 918, 918, 918, 918, 900]),

    ("h2", "3.2. Answer Quality With and Without Retrieval"),
    ("p", "Table 4 compares the two settings. Without documents the models answered fewer than half of the questions "
          "correctly and their citations were often wrong; Gemma 4 cited a non-matching article in more than half of "
          "the answerable questions and almost never admitted that it did not know. gpt-6.1-terra and deepseek-flash "
          "were more cautious but declined about a third of the answerable questions. With retrieval, accuracy rose "
          "by 35 to 52 points, wrong citations fell to 1.2% for every model and the over-refusal rate of the two "
          "API models dropped from about one third to 5.8-7.0% (3.5% for Gemma 4). All models declined almost all unanswerable questions instead of inventing an answer. The "
          "largest gain was observed for the small locally hosted Gemma 4, whose accuracy increased from 27.3 to 78.5."),
    ("tablo", 4, "Answer quality in the closed-book (CB) and RAG settings (accuracy in points, other values in %)",
     [["Model", "Setting", "Accuracy", "Fully correct", "Abstention", "Over-refusal", "Correct citation", "Wrong citation", "Faithful"],
      ["gpt-6.1-terra", "CB", "47.7", "33.7", "50.0", "36.0", "41.9", "27.9", "-"],
      ["gpt-6.1-terra", "RAG", "82.6", "72.1", "100.0", "7.0", "94.2", "1.2", "100.0"],
      ["deepseek-flash", "CB", "32.6", "15.1", "28.6", "33.7", "22.1", "25.6", "-"],
      ["deepseek-flash", "RAG", "84.9", "76.7", "100.0", "5.8", "94.2", "1.2", "94.9"],
      ["Gemma 4", "CB", "27.3", "11.6", "14.3", "1.2", "9.3", "52.3", "-"],
      ["Gemma 4", "RAG", "78.5", "64.0", "92.9", "3.5", "91.9", "1.2", "91.3"]],
     [1700, 760, 920, 940, 1000, 950, 1000, 950, 850]),
    ("p", "Table 5 breaks the RAG accuracy down by question type. Single-article questions are answered well by all "
          "models, while questions that require combining several articles or documents remain the main weakness, "
          "with 64-79 points. A likely reason is that the first five paragraphs do not always contain all of "
          "the required provisions."),
    ("tablo", 5, "Accuracy in the RAG setting by question type",
     [["Question type", "n", "gpt-6.1-terra", "deepseek-flash", "Gemma 4"],
      ["Single-article fact", "32", "89.1", "90.6", "87.5"],
      ["Single-article condition", "20", "87.5", "90.0", "80.0"],
      ["Multi-article, same document", "14", "67.9", "71.4", "64.3"],
      ["Multi-document", "14", "75.0", "78.6", "67.9"],
      ["False premise", "6", "83.3", "83.3", "83.3"],
      ["Unanswerable", "14", "100.0", "100.0", "92.9"]],
     [3170, 700, 1730, 1730, 1740]),
    ("p", "The accuracy difference between deepseek-flash and gpt-6.1-terra (2.3 points) is smaller than the "
          "sampling error of a 86-question test set (about 4-5 points). A selection rule written before the scores "
          "were unblinded therefore compared the models on reliability next: gpt-6.1-terra was the only model whose "
          "answers were fully faithful to the sources in every case, and it was also faster (3.7 s against 8.2 s per "
          "answer on average), so it was chosen for the application. Gemma 4 remains an attractive option when data "
          "must not leave the institution."),

    ("h1", "4. CONCLUSION"),
    ("p", "This study shows that a simple RAG pipeline, consisting of paragraph-level chunks, a multilingual dense "
          "retriever and an instruction to answer only from the given sources, turns general-purpose LLMs into "
          "considerably more reliable assistants for Turkish banking regulations. The most important effect is not "
          "only higher accuracy but traceability: answers point to the correct article and the models stop "
          "inventing rules when the sources do not cover a question. This matters in banking, where an invented fee "
          "limit or deadline can mislead customers and staff. That a small model running on local hardware reaches a "
          "level close to commercial models also makes such systems feasible for institutions that cannot send data "
          "to external services. Future work will address questions that require several provisions, for example "
          "with an agent that follows cross-references between articles, evaluate Turkish legal embedding models, "
          "extend the test set and deploy the system as a web service with source display."),
]

KAYNAKLAR = [
    [("V. Magesh, F. Surani, M. Dahl, M. Suzgun, C. D. Manning, and D. E. Ho, \"Hallucination-free? Assessing the "
      "reliability of leading AI legal research tools,\" ", {}), ("Journal of Empirical Legal Studies", {"i": True}),
     (", vol. 22, no. 2, pp. 216-242, 2025.", {})],
    [("P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, et al., \"Retrieval-augmented generation "
      "for knowledge-intensive NLP tasks,\" in ", {}), ("Advances in Neural Information Processing Systems", {"i": True}),
     (", vol. 33, 2020, pp. 9459-9474.", {})],
    [("T. Gokhan, K. Wang, I. Gurevych, and T. Briscoe, \"RIRAG: Regulatory information retrieval and answer "
      "generation,\" arXiv:2409.05677, 2024.", {})],
    [("T. Gokhan and T. Briscoe, \"Grounded answers from multi-passage regulations: Learning-to-rank for regulatory "
      "RAG,\" in ", {}), ("Proc. Natural Legal Language Processing Workshop (NLLP 2025)", {"i": True}),
     (", 2025, pp. 135-146.", {})],
    [("T. Gao, H. Yen, J. Yu, and D. Chen, \"Enabling large language models to generate text with citations,\" in ", {}),
     ("Proc. Conf. Empirical Methods in Natural Language Processing (EMNLP)", {"i": True}), (", 2023.", {})],
    [("M. Song, S. H. Sim, R. Bhardwaj, H. L. Chieu, N. Majumder, and S. Poria, \"Measuring and enhancing "
      "trustworthiness of LLMs in RAG through grounded attributions and learning to refuse,\" in ", {}),
     ("Proc. Int. Conf. Learning Representations (ICLR)", {"i": True}), (", 2025.", {})],
    [("B. Wen, J. Yao, S. Feng, C. Xu, Y. Tsvetkov, B. Howe, and L. L. Wang, \"Know your limits: A survey of "
      "abstention in large language models,\" arXiv:2407.18418, 2024.", {})],
    [("X. Wang, Z. Wang, X. Gao, et al., \"Searching for best practices in retrieval-augmented generation,\" in ", {}),
     ("Proc. Conf. Empirical Methods in Natural Language Processing (EMNLP)", {"i": True}), (", 2024, pp. 17716-17736.", {})],
    [("S. Barnett, S. Kurniawan, S. Thudumu, Z. Brannelly, and M. Abdelrazek, \"Seven failure points when engineering "
      "a retrieval augmented generation system,\" in ", {}),
     ("Proc. IEEE/ACM 3rd Int. Conf. AI Engineering (CAIN)", {"i": True}), (", 2024, pp. 194-199.", {})],
    [("M. S. Turkel, F. N. Korkmaz, and A. T. Bayrak, \"Comparing chunking and embedding strategies for Turkish RAG "
      "systems,\" arXiv:2608.26192, 2026.", {})],
    [("S. Robertson and H. Zaragoza, \"The probabilistic relevance framework: BM25 and beyond,\" ", {}),
     ("Foundations and Trends in Information Retrieval", {"i": True}), (", vol. 3, no. 4, pp. 333-389, 2009.", {})],
    [("J. Chen, S. Xiao, P. Zhang, K. Luo, D. Lian, and Z. Liu, \"M3-Embedding: Multi-linguality, multi-functionality, "
      "multi-granularity text embeddings through self-knowledge distillation,\" in ", {}),
     ("Findings of the Association for Computational Linguistics: ACL 2024", {"i": True}), (", 2024, pp. 2318-2335.", {})],
    [("L. Wang, N. Yang, X. Huang, L. Yang, R. Majumder, and F. Wei, \"Multilingual E5 text embeddings: A technical "
      "report,\" arXiv:2402.05672, 2024.", {})],
    [("G. V. Cormack, C. L. A. Clarke, and S. Buettcher, \"Reciprocal rank fusion outperforms Condorcet and individual "
      "rank learning methods,\" in ", {}), ("Proc. 32nd Int. ACM SIGIR Conf.", {"i": True}), (", 2009, pp. 758-759.", {})],
    [("L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang, Z. Wu, Y. Zhuang, et al., \"Judging LLM-as-a-judge with MT-Bench "
      "and Chatbot Arena,\" in ", {}), ("Advances in Neural Information Processing Systems", {"i": True}),
     (", vol. 36, 2023.", {})],
    [("J. Saad-Falcon, O. Khattab, C. Potts, and M. Zaharia, \"ARES: An automated evaluation framework for "
      "retrieval-augmented generation systems,\" in ", {}),
     ("Proc. Conf. North American Chapter of the Association for Computational Linguistics (NAACL)", {"i": True}),
     (", 2024.", {})],
]


# ----------------------------------------------------------------------------- ÜRETİM
def _metin_temizle(p):
    for c in list(p):
        if c.tag != qn("w:pPr"):
            p.remove(c)


def _run(rpr, metin, b=None, i=None, sup=False):
    r = OxmlElement("w:r")
    rp = copy.deepcopy(rpr) if rpr is not None else OxmlElement("w:rPr")
    for etiket, deger in (("w:b", b), ("w:i", i)):
        if deger is None:
            continue
        for e in rp.findall(qn(etiket)) + rp.findall(qn(etiket + "Cs")):
            rp.remove(e)
        if deger:
            rp.append(OxmlElement(etiket))
    if sup:
        v = OxmlElement("w:vertAlign")
        v.set(qn("w:val"), "superscript")
        rp.append(v)
    r.append(rp)
    t = OxmlElement("w:t")
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = metin
    r.append(t)
    return r


def _ilk_rpr(p):
    r = p.find(qn("w:r"))
    return r.find(qn("w:rPr")) if r is not None else None


def paragraf(ornek, parcalar, rpr=None):
    p = copy.deepcopy(ornek)
    rpr = rpr if rpr is not None else _ilk_rpr(ornek)
    _metin_temizle(p)
    if isinstance(parcalar, str):
        parcalar = [(parcalar, {})]
    for metin, f in parcalar:
        p.append(_run(rpr, metin, f.get("b"), f.get("i"), f.get("sup", False)))
    return p


def main():
    d = docx.Document(str(SABLON))
    P = d.paragraphs
    bul = lambda bas: next(p for p in P if p.text.startswith(bas))._p
    ex = {
        "baslik": P[0]._p, "bos": P[1]._p, "yazar": P[2]._p, "kurum": P[4]._p, "sorumlu": P[7]._p,
        "ozet_bas": P[9]._p, "ozet": P[10]._p, "anahtar": P[11]._p,
        "h1": bul("1. INTRODUCTION"), "h2": bul("2.1. Subsections"),
        "govde": bul("The paper size must be"), "tablo_bas": bul("Table 1. Caption"),
        "kaynak": bul("U. C. Hasar, G. Ozturk"), "bos_orta": P[42]._p,
        # boş satırlar şablondaki yerlerinden (boyutları farklı: başlık altı 14 pt, gövde 10 pt)
        "bos_yazar": P[3]._p, "bos_sorumlu": P[8]._p, "bos_ozet": P[12]._p, "bos_govde": P[15]._p,
    }
    govde_rpr = _ilk_rpr(ex["govde"])
    tablo_ornek = d.tables[0]._tbl
    body = d.element.body
    sect = body.find(qn("w:sectPr"))
    for e in list(body):
        if e is not sect:
            body.remove(e)
    ekle = lambda e: sect.addprevious(e)
    bos = lambda tur="bos_govde": ekle(copy.deepcopy(ex[tur]))

    ekle(paragraf(ex["baslik"], BASLIK))
    bos("bos")
    yazar_parca = []
    for i, (ad, no) in enumerate(YAZARLAR):
        yazar_parca += [(ad, {}), (no, {"sup": True})] + ([(", ", {})] if i < len(YAZARLAR) - 1 else [])
    ekle(paragraf(ex["yazar"], yazar_parca))
    bos("bos_yazar")
    # şablonda ilk run (rakam) üst simge; metin için üst simgesiz son run'ın biçimi kullanılır
    kurum_rpr = copy.deepcopy(ex["kurum"].findall(qn("w:r"))[-1].find(qn("w:rPr")))
    if kurum_rpr is None:
        kurum_rpr = OxmlElement("w:rPr")  # şablonda metin run'ı biçimsiz (paragraf varsayılanı)
    for v in kurum_rpr.findall(qn("w:vertAlign")):
        kurum_rpr.remove(v)
    for k in KURUMLAR:
        ekle(paragraf(ex["kurum"], [(k[0], {"sup": True}), (k[1:], {})], rpr=kurum_rpr))
    ekle(paragraf(ex["sorumlu"], SORUMLU))
    bos("bos_sorumlu")
    ekle(paragraf(ex["ozet_bas"], ETIKET["ozet"]))
    ekle(paragraf(ex["ozet"], OZET))
    ekle(paragraf(ex["anahtar"], [(ETIKET["anahtar"], {"b": True}), (ANAHTAR, {"b": False})], rpr=govde_rpr))
    bos("bos_ozet")
    bos("bos_ozet")

    for oge in GOVDE:
        tur = oge[0]
        if tur == "h1":
            ekle(paragraf(ex["h1"], oge[1]))
            bos()
        elif tur == "h2":
            ekle(paragraf(ex["h2"], oge[1]))
            bos()
        elif tur == "p":
            ekle(paragraf(ex["govde"], oge[1], rpr=govde_rpr))
            bos()
        elif tur == "tablo":
            _, no, baslik, satirlar, gen = oge
            ekle(paragraf(ex["tablo_bas"], [(f"{ETIKET['tablo']} {no}. ", {"b": True}), (baslik, {"b": False})]))
            ekle(tablo(tablo_ornek, satirlar, gen))
            ekle(copy.deepcopy(ex["bos_orta"]))
    # Kaynakça
    ekle(paragraf(ex["h1"], ETIKET["kaynak"]))
    bos()
    for parcalar in KAYNAKLAR:
        ekle(paragraf(ex["kaynak"], parcalar))
    d.save(str(CIKTI))
    print(CIKTI)


def tablo(ornek, satirlar, gen):
    t = copy.deepcopy(ornek)
    ornek_tr = t.findall(qn("w:tr"))[0]
    ornek_tc = ornek_tr.findall(qn("w:tc"))[0]
    for tr in t.findall(qn("w:tr")):
        t.remove(tr)
    tblpr = t.find(qn("w:tblPr"))
    tw = tblpr.find(qn("w:tblW"))
    tw.set(qn("w:w"), str(sum(gen)))
    tw.set(qn("w:type"), "dxa")
    grid = t.find(qn("w:tblGrid"))
    for g in list(grid):
        grid.remove(g)
    for w in gen:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(w))
        grid.append(gc)
    for ri, satir in enumerate(satirlar):
        tr = copy.deepcopy(ornek_tr)
        for tc in tr.findall(qn("w:tc")):
            tr.remove(tc)
        son = ri == len(satirlar) - 1 and satir[0] in ("Total", "Toplam")
        for ci, deger in enumerate(satir):
            tc = copy.deepcopy(ornek_tc)
            tcw = tc.find(qn("w:tcPr")).find(qn("w:tcW"))
            tcw.set(qn("w:w"), str(gen[ci]))
            tcw.set(qn("w:type"), "dxa")
            p = tc.find(qn("w:p"))
            yeni = paragraf(p, [(deger, {"b": ri == 0 or son})])
            # ilk sütun (metin) sola, sayılar ortaya
            jc = yeni.find(qn("w:pPr")).find(qn("w:jc")) if yeni.find(qn("w:pPr")) is not None else None
            if jc is not None and ci == 0 and ri > 0:
                jc.set(qn("w:val"), "left")
            tc.replace(p, yeni)
            tr.append(tc)
        t.append(tr)
    return t


if __name__ == "__main__":
    import sys
    if "tr" in sys.argv[1:]:
        # Türkçe kopya (hoca için): aynı şablon, içerik bildiri/icerik_tr.py'den
        sys.path.insert(0, str(KLASOR))
        import icerik_tr as _tr
        for _ad in ("BASLIK", "YAZARLAR", "KURUMLAR", "SORUMLU", "OZET", "ANAHTAR", "ETIKET", "GOVDE"):
            globals()[_ad] = getattr(_tr, _ad)
        CIKTI = KLASOR / "ICMUSTED2026_bildiri_TR.docx"
    main()
