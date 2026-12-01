import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


class IPLAnalyzer:
    """Class to load, clean, analyze, and visualize IPL match data."""

    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self.load_data()
        self.clean_data()

    def load_data(self):
        """Loads the dataset with exception handling for missing files."""
        try:
            self.df = pd.read_csv(self.filepath)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"Error: '{self.filepath}' not found. Make sure matches.csv is in the same folder."
            )

    def clean_data(self):
        """Standardizes team names, venue names, season formats, and handles missing values."""
        # 1. Standardize season strings (e.g., '2007/08' -> '2008', '2020/21' -> '2020')
        season_map = {
            "2007/08": "2008",
            "2009/10": "2010",
            "2020/21": "2020",
        }
        self.df["season"] = self.df["season"].astype(str).replace(season_map)

        # 2. Standardize team names using a dictionary
        team_map = {
            "Delhi Daredevils": "Delhi Capitals",
            "Kings XI Punjab": "Punjab Kings",
            "Deccan Chargers": "Sunrisers Hyderabad",
            "Rising Pune Supergiants": "Rising Pune Supergiant",
            "Pune Warriors": "Rising Pune Supergiant",
            "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
            "Gujarat Lions": "Gujarat Titans",
        }
        team_cols = ["team1", "team2", "toss_winner", "winner"]
        for col in team_cols:
            self.df[col] = self.df[col].replace(team_map)

        # 3. Standardize common duplicate venue names
        venue_map = {
            "M.Chinnaswamy Stadium": "M Chinnaswamy Stadium",
            "M Chinnaswamy Stadium, Bengaluru": "M Chinnaswamy Stadium",
            "MA Chidambaram Stadium, Chepauk": "MA Chidambaram Stadium",
            "MA Chidambaram Stadium, Chepauk, Chennai": "MA Chidambaram Stadium",
            "Wankhede Stadium, Mumbai": "Wankhede Stadium",
            "Eden Gardens, Kolkata": "Eden Gardens",
            "Feroz Shah Kotla": "Arun Jaitley Stadium",
            "Arun Jaitley Stadium, Delhi": "Arun Jaitley Stadium",
            "Rajiv Gandhi International Stadium, Uppal": "Rajiv Gandhi International Stadium",
            "Rajiv Gandhi International Stadium, Uppal, Hyderabad": "Rajiv Gandhi International Stadium",
            "Sawai Mansingh Stadium, Jaipur": "Sawai Mansingh Stadium",
            "Punjab Cricket Association Stadium, Mohali": "Punjab Cricket Association IS Bindra Stadium",
            "Punjab Cricket Association IS Bindra Stadium, Mohali": "Punjab Cricket Association IS Bindra Stadium",
            "Punjab Cricket Association IS Bindra Stadium, Mohali, Chandigarh": "Punjab Cricket Association IS Bindra Stadium",
            "Dr DY Patil Sports Academy, Mumbai": "Dr DY Patil Sports Academy",
            "Brabourne Stadium, Mumbai": "Brabourne Stadium",
            "Maharashtra Cricket Association Stadium, Pune": "Maharashtra Cricket Association Stadium",
            "Narendra Modi Stadium, Ahmedabad": "Narendra Modi Stadium",
        }
        self.df["venue"] = self.df["venue"].replace(venue_map)

        # 4. Handle missing values in non-critical columns
        self.df["city"] = self.df["city"].fillna("Unknown")
        self.df["player_of_match"] = self.df["player_of_match"].fillna("None")
        self.df["method"] = self.df["method"].fillna("Normal")

    def get_overview(self):
        """Option 1: Returns dataset shape, data types, and missing value counts."""
        rows, cols = self.df.shape  # Tuple unpacking
        seasons = sorted(self.df["season"].unique().tolist())
        return {
            "rows": rows,
            "cols": cols,
            "seasons": f"{seasons[0]} to {seasons[-1]} ({len(seasons)} seasons)",
            "dtypes": self.df.dtypes,
            "missing": self.df.isnull().sum(),
        }

    def get_team_performance(self):
        """Option 2: Calculates matches played, won, and win % (excluding no-result matches)."""
        valid_matches = self.df.dropna(subset=["winner"])
        teams = sorted(
            list(set(valid_matches["team1"]).union(set(valid_matches["team2"])))
        )

        stats = []
        for team in teams:
            played = len(
                valid_matches[
                    (valid_matches["team1"] == team) | (valid_matches["team2"] == team)
                ]
            )
            won = len(valid_matches[valid_matches["winner"] == team])
            win_pct = np.round((won / played) * 100, 2) if played > 0 else 0.0
            stats.append((team, played, won, win_pct))  # List of tuples

        # Sort by Win% descending
        stats.sort(key=lambda x: x[3], reverse=True)
        return stats

    def get_toss_analysis(self):
        """Option 3: Calculates how often the toss winner wins the match."""
        valid_matches = self.df.dropna(subset=["winner"])
        total_valid = len(valid_matches)
        toss_won_match = len(
            valid_matches[valid_matches["toss_winner"] == valid_matches["winner"]]
        )
        toss_lost_match = total_valid - toss_won_match
        win_pct = np.round((toss_won_match / total_valid) * 100, 2)

        return {
            "total": total_valid,
            "won": toss_won_match,
            "lost": toss_lost_match,
            "win_pct": win_pct,
        }

    def get_all_venues(self):
        """Helper method to list available venues."""
        return sorted(self.df["venue"].dropna().unique().tolist())

    def get_venue_analysis(self, venue_name):
        """Option 4: Compares batting first vs fielding first wins at a given venue."""
        # Case-insensitive partial or exact match
        matched_venues = [
            v for v in self.get_all_venues() if venue_name.lower() in v.lower()
        ]
        if not matched_venues:
            return None

        target_venue = matched_venues[0]
        venue_df = self.df[self.df["venue"] == target_venue].dropna(subset=["winner"])
        total = len(venue_df)
        if total == 0:
            return None

        # Won batting first: (toss winner batted & won) OR (toss winner fielded & lost)
        bat_first_wins = len(
            venue_df[
                (
                    (venue_df["toss_winner"] == venue_df["winner"])
                    & (venue_df["toss_decision"] == "bat")
                )
                | (
                    (venue_df["toss_winner"] != venue_df["winner"])
                    & (venue_df["toss_decision"] == "field")
                )
            ]
        )
        field_first_wins = total - bat_first_wins

        return {
            "venue": target_venue,
            "total": total,
            "bat_wins": bat_first_wins,
            "bat_pct": np.round((bat_first_wins / total) * 100, 2),
            "field_wins": field_first_wins,
            "field_pct": np.round((field_first_wins / total) * 100, 2),
        }

    def get_top_players(self, top_n=10):
        """Option 5: Lists top 10 Player of the Match winners."""
        players = self.df[self.df["player_of_match"] != "None"]["player_of_match"]
        counts = players.value_counts().head(top_n)
        return list(counts.items())  # List of (player, awards) tuples

    def get_all_teams(self):
        """Helper method to list all standardized team names."""
        return sorted(
            list(
                set(self.df["team1"].dropna()).union(set(self.df["team2"].dropna()))
            )
        )

    def get_head_to_head(self, team1, team2):
        """Option 6: Returns head-to-head record between two teams."""
        all_teams = self.get_all_teams()
        t1_match = [t for t in all_teams if t.lower() == team1.strip().lower()]
        t2_match = [t for t in all_teams if t.lower() == team2.strip().lower()]

        if not t1_match or not t2_match:
            return None

        t1, t2 = t1_match[0], t2_match[0]
        h2h_df = self.df[
            ((self.df["team1"] == t1) & (self.df["team2"] == t2))
            | ((self.df["team1"] == t2) & (self.df["team2"] == t1))
        ]

        total = len(h2h_df)
        t1_wins = len(h2h_df[h2h_df["winner"] == t1])
        t2_wins = len(h2h_df[h2h_df["winner"] == t2])
        no_result = total - (t1_wins + t2_wins)

        return {
            "team1": t1,
            "team2": t2,
            "total": total,
            "t1_wins": t1_wins,
            "t2_wins": t2_wins,
            "no_result": no_result,
        }

    def show_charts(self):
        """Option 7: Displays Bar, Pie, and Line charts using Matplotlib."""
        # 1. Bar Chart: Wins by each team
        valid_matches = self.df.dropna(subset=["winner"])
        win_counts = valid_matches["winner"].value_counts()

        plt.figure(figsize=(10, 6))
        plt.bar(win_counts.index, win_counts.values, color="steelblue")
        plt.title("Total IPL Matches Won by Each Team")
        plt.xlabel("Teams")
        plt.ylabel("Number of Wins")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        plt.show()

        # 2. Pie Chart: Toss winner won vs lost
        toss_stats = self.get_toss_analysis()
        labels = ["Toss Winner Won Match", "Toss Winner Lost Match"]
        sizes = [toss_stats["won"], toss_stats["lost"]]

        plt.figure(figsize=(7, 7))
        plt.pie(
            sizes,
            labels=labels,
            autopct="%1.2f%%",
            startangle=90,
            colors=["#4CAF50", "#FF7043"],
        )
        plt.title("Impact of Winning the Toss on Match Result")
        plt.tight_layout()
        plt.show()

        # 3. Line Chart: Matches played in each season
        season_counts = self.df["season"].value_counts().sort_index()

        plt.figure(figsize=(10, 5))
        plt.plot(
            season_counts.index,
            season_counts.values,
            marker="o",
            linestyle="-",
            color="darkorange",
        )
        plt.title("Total IPL Matches Played per Season")
        plt.xlabel("Season")
        plt.ylabel("Matches Played")
        plt.xticks(rotation=45)
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.show()

    def save_report(self, filename):
        """Option 8: Saves a text summary report to a file."""
        overview = self.get_overview()
        team_stats = self.get_team_performance()
        toss = self.get_toss_analysis()
        top_players = self.get_top_players()

        with open(filename, "w", encoding="utf-8") as f:
            f.write("=== IPL MATCH ANALYZER SUMMARY REPORT ===\n\n")
            f.write(f"Dataset Rows: {overview['rows']}, Columns: {overview['cols']}\n")
            f.write(f"Seasons Covered: {overview['seasons']}\n\n")

            f.write("--- TOSS ANALYSIS ---\n")
            f.write(f"Matches with a winner     : {toss['total']}\n")
            f.write(f"Toss winner won the match : {toss['won']}\n")
            f.write(f"Toss winner lost the match: {toss['lost']}\n")
            f.write(f"Toss winner win percentage: {toss['win_pct']:.2f}%\n\n")

            f.write("--- TEAM PERFORMANCE ---\n")
            f.write(f"{'Team':<32} {'Played':<8} {'Won':<8} {'Win%':<8}\n")
            for team, played, won, pct in team_stats:
                f.write(f"{team:<32} {played:<8} {won:<8} {pct:<8.2f}\n")

            f.write("\n--- TOP 10 PLAYER OF THE MATCH WINNERS ---\n")
            for rank, (player, count) in enumerate(top_players, start=1):
                f.write(f"{rank}. {player} ({count} awards)\n")