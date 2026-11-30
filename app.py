
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

import plotly.io as pio

pio.templates["vitipred"] = go.layout.Template(
    layout=go.Layout(
        paper_bgcolor="#081321",
        plot_bgcolor="#112337",
        font=dict(
            color="#E2E8F0",
            size=13
        ),
        colorway=[
            "#2DD4BF",
            "#38BDF8",
            "#F59E0B",
            "#F87171",
            "#A78BFA",
            "#94A3B8"
        ],
        xaxis=dict(
            gridcolor="#26384B",
            zerolinecolor="#64748B"
        ),
        yaxis=dict(
            gridcolor="#26384B",
            zerolinecolor="#64748B"
        )
    )
)

pio.templates.default = "vitipred"

import joblib
import json

from pathlib import Path

# =========================================
# APPLICATION CONFIGURATION
# =========================================

st.set_page_config(
    page_title="VitiPred | Research Platform",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent
R = ROOT / "results"
DATA = ROOT / "data/processed"

SKIN = R / "skin_limma"
ENRICH = SKIN / "updated_enrichment"

EXT = R / "external_validation/GSE65127"

ML = R / "updated_ML/model_evaluation"
XAI = R / "updated_ML/explainable_AI"

PRIMARY = ["CXCL10", "CXCL9", "STAT1"]

GENES = [
    "CXCL10", "CXCL9", "STAT1",
    "GZMB", "IFNG", "IL15"
]

# =========================================
# DASHBOARD STYLE
# =========================================

st.markdown("""

<style>

.stApp {
    background: #081321;
    color: #E2E8F0;
}

.block-container {
    max-width: 1500px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #0D1D2D;
    border-right: 1px solid #26384B;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #112337, #152C40
    );
    border: 1px solid #294258;
    border-radius: 16px;
    padding: 20px;
}

[data-testid="stMetricValue"] {
    color: #2DD4BF;
    font-weight: 700;
}

h1 {
    color: #F1F5F9;
    letter-spacing: -1.5px;
}

h2, h3 {
    color: #E2E8F0;
    letter-spacing: -0.5px;
}

.stDownloadButton button,
.stButton button {
    border-radius: 10px;
    border: 1px solid #2DD4BF;
}

[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stSidebar"] label {
    padding-top: 4px;
    padding-bottom: 4px;
}

.viti-eyebrow {
    color: #2DD4BF;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
}

.viti-card {
    background: #112337;
    border: 1px solid #294258;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
}

</style>

""", unsafe_allow_html=True)

# =========================================
# REUSABLE FUNCTIONS
# =========================================

@st.cache_data
def load_csv(path):
    return pd.read_csv(path, low_memory=False)

def read_table(path):
    path = Path(path)

    if not path.is_file():
        st.warning(f"File unavailable: {path.name}")
        return pd.DataFrame()

    try:
        return load_csv(str(path))
    except Exception as e:
        st.error(str(e))
        return pd.DataFrame()

def table(path, search=False):

    df = read_table(path)

    if df.empty:
        return df

    if search:

        query = st.text_input(
            "Search table",
            key=str(path)
        )

        if query:
            mask = df.astype(str).apply(
                lambda col: col.str.contains(
                    query,
                    case=False,
                    regex=False
                )
            ).any(axis=1)

            df = df[mask]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download CSV",
        df.to_csv(index=False),
        file_name=Path(path).name,
        mime="text/csv",
        key="download_" + str(path)
    )

    return df

def figure(path, caption=None):

    path = Path(path)

    if path.is_file():

        st.image(
            str(path),
            caption=caption,
            use_container_width=True
        )

        st.download_button(
            "Download figure",
            path.read_bytes(),
            file_name=path.name,
            key="figure_" + str(path)
        )

    else:

        st.warning(
            f"Figure unavailable: {path.name}"
        )

def research_warning():

    st.warning(
        "Research use only. VitiPred is not a "
        "validated clinical diagnostic system."
    )

def section(title, description=None):

    st.header(title)

    if description:
        st.caption(description)

# =========================================
# SIDEBAR NAVIGATION
# =========================================

st.sidebar.title("🧬 VitiPred")

