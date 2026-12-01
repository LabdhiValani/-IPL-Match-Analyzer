import sys
from analyzer import IPLAnalyzer


def display_menu():
    print("\n==============================")
    print("      IPL MATCH ANALYZER      ")
    print("==============================")
    print("1. Dataset overview")
    print("2. Team performance")
    print("3. Toss analysis")
    print("4. Venue analysis")
    print("5. Top Player of the Match winners")
    print("6. Head-to-head record")
    print("7. Show charts")
    print("8. Save report")
    print("0. Exit")


def main():
    try:
        analyzer = IPLAnalyzer("matches.csv")
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)

    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice:\n>> "))
        except ValueError:
            print("Invalid input. Please enter a number from 0 to 8.")
            continue

        if choice == 1:
            print("\nOption 1: Dataset overview")
            info = analyzer.get_overview()
            print(f"Total Rows   : {info['rows']}")
            print(f"Total Columns: {info['cols']}")
            print(f"Seasons      : {info['seasons']}")
            print("\nColumn Data Types & Missing Values:")
            for col in info["dtypes"].index:
                print(
                    f"  - {col:<18} | Type: {str(info['dtypes'][col]):<10} | Missing: {info['missing'][col]}"
                )

        elif choice == 2:
            print("\nOption 2: Team performance")
            stats = analyzer.get_team_performance()
            print(f"{'Team':<32} {'Played':<8} {'Won':<8} {'Win%':<8}")
            print("-" * 58)
            for team, played, won, win_pct in stats:
                print(f"{team:<32} {played:<8} {won:<8} {win_pct:<8.2f}")

        elif choice == 3:
            print("\nOption 3: Toss analysis")
            toss = analyzer.get_toss_analysis()
            print(f"Matches with a winner     : {toss['total']}")
            print(f"Toss winner won the match : {toss['won']}")
            print(f"Toss winner lost the match: {toss['lost']}")
            print(f"Toss winner win percentage: {toss['win_pct']:.2f}%")

        elif choice == 4:
            print("\nOption 4: Venue analysis")
            print("Sample venues:", ", ".join(analyzer.get_all_venues()[:5]), "...")
            venue_name = input("Enter venue name:\n>> ").strip()
            result = analyzer.get_venue_analysis(venue_name)
            if result is None:
                print("Venue not found. Please try again.")
            else:
                print(f"\nVenue: {result['venue']}")
                print(f"Matches with a winner: {result['total']}")
                print(
                    f"Won batting first : {result['bat_wins']} ({result['bat_pct']:.2f}%)"
                )
                print(
                    f"Won fielding first: {result['field_wins']} ({result['field_pct']:.2f}%)"
                )

        elif choice == 5:
            print("\nOption 5: Top Player of the Match winners")
            top_players = analyzer.get_top_players(10)
            for rank, (player, awards) in enumerate(top_players, start=1):
                print(f"{rank:>2}. {player:<25} - {awards} awards")

        elif choice == 6:
            print("\nOption 6: Head-to-head record")
            print("Available teams:", ", ".join(analyzer.get_all_teams()))
            t1 = input("Enter first team:\n>> ")
            t2 = input("Enter second team:\n>> ")
            record = analyzer.get_head_to_head(t1, t2)
            if record is None:
                print("Team not found. Please try again.")
            else:
                print(f"\nMatches played : {record['total']}")
                print(f"{record['team1']} won : {record['t1_wins']}")
                print(f"{record['team2']} won : {record['t2_wins']}")
                print(f"No result      : {record['no_result']}")

        elif choice == 7:
            print("\nOption 7: Show charts")
            print("Close each chart window to view the next chart...")
            analyzer.show_charts()

        elif choice == 8:
            print("\nOption 8: Save report")
            filename = input("Enter file name (e.g., summary.txt):\n>> ").strip()
            if not filename:
                filename = "summary.txt"
            analyzer.save_report(filename)
            print(f"Report saved to {filename}")

        elif choice == 0:
            print("Thank you for using IPL Match Analyzer.")
            break

        else:
            print("Invalid input. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    main()