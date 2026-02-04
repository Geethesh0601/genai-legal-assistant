# summary_generator.py

def generate_summary(risks):
    summary = {
        "HIGH": [],
        "MEDIUM": [],
        "LOW": []
    }

    for r in risks:
        severity = r.get("severity", "LOW")
        summary[severity].append(r)

    return summary


def display_summary(summary, st):
    st.subheader("📄 CONTRACT SUMMARY REPORT (PLAIN ENGLISH)")

    st.write(f"🔴 High Risk Clauses   : {len(summary['HIGH'])}")
    st.write(f"🟠 Medium Risk Clauses : {len(summary['MEDIUM'])}")
    st.write(f"🟢 Low Risk Clauses    : {len(summary['LOW'])}")

    st.divider()

    for level in ["HIGH", "MEDIUM", "LOW"]:
        if summary[level]:
            st.markdown(f"### {level} RISK CLAUSES")
            for r in summary[level]:
                st.warning(f"**Issue:** {r['issue']}")
                st.write(r["clause"])
                st.divider()