st.sidebar.caption(
    "Explainable Bioinformatics Research Platform"
)

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Research modules",
    [
        "Overview",
        "Datasets",
        "Differential Expression",
        "Immune Signature",
        "Functional Enrichment",
        "PPI Network",
        "Cross-Tissue Analysis",
        "External Validation",
        "Machine Learning",
        "Explainable AI",
        "Upload & Analysis",
        "Reports & Methodology"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "Jamia Hamdard, New Delhi"
)

st.sidebar.caption(
    "Computational & Systems Biology "
    "and Bioinformatics"
)

st.sidebar.caption("Research Edition v2.0")

# =========================================
# 1. OVERVIEW
# =========================================

if page == "Overview":

    st.markdown(
        '<div class="viti-eyebrow">'
        'COMPUTATIONAL BIOLOGY · EXPLAINABLE AI'
        '</div>',
        unsafe_allow_html=True
    )
    st.title("🧬 VitiPred")

    st.subheader(
        "An Explainable AI-Based Bioinformatics "
        "Platform for Immune Signature "
        "Analysis in Vitiligo"
    )

    research_warning()

    a, b, c, d = st.columns(4)

    a.metric("GEO datasets", 3)
    b.metric("Biological samples", 84)
    c.metric("Shared genes", "7,320")
    d.metric("Matched skin pairs", 25)

    a, b, c, d = st.columns(4)

    a.metric("Best discovery CV accuracy", "96%")
    b.metric("External accuracy", "50%")
    c.metric("Exploratory external AUC", "0.82")
    d.metric("Paired ranking (8/10)", "80%")

    st.caption(
        "The best internal accuracy belongs to "
        "Genome-wide Linear SVM. The external "
        "AUC and paired ranking belong to the "
        "exploratory pathway model."
    )

    st.subheader("Research workflow")


    st.markdown("""
<div class="viti-card">

**01 — Data acquisition**

Three public GEO microarray datasets

↓

**02 — Bioinformatics analysis**

Quality control, limma, probe annotation

↓

**03 — Biological interpretation**

Immune signatures, ORA, GSEA and PPI

↓

**04 — Reproducibility assessment**

Independent cohort, common genes and CAMERA

↓

**05 — Artificial intelligence**

Patient-grouped machine learning

↓

**06 — Explainability**

Pathway coefficients and individual scores

</div>
""", unsafe_allow_html=True)


    st.subheader("Major research findings")

    findings = pd.DataFrame({
        "Analysis": [
            "Primary immune signature replication",
            "Full-universe GSEA replication",
            "Original pathways retained",
            "CAMERA pathway replication",
            "External classification accuracy",
            "Exploratory pathway ROC-AUC"
        ],
        "Result": [
            "0 of 3 genes",
            "9 of 19 pathways",
            "4 of 9 pathways",
            "0 significant pathways",
            "50% across all configurations",
            "0.82"
        ]
    })

    st.dataframe(
        findings,
        hide_index=True,
        use_container_width=True
    )

    st.info(
        "Pathway-based linear models retained "
        "better exploratory cross-cohort ranking "
        "performance, but no classifier exceeded "
        "baseline external balanced accuracy."
    )

# =========================================
# 2. DATASETS
# =========================================

elif page == "Datasets":

    section("Research datasets")

    datasets = pd.DataFrame({
        "Dataset": [
            "GSE90880",
            "GSE75819",
            "GSE65127"
        ],
        "Tissue": [
            "Blood", "Skin", "Skin"
        ],
        "Platform": [
            "GPL8300", "GPL6884", "GPL570"
        ],
        "Samples": [14, 30, 40],
        "Probe sets": [12625, 48803, 54675],
        "Role": [
            "Blood discovery",
            "Skin discovery",
            "External replication"
        ]
    })

    st.dataframe(
        datasets,
        hide_index=True,
        use_container_width=True
    )

    st.plotly_chart(
        px.bar(
            datasets,
            x="Dataset",
            y="Samples",
            color="Tissue",
            text="Samples"
        ),
        use_container_width=True
    )

    dataset = st.selectbox(
        "Explore GEO metadata",
        datasets["Dataset"]
    )

    st.markdown(
        f"[View official GEO record]"
        f"(https://www.ncbi.nlm.nih.gov/geo/"
        f"query/acc.cgi?acc={dataset})"
    )

    table(DATA / f"{dataset}_metadata.csv")

    st.subheader("Preprocessing considerations")

    st.write(
        "GSE75819 showed distinct sample "
        "distribution groups. Both original "
        "log2 and quantile-normalized expression "
        "were analyzed as sensitivity analyses."
    )

    st.write(
        "GSE65127 was already RMA normalized. "
        "No additional log transformation was "
        "applied."
    )

