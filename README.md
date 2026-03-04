
# AI Governance Strategy Dashboard (2015–2026)

## Overview

This project explores how AI innovation, regulatory intensity, and incident exposure interact across major economies from 2015–2026.

Rather than treating AI governance as a qualitative discussion, this project operationalizes governance into measurable signals and constructs a structured country-year dataset to support comparative analysis.

The result is a reproducible analytics pipeline feeding an interactive Tableau dashboard.

---

## Problem Statement

Public discourse around AI governance often focuses on policy narratives rather than measurable structure.

This project asks:

> Can we decompose AI governance into quantifiable components and model the structural tension between innovation and oversight?

---

## Methodology

The governance framework was constructed using three primary composite indices:

### 1️. Innovation Intensity

Proxy signals representing AI development momentum and deployment scaling.

### 2️. Regulation Intensity

Indicators capturing regulatory response, oversight mechanisms, and governance activity.

### 3️. Incident Severity Exposure

Aggregated measures of AI-related failures, risks, or adverse events.

Each index was normalized and combined into a structured country-year dataset (2015–2026).

---

## Governance Positioning Matrix

A quadrant-based positioning model was designed to classify countries by:

* High Innovation / Low Regulation
* High Innovation / High Regulation
* Low Innovation / High Regulation
* Low Innovation / Low Regulation

This allows analysis of strategic posture shifts over time.

---

## Architecture

```
Raw Data → Preprocessing → Metric Construction → Normalization → Clean Output → Tableau Dashboard
```

### Components

* `scripts/preprocess.py`
  Cleans and structures base datasets

* `scripts/compute_metrics.py`
  Constructs composite governance indices

* `scripts/refresh.py`
  End-to-end refresh pipeline

* `data_clean/`
  Tableau-ready outputs

* `tableau/`
  Interactive dashboard workbook

---

## Reproducibility

To regenerate outputs:

```bash
python -m scripts.refresh
```

This pipeline ensures consistent metric recalculation and dataset refresh.

---

## Key Insight

Preliminary analysis suggests that rapid innovation scaling without proportional regulatory adjustment correlates with higher volatility in incident exposure.

This raises a broader systems question:

Are national AI strategies optimizing for acceleration, or long-term resilience?

---

## Live Dashboard

Tableau Public Link:
[https://public.tableau.com/views/AI_Governance_Strategy_Dashboard/AIGovernanceDashboard?:showVizHome=no](https://public.tableau.com/views/AI_Governance_Strategy_Dashboard/AIGovernanceDashboard?:showVizHome=no)

---

## Future Work

* Add predictive risk modeling
* Introduce scenario simulations
* Expand country coverage
* Integrate external regulatory datasets

---

## Positioning

This project sits at the intersection of:

• Data Engineering
• Composite Metric Design
• AI Risk Analytics
• Governance Strategy
• Interactive Decision Support

