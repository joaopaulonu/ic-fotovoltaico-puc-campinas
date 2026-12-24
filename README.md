# ☀️ Techno-Economic Feasibility of Solar Photovoltaic Systems

![Program](https://img.shields.io/badge/Program-PIBIC%2FCNPq-blue)
![Research Area](https://img.shields.io/badge/Research-Solar%20Photovoltaics-orange)
![Institution](https://img.shields.io/badge/Institution-PUC--Campinas-informational)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

---

<div align="center">
  <!-- Replace with a representative figure exported from the notebook -->
  <img width="600" alt="Solar Photovoltaic Research Preview" src="figs/preview.png" />
  <br>
  <em>Representative visualization from the research project.</em>
</div>

---

## 📄 Overview

This repository documents the undergraduate research project **"Study and Evaluation of Technical and Economic Feasibility Analysis Methods for the Implementation of Solar Photovoltaic Generation Systems"**, developed under the **PIBIC/CNPq Undergraduate Research Program** at the **Pontifical Catholic University of Campinas (PUC-Campinas)**.

The research is conducted under the supervision of **Prof. Carlos Alberto de Castro Junior**, within the **Climate and Energy in the Urban Environment (CEUrb)** research group.

The project investigates technical sizing procedures and economic-financial evaluation methods for small-scale photovoltaic generation systems, considering the Brazilian regulatory and energy context.

Its main purpose is to examine, compare, and organize the methodologies available in the scientific literature, establishing a consistent analytical framework that connects photovoltaic system sizing with economic feasibility assessment.

> 🎯 **Research objective:** Establish an integrated procedure for the technical dimensioning and economic-financial evaluation of small-scale solar photovoltaic generation systems.

---

## 🔬 1. Research Scope and Methodology

| Attribute | Description |
| :--- | :--- |
| **Research Title** | Study and Evaluation of Technical and Economic Feasibility Analysis Methods for the Implementation of Solar Photovoltaic Generation Systems |
| **Funding Program** | PIBIC/CNPq |
| **Research Period** | September 1, 2026 – August 31, 2027 |
| **Institution** | PUC-Campinas |
| **Research Group** | Climate and Energy in the Urban Environment (CEUrb) |
| **Research Area** | Solar Photovoltaic Generation |

### Research Approach

The research follows a literature-based methodological approach, focused on identifying, organizing, and comparing technical and economic evaluation methods applied to photovoltaic generation systems.

The literature analysis is structured around a five-phase **Scientific Content Extraction Protocol (PECC)**, which supports the systematic examination of the selected sources.

The main aspects investigated include:

- Photovoltaic system sizing and generation estimation.
- Performance indicators and technical evaluation criteria.
- Investment and operational costs.
- Economic-financial feasibility assessment.
- Financial indicators and investment return analysis.

### Current Research Progress

The preliminary research activities include:

- Review and synthesis of **23 secondary literature sources**.
- Application of the five-phase PECC methodology.
- Organization and comparison of technical and economic indicators.
- Development of preliminary tables and graphical representations.
- Implementation of **17 Python plotting routines** for visualizing information extracted from the reviewed literature.

The indicators considered in the literature analysis include:

| Indicator | Description |
| :--- | :--- |
| **PR** | Performance Ratio |
| **FDI** | Installed Power Density |
| **CAPEX** | Capital Expenditure |
| **Payback** | Investment Recovery Period |
| **IRR** | Internal Rate of Return |
| **NPV** | Net Present Value |

> ⚠️ **Research status:** The repository currently contains preliminary research documentation and literature-derived information. Independent simulation runs and field data collection have not yet been performed. Transcribed numerical values and graphical representations remain subject to verification.

---

## 🧱 2. Analytical Workflow and Computational Tools

The computational structure of the project is designed to organize the literature review, process extracted information, generate graphical representations, and support the verification of reported values.

### 🔹 Main Components

| Component | Technology / Format | Purpose |
| :--- | :--- | :--- |
| Research Notebook | Jupyter Notebook | Main research document, methodological notes, plotting routines, and verification procedures |
| Python Script | Python | Exported computational routines and reference implementation |
| PECC Records | Structured Documentation | Organization and extraction of information from the reviewed literature |
| Graphical Outputs | PNG / PDF | Visualization of technical and economic indicators |
| References | Scientific Literature | Bibliographic basis for the methodological analysis |

### 🔹 Data Analysis and Visualization

The project uses Python to organize and represent information extracted from the scientific literature.

The notebook contains 17 plotting routines (`plot_figure_01` through `plot_figure_17`), covering the graphical representation of selected technical and economic information.

These routines are intended to facilitate:

- Comparative analysis of photovoltaic evaluation methodologies.
- Visualization of technical and economic indicators.
- Identification of methodological differences between publications.
- Organization and interpretation of literature-derived information.

### 🗂️ Research Workflow

```mermaid
flowchart TD
    A["Scientific Literature<br/>23 Sources"]
    B["PECC<br/>Five-Phase Extraction"]
    C["Information Organization<br/>Tables and Indicators"]
    D["Python Data Processing"]
    E["Graphical Representations<br/>17 Plotting Routines"]
    F["Verification and Critical Review"]
    G["Technical and Economic<br/>Methodological Synthesis"]

    A --> B
    B --> C
    C --> D
    D --> E
    C --> F
    E --> F
    F --> G
```

> The workflow represents the current methodological organization of the research. Its computational and analytical components may be expanded as the project progresses.

---

## 📁 3. Repository Structure

```text
.
├── README.md
├── LICENSE
├── requirements.txt
│
├── notebooks/
│   └── relatorio_fotovoltaico.ipynb
│
├── src/
│   └── relatorio_fotovoltaico.py
│
├── docs/
│   └── pecc/
│       └── ...                       # PECC extraction records
│
└── figs/
    ├── preview.png
    └── ...                           # Exported graphical outputs
```

| Directory / File | Description |
| :--- | :--- |
| `notebooks/` | Main Jupyter Notebook containing the research documentation and computational routines. |
| `src/` | Python script exported from the original Google Colab environment. |
| `docs/pecc/` | Documentation and records related to the five-phase PECC extraction process. |
| `figs/` | Exported graphical representations in PNG and PDF formats. |
| `requirements.txt` | Python dependencies required by the project. |
| `LICENSE` | Project licensing information. |

> The repository structure may be updated as the research documentation and computational organization evolve.

---

## 🚀 4. How to Run

The primary computational environment for the project is **Google Colab**, using the Jupyter Notebook.

### Google Colab

1. Clone or download the repository.
2. Open `notebooks/relatorio_fotovoltaico.ipynb` in Google Colab.
3. Install the required dependencies, if necessary.
4. Execute the notebook cells sequentially.
5. Inspect the generated graphical outputs and verification results.

### Local Environment

To access the project locally:

```bash
# Clone the repository
git clone https://github.com/<username>/<repository>.git

# Enter the project directory
cd <repository>

# Install dependencies
pip install -r requirements.txt
```

Open the notebook using Jupyter:

```bash
jupyter notebook notebooks/relatorio_fotovoltaico.ipynb
```

> **Note:** The exported Python script may contain Google Colab-specific commands and requires adaptation before being executed directly as a standalone Python application.

---

## 🗺️ 5. Research Roadmap

- [x] Establish the initial research plan.
- [x] Organize the initial scientific literature corpus.
- [x] Apply the five-phase PECC extraction methodology.
- [x] Review and synthesize 23 secondary literature sources.
- [x] Develop preliminary graphical representations and 17 plotting routines.
- [ ] Complete the verification of transcribed numerical values.
- [ ] Resolve pending methodological notes and documentation inconsistencies.
- [ ] Consolidate technical and economic evaluation criteria.
- [ ] Adapt computational routines for independent local execution.
- [ ] Conduct independent photovoltaic system simulations.
- [ ] Evaluate the applicability of the consolidated methodology.
- [ ] Complete the final research report and institutional documentation.

---

## 👥 6. Research Team and Institutional Context

| Role | Name | Affiliation |
| :--- | :--- | :--- |
| **Undergraduate Research Fellow** | João Paulo Nunes Andrade | Computer Engineering, PUC-Campinas |
| **Research Advisor** | Prof. Carlos Alberto de Castro Junior | PUC-Campinas |
| **Research Group** | Climate and Energy in the Urban Environment (CEUrb) | PUC-Campinas |

**Funding:** National Council for Scientific and Technological Development (CNPq), through the PIBIC Undergraduate Research Program.

---

## 🤖 7. Artificial Intelligence Disclosure

Artificial intelligence tools were used as auxiliary resources during code standardization, text revision, and notebook organization, as documented in the partial research report.

The research methodology, interpretation of scientific sources, technical claims, and numerical information remain subject to critical review and human verification.

---

## 🙏 8. Acknowledgments

This research is supported by the **National Council for Scientific and Technological Development (CNPq)**, Brazil, through the **Institutional Program for Scientific Initiation Scholarships (PIBIC)**.

The author also acknowledges the support and academic guidance provided by PUC-Campinas and the CEUrb research group.

---

## 📚 9. References

The scientific references used in this research are documented in the research report and associated PECC extraction records.

For the complete bibliographic information, consult the project's research documentation.

---

## 📜 License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for further information.

---

## 📬 Contact

<div align="center">
  <a href="mailto:joao.pna@puccampinas.edu.br">
    <img src="https://img.shields.io/badge/-Email-%23333?style=for-the-badge&logo=gmail&logoColor=white" alt="Email">
  </a>
  <a href="https://github.com/seu-usuario">
    <img src="https://img.shields.io/badge/-GitHub-%23181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
  </a>
</div>