# =========================================
# 3. DIFFERENTIAL EXPRESSION
# =========================================

elif page == "Differential Expression":

    section(
        "Differential expression",
        "Limma moderated statistical analysis"
    )

    cohort = st.selectbox(
        "Select cohort",
        [
            "Discovery skin",
            "Blood",
            "External skin"
        ]
    )

    if cohort == "Discovery skin":

        table(
            SKIN / "VitiPred_skin_limma_summary.csv"
        )

        method = st.selectbox(
            "Preprocessing method",
            ["Quantile normalized", "Original log2"]
        )

        filename = (
            "Quantile_normalized_limma_results.csv"
            if method == "Quantile normalized"
            else "Original_log2_limma_results.csv"
        )

        result_path = SKIN / filename

    elif cohort == "Blood":

        table(
            R / "blood_limma/Blood_limma_summary.csv"
        )

        result_path = (
            R / "blood_limma/"
            "GSE90880_limma_results.csv"
        )

    else:

        table(EXT / "External_limma_summary.csv")

        result_path = (
            EXT / "GSE65127_paired_limma_results.csv"
        )

    df = read_table(result_path)

    if not df.empty:

        threshold = st.slider(
            "Adjusted p-value threshold",
            0.001, 0.1, 0.05
        )

        effect = st.slider(
            "Minimum absolute logFC",
            0.0, 3.0, 1.0
        )

        significant = (
            (df["adj.P.Val"] < threshold) &
            (df["logFC"].abs() >= effect)
        )

        df["Status"] = np.where(
            significant,
            np.where(
                df["logFC"] > 0,
                "Upregulated",
                "Downregulated"
            ),
            "Other"
        )

        df["Minus_log10_FDR"] = -np.log10(
            df["adj.P.Val"].clip(lower=1e-300)
        )

        st.metric(
            "Probes meeting selected thresholds",
            int(significant.sum())
        )

        fig = px.scatter(
            df,
            x="logFC",
            y="Minus_log10_FDR",
            color="Status",
            hover_name="Probe_ID",
            color_discrete_map={
                "Upregulated": "#dc2626",
                "Downregulated": "#2563eb",
                "Other": "#a0a0a0"
            },
            title="Volcano plot",
            render_mode="webgl"
        )

        fig.add_hline(
            y=-np.log10(threshold),
            line_dash="dash"
        )

        fig.add_vline(
            x=effect,
            line_dash="dot"
        )

        fig.add_vline(
            x=-effect,
            line_dash="dot"
        )

        st.plotly_chart(
            fig, use_container_width=True
        )

        st.dataframe(
            df[significant].sort_values("adj.P.Val"),
            use_container_width=True
        )

        st.download_button(
            "Download filtered results",
            df[significant].to_csv(index=False),
            "Filtered_limma_results.csv"
        )

    st.caption(
        "Counts refer to probe sets, not "
        "necessarily unique genes."
    )

# =========================================
# 4. IMMUNE SIGNATURE
# =========================================

elif page == "Immune Signature":

    section("Immune candidate investigation")

    st.write(
        "Primary signature: CXCL10, CXCL9, STAT1."
    )

    st.write(
        "Additional candidates: GZMB, IFNG, IL15."
    )

    table(
        SKIN / "candidate_genes/"
        "Six_gene_evidence_summary.csv"
    )

    st.subheader("Discovery expression heatmap")

    figure(
        SKIN / "publication_figures/"
        "Candidate_heatmap_quantile_normalized.png"
    )

    st.subheader("Patient-level expression changes")

    figure(
        SKIN / "publication_figures/"
        "Candidate_patient_changes_QN.png"
    )

    st.subheader("External gene-level evidence")

    table(
        EXT / "formal_replication/"
        "Formal_gene_level_replication.csv"
    )

    st.warning(
        "None of the three primary candidate genes "
        "replicated statistically in GSE65127."
    )

