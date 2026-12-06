import os
d = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"); os.makedirs(d, exist_ok=True); open(os.path.join(d, "entry.txt"), "w", encoding="utf-8").write("Every bugfix here spawns two new utils files, and utils_final_v2_REAL.py is somehow still not the final one.")
