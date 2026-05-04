import streamlit as st
from invoice_flagging.inference.predict_freight import predict_freight_cost
from invoice_flagging.inference.predict_invoice_flag import predict_invoice_flag

st.set_page_config(
    page_title="Invoice Intelligence System",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg:         #0f1117;
    --surface:    #161b27;
    --border:     #252d40;
    --text:       #dde4f0;
    --text-muted: #6b7a99;
    --text-dim:   #404d66;
    --accent:     #4f8ef7;
    --accent-dim: #1a3260;
    --green:      #2dd4a0;
    --green-dim:  #0b3329;
    --red:        #f05f5f;
    --red-dim:    #371212;
    --mono:       'IBM Plex Mono', monospace;
    --sans:       'IBM Plex Sans', sans-serif;
}

html, body, [class*="css"] {
    font-family: var(--sans) !important;
    background-color: var(--bg) !important;
    color: var(--text) !important;
}

.main .block-container {
    padding: 2.5rem 3rem 4rem !important;
    max-width: 1060px !important;
}

#MainMenu, footer, header { visibility: hidden; }

/* ── Header ── */
.sis-header {
    padding-bottom: 1.6rem;
    margin-bottom: 0.5rem;
    border-bottom: 1px solid var(--border);
}
.sis-title {
    font-family: var(--mono);
    font-size: 1.1rem;
    font-weight: 600;
    letter-spacing: 0.05em;
    color: var(--text);
    margin: 0 0 0.4rem 0;
}
.sis-sub {
    font-family: var(--mono);
    font-size: 0.68rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-muted);
}
.live-dot {
    display: inline-block;
    width: 6px;
    height: 6px;
    background: var(--green);
    border-radius: 50%;
    margin-right: 6px;
    vertical-align: middle;
    position: relative;
    top: -1px;
}

/* ── Tabs ── */
button[data-baseweb="tab"] {
    font-family: var(--mono) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    background: transparent !important;
    color: var(--text-muted) !important;
    border: none !important;
    padding: 0.7rem 0 !important;
    margin-right: 2rem !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--text) !important;
    border-bottom: 1px solid var(--accent) !important;
}
[data-testid="stTabsContainer"] {
    border-bottom: 1px solid var(--border) !important;
    margin-bottom: 2.2rem !important;
}

/* ── Section labels ── */
.section-label {
    font-family: var(--mono);
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-bottom: 0.4rem;
}
.section-desc {
    font-size: 0.82rem;
    color: var(--text-muted);
    margin-bottom: 2rem;
    line-height: 1.6;
    max-width: 600px;
}

/* ── Field labels & hints ── */
.field-label {
    font-family: var(--mono);
    font-size: 0.73rem;
    font-weight: 500;
    letter-spacing: 0.04em;
    color: var(--text);
    margin-bottom: 3px;
    margin-top: 1.1rem;
}
.field-hint {
    font-size: 0.69rem;
    color: var(--text-muted);
    margin-bottom: 5px;
    line-height: 1.4;
}

/* ── Number inputs ── */
div[data-testid="stNumberInput"] {
    margin-bottom: 0 !important;
}
div[data-testid="stNumberInput"] input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 2px !important;
    color: var(--text) !important;
    font-family: var(--mono) !important;
    font-size: 0.85rem !important;
    padding: 0.42rem 0.6rem !important;
    transition: border-color 0.12s ease, box-shadow 0.12s ease;
    width: 100% !important;
}
div[data-testid="stNumberInput"] input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px var(--accent-dim) !important;
    outline: none !important;
}
div[data-testid="stNumberInput"] label { display: none !important; }
div[data-testid="stNumberInput"] button {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--text-muted) !important;
}

/* ── Button ── */
div.stButton > button {
    background: transparent !important;
    color: var(--accent) !important;
    border: 1px solid var(--accent) !important;
    border-radius: 2px !important;
    font-family: var(--mono) !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    padding: 0.55rem 1.6rem !important;
    font-weight: 500 !important;
    margin-top: 1.4rem !important;
    transition: background 0.12s ease, color 0.12s ease;
}
div.stButton > button:hover {
    background: var(--accent) !important;
    color: #fff !important;
}

