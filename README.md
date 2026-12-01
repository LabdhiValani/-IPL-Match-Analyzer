# IPL Match Analyzer

A menu-driven Python application that cleans and analyzes historical Indian Premier League (IPL) match data (`matches.csv`) using Pandas, NumPy, and Matplotlib.

## Dataset Overview
- **Total Records:** 1,095 matches across 20 columns
- **Seasons Covered:** 2008 to 2024 (17 seasons)
- **Columns:** `id`, `season`, `city`, `date`, `match_type`, `player_of_match`, `venue`, `team1`, `team2`, `toss_winner`, `toss_decision`, `winner`, `result`, `result_margin`, `target_runs`, `target_overs`, `super_over`, `method`, `umpire1`, `umpire2`
- **Data Cleaning:** Standardized season strings (e.g., `2007/08` to `2008`), unified renamed franchises (e.g., *Delhi Daredevils* to *Delhi Capitals*, *Kings XI Punjab* to *Punjab Kings*) and stadium names, and excluded 5 no-result matches when computing win percentages.

## Key Conclusion: Does Winning the Toss Help Win the Match?
**No — winning the toss provides no decisive advantage.** Out of **1,090** completed IPL matches with a winner:
- **Toss winner won the match:** 554 (50.83%)
- **Toss winner lost the match:** 536 (49.17%)

A **50.83%** win rate is virtually a coin flip, proving that team execution, squad strength, and venue conditions matter far more than winning the pre-match toss.

## Visualizations & Analysis

### 1. Total Wins by Each Team
![Total IPL Matches Won by Each Team](bar_chart.png)
**Explanation:** This bar chart displays the total number of matches won by each IPL franchise across all 17 seasons after merging historical franchise rebrands. Mumbai Indians and Chennai Super Kings stand out at the top as the league's most consistently successful teams.

### 2. Impact of Winning the Toss on Match Result
![Toss Winner Match Result](pie_chart.png)
**Explanation:** This pie chart compares the share of completed matches won (50.83%) versus lost (49.17%) by the team that won the coin toss. The nearly even split visually confirms that winning the toss does not translate into a meaningful competitive edge.

### 3. Total IPL Matches Played per Season
![Total IPL Matches Played per Season](line_chart.png)
**Explanation:** This line chart tracks the total number of IPL fixtures played each year from 2008 to 2024. Noticeable spikes between 2011–2013 and from 2022 onward correspond to seasons where the tournament expanded to 10 teams, increasing the total match count per season.
