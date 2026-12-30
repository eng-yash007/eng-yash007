"""
Generates the verified SYSTEM.METRICS dashboard card from real profile data.
Three equal-height columns: GitHub, LeetCode, CodeChef.
Strictly adheres to the Premium Dark Tech Design System.
"""

import json
from pathlib import Path
from utils import THEME, FONTS, save_svg

def generate_metrics_svg():
    stats_file = Path("data/profile_stats.json")
    if not stats_file.exists():
        print("profile_stats.json not found.")
        return

    with open(stats_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    last_updated = data.get("last_updated", "Verified Live")
    gh = data.get("github", {})
    lc = data.get("leetcode", {})
    cc = data.get("codechef", {})

    width = 900
    height = 210
    col_width = 265
    col_gap = 16
    start_x = 36
    start_y = 56
    card_height = 118

    # Format values safely
    gh_repos = gh.get("public_repos", "Unavailable")
    gh_stars = gh.get("total_stars", "Unavailable")
    gh_followers = gh.get("followers", "Unavailable")

    lc_total = lc.get("total_solved", "Unavailable")
    lc_easy = lc.get("easy_solved", "Unavailable")
    lc_med = lc.get("medium_solved", "Unavailable")
    lc_hard = lc.get("hard_solved", "Unavailable")
    lc_rating = lc.get("contest_rating")
    if isinstance(lc_rating, (int, float)) and lc_rating > 0:
        lc_rating_fmt = f"{int(round(lc_rating))}"
    else:
        lc_rating_fmt = "Unavailable"
    lc_rating_size = "22" if lc_rating_fmt != "Unavailable" else "11"

    cc_solved = cc.get("problems_solved", "Unavailable")
    cc_stars = cc.get("stars", "Unavailable")
    cc_rating = cc.get("rating", "Unavailable")
    if isinstance(cc_rating, (int, float)) and cc_rating > 0:
        cc_rating_fmt = f"{int(round(cc_rating))}"
    else:
        cc_rating_fmt = "Unavailable"
    cc_rating_size = "22" if cc_rating_fmt != "Unavailable" else "11"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <defs>
        <linearGradient id="metrics-bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#080D18" />
            <stop offset="50%" stop-color="#0D1424" />
            <stop offset="100%" stop-color="#080D18" />
        </linearGradient>

        <linearGradient id="card-inner-bg" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#0B1120" />
            <stop offset="100%" stop-color="#080D18" />
        </linearGradient>

        <linearGradient id="metrics-border" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#1E293B" stop-opacity="0.9"/>
            <stop offset="50%" stop-color="#334155" stop-opacity="0.4"/>
            <stop offset="100%" stop-color="#1E293B" stop-opacity="0.9"/>
        </linearGradient>
    </defs>

    <style>
        .font-sans {{ font-family: {FONTS['sans']}; }}
        .font-mono {{ font-family: {FONTS['mono']}; }}
        .text-white {{ fill: #F1F5F9; }}
        .text-muted {{ fill: #64748B; }}
        .text-accent {{ fill: #22D3EE; }}
    </style>

    <!-- Background Frame -->
    <rect width="{width}" height="{height}" rx="14" fill="url(#metrics-bg)" />
    <rect width="{width}" height="{height}" rx="14" fill="none" stroke="url(#metrics-border)" stroke-width="1.2" />

    <!-- Top Header -->
    <g transform="translate(36, 32)">
        <text x="0" y="0" class="font-mono text-accent" font-size="11.5" font-weight="700" letter-spacing="0.16em">
            SYSTEM.METRICS // VERIFIED TELEMETRY
        </text>
        <text x="{width - 72}" y="0" class="font-mono text-muted" font-size="10" text-anchor="end">
            Updated: {last_updated}
        </text>
    </g>

    <!-- COLUMN 1: GITHUB -->
    <g transform="translate({start_x + 0 * (col_width + col_gap)}, {start_y})">
        <rect width="{col_width}" height="{card_height}" rx="10" fill="url(#card-inner-bg)" stroke="#1E293B" stroke-width="1.1"/>
        
        <!-- Header Tag -->
        <g transform="translate(16, 16)">
            <text x="0" y="0" class="font-mono" font-size="11" font-weight="700" fill="#38BDF8">[ GITHUB ]</text>
            <text x="{col_width - 32}" y="0" class="font-mono text-muted" font-size="9.5" text-anchor="end">REST API</text>
        </g>
        
        <!-- Metrics Row -->
        <g transform="translate(16, 42)">
            <!-- Repos -->
            <text x="0" y="0" class="font-mono text-muted" font-size="10">REPOSITORIES</text>
            <text x="0" y="24" class="font-sans text-white" font-size="22" font-weight="800">{gh_repos}</text>
            
            <!-- Stars -->
            <text x="96" y="0" class="font-mono text-muted" font-size="10">STARS</text>
            <g transform="translate(96, 24)">
                <text x="0" y="0" class="font-sans" font-size="22" font-weight="800" fill="#FBBF24">{gh_stars}★</text>
            </g>

            <!-- Followers -->
            <text x="170" y="0" class="font-mono text-muted" font-size="10">FOLLOWERS</text>
            <text x="170" y="24" class="font-sans text-white" font-size="22" font-weight="800">{gh_followers}</text>
        </g>
        
        <text x="16" y="{card_height - 12}" class="font-mono text-muted" font-size="9.5">github.com/eng-yash007</text>
    </g>

    <!-- COLUMN 2: LEETCODE -->
    <g transform="translate({start_x + 1 * (col_width + col_gap)}, {start_y})">
        <rect width="{col_width}" height="{card_height}" rx="10" fill="url(#card-inner-bg)" stroke="#1E293B" stroke-width="1.1"/>
        
        <!-- Header Tag -->
        <g transform="translate(16, 16)">
            <text x="0" y="0" class="font-mono" font-size="11" font-weight="700" fill="#F59E0B">[ LEETCODE ]</text>
            <text x="{col_width - 32}" y="0" class="font-mono text-muted" font-size="9.5" text-anchor="end">GraphQL</text>
        </g>
        
        <!-- Metrics Row -->
        <g transform="translate(16, 42)">
            <!-- Total Solved -->
            <text x="0" y="0" class="font-mono text-muted" font-size="10">PROBLEMS</text>
            <text x="0" y="24" class="font-sans text-white" font-size="22" font-weight="800">{lc_total}</text>
            
            <!-- Difficulty breakdown -->
            <g transform="translate(86, -6)">
                <text x="0" y="10" class="font-mono" font-size="9.5" fill="#34D399">Easy: {lc_easy}</text>
                <text x="0" y="23" class="font-mono" font-size="9.5" fill="#FBBF24">Med:  {lc_med}</text>
                <text x="0" y="36" class="font-mono" font-size="9.5" fill="#F43F5E">Hard: {lc_hard}</text>
            </g>

            <!-- Contest Rating -->
            <g transform="translate(156, 0)">
                <text x="0" y="0" class="font-mono text-muted" font-size="10">RATING</text>
                <text x="0" y="24" class="font-sans text-white" font-size="{lc_rating_size}" font-weight="800">{lc_rating_fmt}</text>
            </g>
        </g>
        
        <text x="16" y="{card_height - 12}" class="font-mono text-muted" font-size="9.5">leetcode.com/eng-yash007</text>
    </g>

    <!-- COLUMN 3: CODECHEF -->
    <g transform="translate({start_x + 2 * (col_width + col_gap)}, {start_y})">
        <rect width="{col_width}" height="{card_height}" rx="10" fill="url(#card-inner-bg)" stroke="#1E293B" stroke-width="1.1"/>
        
        <!-- Header Tag -->
        <g transform="translate(16, 16)">
            <text x="0" y="0" class="font-mono" font-size="11" font-weight="700" fill="#EA580C">[ CODECHEF ]</text>
            <text x="{col_width - 32}" y="0" class="font-mono text-muted" font-size="9.5" text-anchor="end">Verified</text>
        </g>
        
        <!-- Metrics Row -->
        <g transform="translate(16, 42)">
            <!-- Problems Solved -->
            <text x="0" y="0" class="font-mono text-muted" font-size="10">PROBLEMS</text>
            <text x="0" y="24" class="font-sans text-white" font-size="22" font-weight="800">{cc_solved}</text>
            
            <!-- Rating -->
            <g transform="translate(92, 0)">
                <text x="0" y="0" class="font-mono text-muted" font-size="10">RATING</text>
                <text x="0" y="24" class="font-sans text-white" font-size="{cc_rating_size}" font-weight="800">{cc_rating_fmt}</text>
            </g>

            <!-- Division -->
            <g transform="translate(180, 0)">
                <text x="0" y="0" class="font-mono text-muted" font-size="10">DIVISION</text>
                <text x="0" y="24" class="font-sans" font-size="20" font-weight="800" fill="#EA580C">{cc_stars}</text>
            </g>
        </g>
        
        <text x="16" y="{card_height - 12}" class="font-mono text-muted" font-size="9.5">codechef.com/yashgupta9171</text>
    </g>
</svg>"""

    save_svg("metrics.svg", svg)
    save_svg("metrics_v2.svg", svg)
    save_svg("stats.svg", svg)

if __name__ == "__main__":
    generate_metrics_svg()