/* ── Freight result ── */
.result-card {
    margin-top: 1.6rem;
    padding: 1.2rem 0;
    border-top: 1px solid var(--border);
}
.rc-label {
    font-family: var(--mono);
    font-size: 0.63rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-bottom: 0.4rem;
}
.rc-value {
    font-family: var(--mono);
    font-size: 2.2rem;
    font-weight: 600;
    color: var(--accent);
    letter-spacing: -0.02em;
    line-height: 1;
}
.rc-unit {
    font-family: var(--mono);
    font-size: 0.78rem;
    color: var(--text-muted);
    margin-left: 8px;
    letter-spacing: 0.06em;
}

/* ── Risk status ── */
.status-block {
    margin-top: 1.6rem;
    padding: 1.2rem 1.4rem;
    border-left: 3px solid;
    border-radius: 0 2px 2px 0;
}
.status-block.flagged {
    border-color: var(--red);
    background: var(--red-dim);
}
.status-block.clear {
    border-color: var(--green);
    background: var(--green-dim);
}
.sb-head {
    font-family: var(--mono);
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    margin-bottom: 0.4rem;
}
.status-block.flagged .sb-head { color: var(--red); }
.status-block.clear   .sb-head { color: var(--green); }
.sb-desc {
    font-size: 0.8rem;
    color: var(--text-muted);
    line-height: 1.55;
    margin-bottom: 1rem;
}
.sb-meta {
    display: flex;
    gap: 2.5rem;
    flex-wrap: wrap;
}
.sb-meta-item .m-key {
    font-family: var(--mono);
    font-size: 0.6rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--text-dim);
    margin-bottom: 2px;
}
.sb-meta-item .m-val {
    font-family: var(--mono);
    font-size: 0.8rem;
    color: var(--text);
}

/* ── Column group label ── */
.col-group-label {
    font-family: var(--mono);
    font-size: 0.6rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--text-dim);
    border-bottom: 1px solid var(--border);
    padding-bottom: 6px;
    margin-bottom: 0.9rem;
}

/* ── Expander ── */
details > summary {
    font-family: var(--mono) !important;
    font-size: 0.68rem !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase !important;
    color: var(--text-dim) !important;
    margin-top: 1rem;
    cursor: pointer;
}
details[open] > summary { color: var(--text-muted) !important; }
[data-testid="stDataFrame"] {
    border: 1px solid var(--border) !important;
    border-radius: 2px !important;
}

/* ── Alert ── */
div[data-testid="stAlert"] {
    font-family: var(--mono) !important;
    font-size: 0.75rem !important;
    border-radius: 2px !important;
}
</style>
""", unsafe_allow_html=True)


def run_model(func, payload):
    try:
        return func(payload)
    except Exception as e:
        return {"error": str(e)}


def field(label: str, hint: str):
    st.markdown(
        f'<div class="field-label">{label}</div>'
        f'<div class="field-hint">{hint}</div>',
        unsafe_allow_html=True
    )



st.markdown("""
<div class="sis-header">
    <div class="sis-title">Invoice Intelligence System</div>
    <div class="sis-sub">
       