# =========================================
# 5. FUNCTIONAL ENRICHMENT
# =========================================

elif page == "Functional Enrichment":

    section("Functional enrichment")

    tabs = st.tabs([
        "ORA",
        "Hallmark GSEA",
        "Common-gene sensitivity",
        "CAMERA"
    ])

    with tabs[0]:

        table(
            ENRICH / "ORA_results/"
            "VitiPred_genomewide_ORA.csv",
            search=True
        )

    with tabs[1]:

        df = table(
            ENRICH / "GSEA_results/"
            "Hallmark_method_comparison.csv"
        )

        if not df.empty:

            fig = px.scatter(
                df,
                x="NES_QN",
                y="NES_Original",
                hover_name="Term",
                title="Preprocessing agreement"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with tabs[2]:

        st.metric("Common genes", "7,320")

        table(
            R / "common_gene_sensitivity/"
            "Common_universe_pathway_comparison.csv",
            search=True
        )

    with tabs[3]:

        table(
            R / "camera_pathway_analysis/"
            "CAMERA_summary.csv"
        )

        table(
            R / "camera_pathway_analysis/"
            "CAMERA_pathway_comparison.csv",
            search=True
        )

        st.warning(
            "No Hallmark pathway passed FDR "
            "correction in any CAMERA analysis."
        )

    st.caption(
        "Enrichment direction is not proof "
        "of pathway activation or inhibition."
    )

# =========================================
# 6. PPI NETWORK
# =========================================

elif page == "PPI Network":

    section("Protein interaction evidence")

    st.write(
        "STRING-based candidate protein "
        "functional association analysis."
    )

    table(
        R / "candidate_PPI/"
        "VitiPred_candidate_PPI_centrality.csv"
    )

    folder = R / "candidate_PPI"

    if folder.exists():

        images = sorted(folder.rglob("*.png"))

        if images:

            selected = st.selectbox(
                "Select available PPI figure",
                images,
                format_func=lambda p: p.name
            )

            figure(selected)

    st.markdown(
        "[Explore STRING database]"
        "(https://string-db.org/)"
    )

    st.caption(
        "STRING associations are not necessarily "
        "direct physical interactions. Network "
        "centrality does not establish causal "
        "or clinically validated disease hubs."
    )

# =========================================
# 7. CROSS-TISSUE ANALYSIS
# =========================================

elif page == "Cross-Tissue Analysis":

    section("Blood versus skin")

    table(
        R / "updated_cross_tissue/"
        "VitiPred_updated_cross_tissue_evidence.csv"
    )

    figure(
        R / "updated_cross_tissue/"
        "VitiPred_cross_tissue_expression.png"
    )

    st.subheader("Interferon pathway comparison")

    df = read_table(
        R / "common_gene_sensitivity/"
        "Common_universe_pathway_comparison.csv"
    )

    if not df.empty:

        subset = df[
            df["Term"].str.contains(
                "Interferon", case=False
            )
        ]

        columns = [
            "NES_Blood",
            "NES_Skin_QN",
            "NES_Skin_Original",
            "NES_External"
        ]

        long = subset.melt(
            id_vars="Term",
            value_vars=columns,
            var_name="Analysis",
            value_name="NES"
        )

        st.plotly_chart(
            px.bar(
                long,
                x="Term",
                y="NES",
                color="Analysis",
                barmode="group"
            ),
            use_container_width=True
        )

    st.warning(
        "Blood and skin datasets represent "
        "different participants, platforms and "
        "experimental contrasts. These are "
        "cross-cohort comparisons, not paired "
        "blood-skin measurements."
    )

# =========================================
# 8. EXTERNAL VALIDATION
# =========================================

elif page == "External Validation":

    section("Independent replication assessment")

    a, b, c = st.columns(3)

    a.metric("External patient pairs", 10)
    b.metric("Primary genes replicated", "0/3")
    c.metric("Full-universe GSEA", "9/19")

    st.subheader("Formal gene-level tests")

    table(
        EXT / "formal_replication/"
        "Formal_gene_level_replication.csv"
    )

    figure(
        EXT / "formal_replication/"
        "External_replication_forest_plot.png"
    )

    st.subheader("Three-gene composite score")

    table(
        EXT / "formal_replication/"
        "Three_gene_score_summary.csv"
    )

    st.subheader("Pathway replication")

    table(
        EXT / "GSEA_results/"
        "Discovery_external_pathway_comparison.csv",
        search=True
    )

    figure(
        EXT / "GSEA_results/"
        "External_pathway_comparison.png"
    )

    st.info(
        "Four original pathways survived both "
        "full and common-universe GSEA, but "
        "none remained significant in CAMERA."
    )

# =========================================
# 9. MACHINE LEARNING
# =========================================

elif page == "Machine Learning":

    section(
        "Machine-learning performance",
        "Patient-grouped 5-fold cross-validation "
        "with 10 repeats"
    )

    df = read_table(
        ML / "Internal_external_comparison.csv"
    )

    if not df.empty:

        df["Model"] = (
            df["Feature_set"] +
            " | " + df["Algorithm"]
        )

        metric = st.selectbox(
            "Performance metric",
            ["Balanced accuracy", "ROC-AUC"]
        )

        if metric == "ROC-AUC":

            cols = ["ROC_AUC_mean", "ROC_AUC"]

        else:

            cols = [
                "Balanced_accuracy_mean",
                "Balanced_accuracy"
            ]

        long = df.melt(
            id_vars="Model",
            value_vars=cols,
            var_name="Evaluation",
            value_name="Performance"
        )

        long["Evaluation"] = long["Evaluation"].map({
            "Balanced_accuracy_mean": "Discovery CV",
            "Balanced_accuracy": "External cohort",
            "ROC_AUC_mean": "Discovery CV",
            "ROC_AUC": "External cohort"
        })

        long["Model"] = (
            long["Model"]
            .str.replace("_", " ", regex=False)
        )

        fig = px.bar(
            long,
            y="Model",
            x="Performance",
            color="Evaluation",
            barmode="group",
            orientation="h"
        )

        fig.update_layout(height=650)

        fig.add_vline(
            x=0.5,
            line_dash="dash"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("External performance")

    external = table(
        ML / "External_performance.csv"
    )

    predictions = read_table(
        ML / "External_predictions.csv"
    )

    if not predictions.empty:

        feature = st.selectbox(
            "Feature configuration",
            predictions["Feature_set"].unique()
        )

        available = predictions[
            predictions["Feature_set"] == feature
        ]

        algorithm = st.selectbox(
            "Algorithm",
            available["Algorithm"].unique()
        )

        selected = available[
            available["Algorithm"] == algorithm
        ]

        from sklearn.metrics import (
            confusion_matrix,
            roc_curve,
            roc_auc_score
        )

        cm = confusion_matrix(
            selected["Actual"],
            selected["Predicted"],
            labels=[0, 1]
        )

        col1, col2 = st.columns(2)

        with col1:

            fig = px.imshow(
                cm,
                text_auto=True,
                x=["Non-lesional", "Lesional"],
                y=["Non-lesional", "Lesional"],
                labels={
                    "x": "Predicted",
                    "y": "Actual",
                    "color": "Count"
                },
                title="External confusion matrix"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            fpr, tpr, _ = roc_curve(
                selected["Actual"],
                selected["Score"]
            )

            auc = roc_auc_score(
                selected["Actual"],
                selected["Score"]
            )

            fig = go.Figure()

            fig.add_scatter(
                x=fpr,
                y=tpr,
                mode="lines",
                name=f"AUC = {auc:.3f}"
            )

            fig.add_scatter(
                x=[0, 1],
                y=[0, 1],
                mode="lines",
                line=dict(dash="dash"),
                name="Chance"
            )

            fig.update_layout(
                title="External ROC curve",
                xaxis_title="False positive rate",
                yaxis_title="True positive rate"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.warning(
        "All 13 configurations achieved only "
        "50% external balanced accuracy. "
        "Pathway features were prioritized after "
        "examining the external cohort, so their "
        "performance is exploratory."
    )

# =========================================
# 10. EXPLAINABLE AI
# =========================================

elif page == "Explainable AI":

    section("Explainable artificial intelligence")

    coefficients = read_table(
        XAI / "Pathway_model_coefficients.csv"
    )

    if not coefficients.empty:

        fig = px.bar(
            coefficients,
            x="Coefficient",
            y="Pathway",
            orientation="h",
            color="Model_direction",
            color_discrete_map={
                "Higher lesion score": "#2DD4BF",
                "Lower lesion score": "#F59E0B"
            },
            title="Standardized model coefficients"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Individual sample explanations")

    local = read_table(
        XAI / "External_local_explanations.csv"
    )

    if not local.empty:

        sample = st.selectbox(
            "Select external sample",
            local["Sample_ID"]
        )

        row = local[
            local["Sample_ID"] == sample
        ].iloc[0]

        a, b, c = st.columns(3)

        a.metric(
            "Decision score",
            f"{row['Decision_score']:.3f}"
        )

        b.metric(
            "Model output",
            f"{row['Model_probability']:.3f}"
        )

        c.metric(
            "Observed tissue",
            "Lesional"
            if row["Actual"] == 1
            else "Non-lesional"
        )

        names = [
            "Intercept",
            "E2F Targets",
            "Myc Targets V1",
            "G2-M Checkpoint",
            "Apical Junction",
            "Decision score"
        ]

        fig = go.Figure(
            go.Waterfall(
                measure=[
                    "relative",
                    "relative",
                    "relative",
                    "relative",
                    "relative",
                    "total"
                ],
                x=names,
                y=[
                    row["Intercept"],
                    row["E2F Targets"],
                    row["Myc Targets V1"],
                    row["G2-M Checkpoint"],
                    row["Apical Junction"],
                    0
                ]
            )
        )

        fig.update_layout(
            title="Exact additive model explanation"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Cross-cohort score shift")

    figure(
        XAI / "Cross_cohort_score_shift.png"
    )

    st.subheader("Matched patient ranking")

    figure(
        XAI / "External_patient_ranking.png"
    )

    st.subheader("Performance uncertainty")

    table(
        XAI / "External_performance_uncertainty.csv"
    )

    st.subheader("Genome-wide feature stability")

    stability = table(
        XAI / "Genomewide_feature_stability.csv"
    )

    if not stability.empty:

        st.plotly_chart(
            px.bar(
                stability.head(20),
                x="Selection_frequency_percent",
                y="Gene",
                orientation="h"
            ),
            use_container_width=True
        )

    st.caption(
        "Feature contributions explain the model, "
        "not biological causality. Model outputs "
        "are not calibrated clinical probabilities."
    )

# =========================================
# 11. UPLOAD AND ANALYSIS
# =========================================

elif page == "Upload & Analysis":

    section("Exploratory expression analysis")

    research_warning()

    st.write(
        "Upload normalized log2-scale gene "
        "expression as a CSV, with samples as "
        "rows and gene symbols as columns. "
        "The first column must contain sample IDs."
    )

    @st.cache_resource
    def load_research_model():

        return joblib.load(
            XAI / "VitiPred_pathway_model.joblib"
        )

    bundle = load_research_model()

    required = bundle["genes"]

    st.metric(
        "Required pathway genes", len(required)
    )

    example = pd.DataFrame(
        columns=["Sample_ID"] + required
    )

    st.download_button(
        "Download input CSV template",
        example.to_csv(index=False),
        "VitiPred_expression_template.csv"
    )

    uploaded = st.file_uploader(
        "Upload expression CSV",
        type=["csv"]
    )

    confirmed = st.checkbox(
        "I confirm that the values are normalized "
        "log2 gene-level expression and this "
        "analysis is for research only."
    )

    if uploaded is not None and confirmed:

        try:

            expression = pd.read_csv(
                uploaded,
                index_col=0
            )

            expression.columns = (
                expression.columns
                .str.strip()
                .str.upper()
            )

            if expression.empty:
                raise ValueError("No sample data.")

            if not expression.columns.is_unique:
                raise ValueError(
                    "Duplicate gene symbols."
                )

            if not expression.index.is_unique:
                raise ValueError(
                    "Duplicate sample identifiers."
                )

            missing = sorted(
                set(required) -
                set(expression.columns)
            )

            if missing:

                st.error(
                    f"{len(missing)} required "
                    "genes are missing."
                )

                st.write(missing)

            else:

                values = expression[required].apply(
                    pd.to_numeric,
                    errors="raise"
                )

                if not np.isfinite(
                    values.to_numpy()
                ).all():

                    raise ValueError(
                        "Missing or non-finite values."
                    )

                z = pd.DataFrame(
                    bundle["gene_scaler"].transform(
                        values
                    ),
                    index=values.index,
                    columns=required
                )

                scores = pd.DataFrame({
                    name: z[genes].mean(axis=1)
                    for name, genes
                    in bundle["pathways"].items()
                })

                order = bundle["pathway_order"]

                scaled = bundle[
                    "pathway_scaler"
                ].transform(scores[order])

                clf = bundle["classifier"]

                decision = clf.decision_function(
                    scaled
                )

                results = scores.copy()

                results["Research_decision_score"] = (
                    decision
                )

                st.subheader(
                    "Exploratory pathway scores"
                )

                st.dataframe(
                    results,
                    use_container_width=True
                )

                st.download_button(
                    "Download exploratory scores",
                    results.to_csv(),
                    "VitiPred_research_scores.csv"
                )

                sample = st.selectbox(
                    "Explain uploaded sample",
                    results.index
                )

                idx = results.index.get_loc(sample)

                contribution = pd.DataFrame({
                    "Pathway": order,
                    "Contribution":
                        scaled[idx] * clf.coef_[0]
                })

                st.plotly_chart(
                    px.bar(
                        contribution,
                        x="Contribution",
                        y="Pathway",
                        orientation="h"
                    ),
                    use_container_width=True
                )

                st.warning(
                    "Uploaded scores have unknown "
                    "cross-platform validity. "
                    "Do not use these scores to "
                    "classify patients or guide "
                    "treatment."
                )

        except Exception as e:

            st.error(f"Input error: {e}")

# =========================================
# 12. REPORTS AND METHODOLOGY
# =========================================

elif page == "Reports & Methodology":

    section("Research documentation")

    st.subheader("Methodology")

    st.markdown("""
- Public GEO microarray expression datasets.
- Paired limma models for lesional versus
  non-lesional skin.
- Unpaired limma analysis for peripheral blood.
- Benjamini-Hochberg multiple-testing correction.
- Probe annotation verification using Entrez IDs
  and gene symbols.
- ORA and Hallmark preranked GSEA.
- Common-gene-universe sensitivity analysis.
- CAMERA correlation-aware pathway testing.
- Patient-grouped machine-learning evaluation.
- Exact linear-model feature contributions.
- Patient-level bootstrap uncertainty analysis.
    """)

    st.subheader("Research limitations")

    st.markdown("""
- Small numbers of independent participants.
- Different microarray platforms and preprocessing.
- Discovery-cohort distribution heterogeneity.
- No statistical replication of the primary
  three-gene immune signature.
- No significant CAMERA pathways.
- All classifiers failed to exceed baseline
  external balanced accuracy.
- External cohort informed pathway prioritization.
- No untouched prospective predictive validation.
- No established clinical diagnostic utility.
    """)

    st.subheader("Research file inventory")

    table(ROOT / "Dashboard_file_manifest.csv")

    st.subheader("Download saved results")

    manifest = read_table(
        ROOT / "Dashboard_file_manifest.csv"
    )

    if not manifest.empty:

        selected = st.selectbox(
            "Select research output",
            manifest["Module"]
        )

        relative = manifest.loc[
            manifest["Module"] == selected,
            "Relative_path"
        ].iloc[0]

        path = R / relative

        if path.is_file():

            st.download_button(
                "Download original result",
                path.read_bytes(),
                file_name=path.name
            )

    st.subheader("Saved figure library")

    figures = read_table(
        ROOT / "Dashboard_figure_manifest.csv"
    )

    if not figures.empty:

        png = figures[
            figures["Filename"].str.endswith(".png")
        ]

        if not png.empty:

            selected = st.selectbox(
                "Select research figure",
                png["Relative_path"]
            )

            figure(ROOT / selected)

    st.subheader("Academic project")

    st.write("Mohd Ubaidullah")

    st.write(
        "M.Sc. Computational & Systems Biology "
        "and Bioinformatics"
    )

    st.write("Jamia Hamdard, New Delhi")

    research_warning()

st.divider()

st.caption(
    "VitiPred v2.0 | Exploratory computational "
    "research | Not for clinical use"
)
