"""
Frontend — AthenaCore Collaborative Multi-Agent Memory System
Streamlit UI with single-agent and full-team workflow modes.
"""

import streamlit as st
from orchestrator import (
    run_agent, run_full_team, fetch_log,
    list_topics, remove_topic, AGENT_LABELS
)

st.set_page_config(
    page_title="AthenaCore Multi-Agent",
    page_icon="🏛️",
    layout="wide"
)

AGENT_COLORS = {
    "Research Agent":   "🔬",
    "Summarizer Agent": "📝",
    "Devil's Advocate": "😈",
    "Insight Agent":    "💡",
}

st.title("🏛️ AthenaCore — Collaborative Multi-Agent Research System")
st.markdown(
    "A team of **4 specialized AI agents** sharing persistent memory on strategic topics. "
    "Run agents individually or trigger the full team workflow."
)
st.divider()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    model_choice = st.selectbox(
        "LLM Model:", options=["llama2", "mistral"], index=0
    )

    st.divider()
    st.subheader("📂 Active Topics")
    topics = list_topics()
    if topics:
        for t in topics:
            log = fetch_log(t)
            st.markdown(f"- **{t}** ({len(log)} entries)")
    else:
        st.caption("No topics yet.")

    st.divider()
    st.subheader("🗑️ Delete Topic")
    if topics:
        del_topic = st.selectbox("Select:", options=topics, key="del_sel")
        if st.button("Delete", type="secondary", use_container_width=True):
            remove_topic(del_topic)
            st.success(f"Deleted: {del_topic}")
            st.rerun()

    st.divider()
    st.subheader("🤖 Agent Roles")
    st.markdown("""
- 🔬 **Research** — Facts & background
- 📝 **Summarizer** — Synthesize the log
- 😈 **Devil's Advocate** — Challenge assumptions
- 💡 **Insight** — Strategic takeaways
    """)

# ── Topic Selection ───────────────────────────────────────────────────────────
st.subheader("📌 Research Topic")
topics = list_topics()
mode = st.radio("Mode:", ["Select existing", "Start new"], horizontal=True)

if mode == "Select existing":
    if topics:
        selected_topic = st.selectbox("Topic:", options=topics)
    else:
        st.info("No topics yet. Switch to 'Start new'.")
        selected_topic = None
else:
    raw = st.text_input("New topic:", placeholder="e.g. AI and Global Regulation")
    selected_topic = raw.strip() if raw.strip() else None

st.divider()

# ── Agent Controls ────────────────────────────────────────────────────────────
if selected_topic:
    log = fetch_log(selected_topic)
    col_h1, col_h2 = st.columns([3, 1])
    with col_h1:
        st.subheader(f"🗂️ Topic: *{selected_topic}*")
    with col_h2:
        st.metric("Log Entries", len(log))

    # Run mode tabs
    run_tab, log_tab = st.tabs(["🚀 Run Agents", "📜 Shared Memory Log"])

    with run_tab:
        workflow = st.radio(
            "Workflow:",
            ["Single Agent", "Full Team (Research → Summarize → Challenge → Insight)"],
            horizontal=True
        )

        if workflow == "Single Agent":
            agent_choice = st.selectbox(
                "Select agent:",
                options=list(AGENT_LABELS.keys()),
                format_func=lambda k: AGENT_LABELS[k]
            )
            needs_query = agent_choice == "Research"
        else:
            agent_choice = None
            needs_query = True

        query = ""
        if needs_query:
            query = st.text_area(
                "Research question:",
                height=100,
                placeholder="e.g. What are the key regulatory frameworks for AI in the EU?",
            )

        run_btn = st.button("▶️ Run", type="primary", use_container_width=False)

        if run_btn:
            if needs_query and not query.strip():
                st.warning("⚠️ Please enter a research question.")
            else:
                if workflow == "Single Agent":
                    with st.spinner(f"Running {AGENT_LABELS[agent_choice]}..."):
                        try:
                            result = run_agent(
                                agent_choice, selected_topic,
                                query=query, model=model_choice
                            )
                            st.success(f"✅ {AGENT_LABELS[agent_choice]} complete")
                            st.subheader(f"{AGENT_LABELS[agent_choice]} Output")
                            st.markdown(result)
                        except (ConnectionError, RuntimeError) as e:
                            st.error(f"❌ {e}")
                        except Exception as e:
                            st.error(f"❌ Unexpected error: {e}")

                else:
                    # Full team workflow with live progress
                    progress = st.progress(0)
                    status = st.empty()
                    completed = []
                    step_keys = ["Research", "Summarizer", "Devil", "Insight"]

                    def on_step(name):
                        completed.append(name)
                        progress.progress(len(completed) / len(step_keys))
                        md = ""
                        for k in step_keys:
                            label = AGENT_LABELS[k]
                            if k in completed:
                                md += f"- ✅ {label}\n"
                            elif k == name:
                                md += f"- ⚙️ {label} — running...\n"
                            else:
                                md += f"- ⏳ {label}\n"
                        status.markdown(md)

                    try:
                        with st.spinner("Running full team workflow..."):
                            results = run_full_team(
                                selected_topic, query,
                                model=model_choice, on_step=on_step
                            )
                        progress.empty()
                        status.empty()
                        st.success("✅ Full team workflow complete!")

                        for key, label in AGENT_LABELS.items():
                            with st.expander(f"{label}", expanded=(key == "Insight")):
                                st.markdown(results[key])

                        # Full report download
                        report = f"ATHENACORE RESEARCH BRIEF\nTopic: {selected_topic}\n{'='*60}\n\n"
                        for key, label in AGENT_LABELS.items():
                            report += f"{label}\n{'-'*40}\n{results[key]}\n\n"

                        st.download_button(
                            "⬇️ Download Full Report (.txt)",
                            data=report,
                            file_name=f"athenacore_{selected_topic[:40].replace(' ','_')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )

                    except (ConnectionError, RuntimeError) as e:
                        st.error(f"❌ {e}")
                    except Exception as e:
                        st.error(f"❌ Unexpected error: {e}")

    with log_tab:
        fresh_log = fetch_log(selected_topic)
        if fresh_log:
            log_txt = f"ATHENACORE SHARED MEMORY LOG\nTopic: {selected_topic}\n{'='*60}\n\n"
            for entry in fresh_log:
                log_txt += f"[{entry.get('timestamp','')}] {entry['agent']}\n{entry['content']}\n\n"

            st.download_button(
                "⬇️ Download Memory Log (.txt)",
                data=log_txt,
                file_name=f"athenacore_log_{selected_topic[:40].replace(' ','_')}.txt",
                mime="text/plain"
            )

            for entry in reversed(fresh_log):
                icon = AGENT_COLORS.get(entry["agent"], "🤖")
                ts = entry.get("timestamp", "")
                with st.expander(f"{icon} **{entry['agent']}** — {ts}"):
                    st.markdown(entry["content"])
        else:
            st.caption("No contributions yet. Run an agent above.")

st.divider()
st.caption(
    "Memory saved to `memory/memory_store.json`. "
    "Ensure Ollama is running (`ollama serve`) and your model is pulled "
    "(`ollama pull llama2` or `ollama pull mistral`)."
)
