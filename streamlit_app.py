"""
================================================================================
  USSU'S ULTRA PRO MAX ALGORITHM ANALYZER v4.0
  Streamlit Cyberpunk Edition — Cloud Deploy Ready

  Complete analysis of Graph Algorithms, Searching, Sorting, MST, Shortest Path,
  Dynamic Programming, Greedy, Backtracking, ADA Theory, Math Tools,
  Speed Benchmarking | Performance Profiling | Futuristic UI

  Author: Ussu (github.com/ussu321)
  Repo: https://github.com/ussu321/Analysis-of-Algorithms
  Kali Linux Compatible | Python 3.13 Ready | Windows 11 Ready
================================================================================
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ── RUNTIME GUARD ────────────────────────────────────────────────────────────
# This app MUST be launched with:  streamlit run app.py
# If someone runs `python app.py` directly, exit immediately with a clear message.
try:
    import streamlit as st
except ImportError:
    print("\n" + "=" * 60)
    print("  ERROR: Streamlit is not installed.")
    print("  Run:  pip install streamlit>=1.36.0")
    print("=" * 60 + "\n")
    sys.exit(1)

try:
    from streamlit.runtime.scriptrunner import get_script_run_ctx
    if get_script_run_ctx() is None:
        raise RuntimeError("Not running inside Streamlit script context")
except Exception:
    print("\n" + "=" * 60)
    print("  ERROR: app.py must be launched via Streamlit.")
    print("  Do NOT run:  python app.py")
    print("  Run instead:  streamlit run app.py")
    print("=" * 60 + "\n")
    sys.exit(1)
# ──────────────────────────────────────────────────────────────────────────────

# Verify modern Streamlit API support (st.navigation / st.Page)
import importlib.metadata
_streamlit_version = importlib.metadata.version("streamlit")
_major, _minor = map(int, _streamlit_version.split(".")[:2])
if _major < 1 or (_major == 1 and _minor < 36):
    st.error(
        f"Streamlit `{_streamlit_version}` detected. "
        f"Version **1.36.0+** is required for `st.navigation`.  \n"
        f"Run: `pip install --upgrade streamlit>=1.36.0`"
    )
    st.stop()

# Page config MUST be the first st.* call
st.set_page_config(
    page_title="USSU Algorithm Analyzer v4.0",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Lazy imports so missing utils don't crash the guard above
try:
    from utils.core import CyberCSS
    from utils.ui import sidebar_branding, footer
except ImportError as e:
    st.error(f"Failed to import project utilities: `{e}`")
    st.info("Ensure all project files are present and `requirements.txt` is installed.")
    st.stop()

# Inject cyberpunk CSS
CyberCSS.inject()

# Define pages using st.navigation (modern Streamlit API)
try:
    home_page      = st.Page("pages/home.py",        title="Home",                   icon="🏠", default=True)
    graph_page     = st.Page("pages/graph.py",       title="Graph Algorithms",       icon="🕸️")
    search_page    = st.Page("pages/search.py",      title="Searching",              icon="🔍")
    sort_page      = st.Page("pages/sort.py",        title="Sorting",                icon="📊")
    dp_page        = st.Page("pages/dp.py",          title="Dynamic Programming",    icon="🧩")
    greedy_page    = st.Page("pages/greedy.py",      title="Greedy Algorithms",      icon="💎")
    backtrack_page = st.Page("pages/backtrack.py",   title="Backtracking",           icon="🌲")
    ada_page       = st.Page("pages/ada.py",         title="ADA Theory",             icon="📚")
    math_page      = st.Page("pages/math.py",        title="Math Tools",             icon="🔢")
    bench_page     = st.Page("pages/benchmark.py",   title="Benchmark Suite",        icon="⏱️")
    compare_page   = st.Page("pages/compare.py",     title="Compare All",            icon="⚖️")

    pages = [
        home_page, graph_page, search_page, sort_page, dp_page,
        greedy_page, backtrack_page, ada_page, math_page,
        bench_page, compare_page,
    ]
except Exception as e:
    st.error(f"Error loading pages: `{e}`")
    st.info("Make sure the `pages/` directory exists with all `.py` files.")
    st.stop()

# Sidebar branding
sidebar_branding()

# Navigation
pg = st.navigation(pages)
pg.run()

# Footer
footer()