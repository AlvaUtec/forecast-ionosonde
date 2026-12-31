"""
Ionosonde coverage fetcher and data downloader — job array mode
Usage:
  Chunk mode : python fetch_coverage.py <chunk_idx> <n_chunks>
  Merge mode : python fetch_coverage.py merge <n_chunks>
  Plot mode  : python fetch_coverage.py plot
"""
import sys, os, json, time, ssl, urllib.request, calendar

MODE     = sys.argv[1] if len(sys.argv) > 1 else '0'
N_CHUNKS = int(sys.argv[2]) if len(sys.argv) > 2 else 8

os.makedirs('outputs', exist_ok=True)

STATIONS = {
    "ASCE": ("Ascension Island",    "AS00Q"),
    "AUST": ("Austin",              "AU930"),
    "BOA_": ("Boa Vista",           "BVJ03"),
    "BOUL": ("Boulder",             "BC840"),
    "BRIS": ("Brisbane",            "BR52P"),
    "CACH": ("Cachoeira Paulista",  "CAJ2M"),
    "CHIL": ("Chilton",             "RL052"),
    "COCO": ("Cocos Island",        "CS31K"),
    "DARW": ("Darwin",              "DW41K"),
    "DYES": ("Dyess Afb",           "DS932"),
    "EGLI": ("Eglin Afb",           "EG931"),
    "FORT": ("Fortaleza",           "FZA0M"),
    "GRAH": ("Grahamstown",         "GR13L"),
    "GUAM": ("Guam",                "GU513"),
    "HERM": ("Hermanus",            "HE13N"),
    "IRKU": ("Irkutsk",             "IR352"),
    "JEJU": ("Jeju",                "JJ433"),
    "JICA": ("Jicamarca",           "JI91J"),
    "KOKU": ("Kokubunji",           "TO535"),
    "KWAJ": ("Kwajalein",           "KJ609"),
    "LEAR": ("Learmonth",           "LM42B"),
    "LOUI": ("Louisvale",           "LV12P"),
    "LUAL": ("Lualualei",           "LL721"),
    "MADI": ("Madimbo",             "MU12K"),
    "MILL": ("Millstone Hill",      "MHJ45"),
    "MOSC": ("Moscow",              "MO155"),
    "NICO": ("Nicosia",             "NI135"),
    "NIUE": ("Niue",                "ND61R"),
    "NORF": ("Norfolk",             "NI63_"),
    "OKIN": ("Okinawa",             "OK426"),
    "PERT": ("Perth",               "PE43K"),
    "PORT": ("Port Stanley",        "PSJ5J"),
    "PRUH": ("Pruhonice",           "PQ052"),
    "PT_A": ("Pt Arguello",         "PA836"),
    "RAME": ("Ramey",               "PRJ18"),
    "SANT": ("Santa Maria",         "SMK29"),
    "SANY": ("Sanya",               "SA418"),
    "TOWN": ("Townsville",          "TV51R"),
    "WUHA": ("Wuhan",               "WU430"),
}

START_YEAR = 2000
END_YEAR   = 2026
SSL_CTX    = ssl._create_unverified_context()
SLEEP_SEC  = 0.6   # polite delay between requests

sorted_abbrevs = sorted(STATIONS.keys())

# ── PLOT MODE ─────────────────────────────────────────────────────────────────
if MODE == 'plot':
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np

    merged_file = 'outputs/coverage_merged.json'
    if not os.path.exists(merged_file):
        print(f'ERROR: {merged_file} not found. Run merge first.')
        sys.exit(1)

    with open(merged_file) as f:
        coverage_data = json.load(f)

    plt.rcParams.update({"text.usetex": False, "font.family": "serif"})
    abbrevs = sorted(coverage_data.keys())
    n       = len(abbrevs)
    cmap    = plt.cm.get_cmap("tab20", n)
    colors  = [cmap(i) for i in range(n)]

    fig, ax = plt.subplots(figsize=(18, 7), dpi=150)
    for i, abbrev in enumerate(abbrevs):
        years = coverage_data[abbrev]
        if years:
            ax.scatter([abbrev] * len(years), years,
                       color=colors[i], s=15, zorder=3, alpha=0.85)

    ax.set_xlabel("Station", fontsize=12)
    ax.set_ylabel("Year",    fontsize=12)
    ax.set_title("Ionosonde Data Coverage (2000–2025)", fontsize=14)
    ax.set_xlim(-0.5, n - 0.5)
    ax.set_ylim(1998, END_YEAR + 1)
    ax.tick_params(axis="x", rotation=90, labelsize=8)
    ax.grid(axis="y", alpha=0.35, linestyle="--")
    plt.tight_layout()
    plt.savefig("outputs/ionosonde_data_coverage.png", dpi=150, bbox_inches="tight")
    print("Saved: outputs/ionosonde_data_coverage.png")
    sys.exit(0)