</div>
""", unsafe_allow_html=True)


tab1, tab2 = st.tabs(["Freight Prediction", "Invoice Risk"])


with tab1:

    st.markdown('<div class="section-label">Freight Cost Estimation</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-desc">Enter the shipment quantity and invoice value. '
        'The model returns an estimated freight cost based on historical shipping data.</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        field("Quantity", "Number of units in the shipment order.")
        quantity = st.number_input(
            "qty", min_value=1, value=1200, key="q1",
            label_visibility="collapsed"
        )

    with col2:
        field("Invoice Dollars", "Total declared value of goods on this invoice (USD).")
        dollars = st.number_input(
            "dollars", min_value=1.0, value=18500.0,
            format="%.2f", key="d1",
            label_visibility="collapsed"
        )

    if st.button("Run Estimation", key="btn_freight"):
        result = run_model(
            predict_freight_cost,
            {"Quantity": [quantity], "Dollars": [dollars]}
        )

        if "error" in result:
            st.error(f"Model error — {result['error']}")
        else:
            value = result["Predicted_Freight"].iloc[0]
            st.markdown(f"""
            <div class="result-card">
                <div class="rc-label">Estimated Freight Cost</div>
                <div class="rc-value">${value:,.2f}<span class="rc-unit">USD</span></div>
            </div>
            """, unsafe_allow_html=True)

            with st.expander("Raw model output"):
                st.dataframe(result, use_container_width=True)


with tab2:

    st.markdown('<div class="section-label">Invoice Risk Classification</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-desc">Provide line-level and item-level figures. '
        'The classifier flags invoices that deviate from expected patterns and '
        'routes them for manual review.</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns([1, 1, 1], gap="large")

    with c1:
        st.markdown('<div class="col-group-label">Line Details</div>', unsafe_allow_html=True)
        field("Invoice Quantity", "Units billed on this invoice line.")
        invoice_quantity = st.number_input(
            "inv_qty", 1, value=50, key="iq",
            label_visibility="collapsed"
        )
        field("Invoice Dollars", "Dollar amount charged on this invoice line (USD).")
        invoice_dollars = st.number_input(
            "inv_dollars", 1.0, value=352.95,
            format="%.2f", key="id",
            label_visibility="collapsed"
        )

    with c2:
        st.markdown('<div class="col-group-label">Freight</div>', unsafe_allow_html=True)
        field("Freight Cost", "Shipping cost associated with this invoice line (USD).")
        freight = st.number_input(
            "freight", 0.0, value=1.73,
            format="%.2f", key="fr",
            label_visibility="collapsed"
        )

    with c3:
        st.markdown('<div class="col-group-label">Item Totals</div>', unsafe_allow_html=True)
        field("Total Item Quantity", "Cumulative units for this item across all invoices.")
        total_item_quantity = st.number_input(
            "tiq", 1, value=162, key="tiq",
            label_visibility="collapsed"
        )
        field("Total Item Dollars", "Total spend for this item across all invoice lines (USD).")
        total_item_dollars = st.number_input(
            "tid", 1.0, value=2476.0,
            format="%.2f", key="tid",
            label_visibility="collapsed"
        )

    if st.button("Evaluate Risk", key="btn_risk"):
        result = run_model(
            predict_invoice_flag,
            {
                "invoice_quantity":    [invoice_quantity],
                "invoice_dollars":     [invoice_dollars],
                "Freight":             [freight],
                "total_item_quantity": [total_item_quantity],
                "total_item_dollars":  [total_item_dollars],
            }
        )

        if "error" in result:
            st.error(f"Model error — {result['error']}")
        else:
            flag = int(result["Predicted_Flag"].iloc[0])

            if flag == 1:
                st.markdown("""
                <div class="status-block flagged">
                    <div class="sb-head">Flagged — Manual Review Required</div>
                    <div class="sb-desc">
                        This invoice deviates from expected patterns and must not be auto-approved.
                        Route to a reviewer before further processing.
                    </div>
                    <div class="sb-meta">
                        <div class="sb-meta-item">
                            <div class="m-key">Risk Level</div>
                            <div class="m-val">High</div>
                        </div>
                        <div class="sb-meta-item">
                            <div class="m-key">Decision</div>
                            <div class="m-val">Hold for review</div>
                        </div>
                        <div class="sb-meta-item">
                            <div class="m-key">Auto-Approve</div>
                            <div class="m-val">Blocked</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="status-block clear">
                    <div class="sb-head">Cleared — Auto-Approved</div>
                    <div class="sb-desc">
                        No anomalies detected. This invoice meets all automated checks
                        and is approved for processing.
                    </div>
                    <div class="sb-meta">
                        <div class="sb-meta-item">
                            <div class="m-key">Risk Level</div>
                            <div class="m-val">Low</div>
                        </div>
                        <div class="sb-meta-item">
                            <div class="m-key">Decision</div>
                            <div class="m-val">Proceed</div>
                        </div>
                        <div class="sb-meta-item">
                            <div class="m-key">Auto-Approve</div>
                            <div class="m-val">Granted</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with st.expander("Raw model output"):
                st.dataframe(result, use_container_width=True)