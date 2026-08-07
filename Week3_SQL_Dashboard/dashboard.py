import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# -----------------------------
# Page setup
# -----------------------------
st.set_page_config(
    page_title="Program Performance Dashboard",
    layout="wide"
)

st.title("NextGenLearners Program Performance Dashboard")

# -----------------------------
# Connect to SQLite
# -----------------------------

BASE_DIR = Path(__file__).resolve().parent
db_path = BASE_DIR / "nextgen.db"

conn = sqlite3.connect(db_path)

# Load tables
applicants = pd.read_sql(
    "SELECT * FROM applicants;",
    conn
)

interns = pd.read_sql(
    "SELECT * FROM interns;",
    conn
)

scores = pd.read_sql(
    "SELECT * FROM hackathon_scores;",
    conn
)

# -----------------------------
# Domain filter
# -----------------------------
domain_list = ["All"] + sorted(
    applicants["domain"].dropna().unique().tolist()
)

selected_domain = st.selectbox(
    "Filter by Domain",
    domain_list
)

# Apply filter
if selected_domain != "All":
    applicants_filtered = applicants[
        applicants["domain"] == selected_domain
    ]

    interns_filtered = interns[
        interns["domain"] == selected_domain
    ]

    scores_filtered = scores[
        scores["domain"] == selected_domain
    ]
else:
    applicants_filtered = applicants
    interns_filtered = interns
    scores_filtered = scores

# -----------------------------
# Funnel metrics
# -----------------------------
completed_interns = interns_filtered[
    interns_filtered["completion_status"] == "Completed"
]

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Applicants",
        len(applicants_filtered)
    )

with col2:
    st.metric(
        "Completed Interns",
        len(completed_interns)
    )

# -----------------------------
# Conversion rate by domain
# -----------------------------
conversion_query = """
SELECT
    a.domain,
    COUNT(DISTINCT a.applicant_id) AS total_applicants,
    COUNT(DISTINCT i.intern_id) AS total_completed,
    ROUND(
        100.0 * COUNT(DISTINCT i.intern_id)
        / COUNT(DISTINCT a.applicant_id),
        2
    ) AS conversion_rate_pct
FROM applicants AS a
LEFT JOIN interns AS i
    ON a.applicant_id = i.applicant_id
    AND i.completion_status = 'Completed'
GROUP BY a.domain
ORDER BY conversion_rate_pct DESC;
"""

conversion_df = pd.read_sql(
    conversion_query,
    conn
)

if selected_domain != "All":
    conversion_df = conversion_df[
        conversion_df["domain"] == selected_domain
    ]

st.subheader("Completion Rate by Domain")

st.bar_chart(
    conversion_df.set_index("domain")[
        "conversion_rate_pct"
    ]
)

# -----------------------------
# Average hackathon score
# -----------------------------
avg_score_query = """
SELECT
    domain,
    ROUND(AVG(score), 2) AS avg_score
FROM hackathon_scores
GROUP BY domain
ORDER BY avg_score DESC;
"""

avg_scores = pd.read_sql(
    avg_score_query,
    conn
)

if selected_domain != "All":
    avg_scores = avg_scores[
        avg_scores["domain"] == selected_domain
    ]

st.subheader("Average Hackathon Score by Domain")

st.bar_chart(
    avg_scores.set_index("domain")[
        "avg_score"
    ]
)

# -----------------------------
# Top 10 leaderboard
# -----------------------------
leaderboard_query = """
SELECT
    a.name,
    i.intern_id,
    i.domain,
    h.score
FROM applicants AS a
JOIN interns AS i
    ON a.applicant_id = i.applicant_id
JOIN hackathon_scores AS h
    ON i.intern_id = h.intern_id
ORDER BY h.score DESC;
"""

leaderboard = pd.read_sql(
    leaderboard_query,
    conn
)

if selected_domain != "All":
    leaderboard = leaderboard[
        leaderboard["domain"] == selected_domain
    ]

leaderboard = leaderboard.head(10)

st.subheader("Top 10 Performers")

st.dataframe(
    leaderboard,
    use_container_width=True,
    hide_index=True
)

conn.close()