# ── MERGE MODE ────────────────────────────────────────────────────────────────
if MODE == 'merge':
    merged = {}
    missing = []
    for i in range(N_CHUNKS):
        path = f'outputs/coverage_chunk_{i:03d}.json'
        if os.path.exists(path):
            with open(path) as f:
                chunk = json.load(f)
            merged.update(chunk)
            print(f'  chunk {i:03d} -> {list(chunk.keys())}')
        else:
            missing.append(i)
            print(f'  chunk {i:03d} -> MISSING')

    if missing:
        print(f'WARNING: missing chunks {missing}')

    with open('outputs/coverage_merged.json', 'w') as f:
        json.dump(merged, f, indent=2)

    print(f'\nMerged {len(merged)} stations -> outputs/coverage_merged.json')
    total_months = sum(len(v) for v in merged.values())
    print(f'Total months with data: {total_months}')
    sys.exit(0)

# ── CHUNK MODE ────────────────────────────────────────────────────────────────
CHUNK_IDX = int(MODE)
import numpy as np
chunks    = np.array_split(sorted_abbrevs, N_CHUNKS)
my_abbrevs = chunks[CHUNK_IDX].tolist()

print(f'Chunk {CHUNK_IDX}/{N_CHUNKS} — stations: {my_abbrevs}')

# Load partial cache for this chunk if it exists (allows resuming)
cache_path = f'outputs/coverage_chunk_{CHUNK_IDX:03d}.json'
if os.path.exists(cache_path):
    with open(cache_path) as f:
        chunk_data = json.load(f)
    print(f'  Loaded partial cache: {list(chunk_data.keys())} already done')
else:
    chunk_data = {}

def download_month(ursi, year, month, file_handle):
    last_day = calendar.monthrange(year, month)[1]
    # Se añadieron todas las variables que querías descargar
    url = (f"https://lgdc.uml.edu/common/DIDBGetValues?"
           f"ursiCode={ursi}&charName=foF2,hF2,hF,hmF2,yF2,yF1,scaleF2&DMUF=3000&"
           f"fromDate={year}%2F{month:02d}%2F01+00%3A00%3A00"
           f"&toDate={year}%2F{month:02d}%2F{last_day:02d}+23%3A59%3A00")
    try:
        resp  = urllib.request.urlopen(url, context=SSL_CTX, timeout=45)
        lines = resp.read().decode("utf-8").split("\n")[26:]
        
        data_found = False
        for line in lines:
            if line.strip() and not line.startswith("#"):
                # Escribe la línea real en el txt
                file_handle.write(line + "\n")
                data_found = True
                
        return data_found
    except Exception as e:
        print(f"    Error on {ursi} {year}-{month:02d}: {e}")
        return False

for abbrev in my_abbrevs:
    if abbrev in chunk_data:
        print(f'  {abbrev}: already cached ({len(chunk_data[abbrev])} months)')
        continue

    name, ursi = STATIONS[abbrev]
    print(f'  Fetching and downloading {abbrev} ({ursi}) ...', flush=True)
    months_found = []
    
    txt_path = f'outputs/{abbrev}_data.txt'
    
    # Se abre el txt para escribir la data a medida que se descarga
    with open(txt_path, 'w') as f_out:
        for year in range(START_YEAR, END_YEAR):
            for month in range(1, 13):
                if download_month(ursi, year, month, f_out):
                    months_found.append(round(year + (month - 0.5) / 12, 4))
                time.sleep(SLEEP_SEC)

    chunk_data[abbrev] = months_found
    print(f'    -> {len(months_found)} months with data saved to {txt_path}')

    # Save after each station so progress is never lost
    with open(cache_path, 'w') as f:
        json.dump(chunk_data, f, indent=2)

print(f'\nChunk {CHUNK_IDX} done. Saved to {cache_path}')