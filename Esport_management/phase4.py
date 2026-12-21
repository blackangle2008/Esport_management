class Team:

    def __init__(self, team_id, team_name, game_mode):
        self.team_id = team_id
        self.team_name = team_name
        self.game_mode = game_mode


class BattleRoyaleMatch:

    PLACEMENT_POINTS = {
        1: 12,
        2: 9,
        3: 8,
        4: 7,
        5: 6,
        6: 5,
        7: 4,
        8: 3,
        9: 2,
        10: 1
    }

    def __init__(self, match_id):
        self.match_id = match_id
        self.results = []

    def add_result(self, team, placement, kills):

        if placement < 1 or kills < 0:
            print("Invalid result!")
            return

        if any(r["team"].team_id == team.team_id for r in self.results):
            print("Team already has a result!")
            return

        placement_points = self.PLACEMENT_POINTS.get(placement, 0)

        total_points = placement_points + kills

        self.results.append({
            "team": team,
            "placement": placement,
            "kills": kills,
            "placement_points": placement_points,
            "total_points": total_points
        })


class ClashSquadMatch:

    def __init__(self, match_id, team1, team2, rounds1, rounds2):

        self.match_id = match_id
        self.team1 = team1
        self.team2 = team2
        self.rounds1 = rounds1
        self.rounds2 = rounds2

        self.winner = team1 if rounds1 > rounds2 else team2


class Leaderboard:

    def __init__(self):

        self.br_stats = {}
        self.cs_stats = {}

    # BR LEADERBOARD

    def calculate_br(self, matches):

        self.br_stats = {}

        for match in matches:

            for result in match.results:

                team = result["team"]

                if team.team_id not in self.br_stats:

                    self.br_stats[team.team_id] = {
                        "team": team,
                        "matches": 0,
                        "booyah": 0,
                        "kills": 0,
                        "placement_points": 0,
                        "total_points": 0,
                        "placement_sum": 0
                    }

                stats = self.br_stats[team.team_id]

                stats["matches"] += 1
                stats["kills"] += result["kills"]
                stats["placement_points"] += result["placement_points"]
                stats["total_points"] += result["total_points"]
                stats["placement_sum"] += result["placement"]

                if result["placement"] == 1:
                    stats["booyah"] += 1

    def display_br(self):

        ranking = sorted(
            self.br_stats.values(),
            key=lambda x: (
                x["total_points"],
                x["booyah"],
                x["kills"]
            ),
            reverse=True
        )

        print("\n========== BR LEADERBOARD ==========")

        for rank, stats in enumerate(ranking, start=1):

            average = stats["placement_sum"] / stats["matches"]

            print("\nRank:", rank)
            print("Team:", stats["team"].team_name)
            print("Matches:", stats["matches"])
            print("Booyah:", stats["booyah"])
            print("Kills:", stats["kills"])
            print("Placement Points:", stats["placement_points"])
            print("Total Points:", stats["total_points"])
            print("Average Placement:", round(average, 2))

    # CS LEADERBOARD

    def calculate_cs(self, matches):

        self.cs_stats = {}

        for match in matches:

            teams = [
                (match.team1, match.rounds1, match.rounds2),
                (match.team2, match.rounds2, match.rounds1)
            ]

            for team, won, lost in teams:

                if team.team_id not in self.cs_stats:

                    self.cs_stats[team.team_id] = {
                        "team": team,
                        "played": 0,
                        "won": 0,
                        "lost": 0,
                        "rounds_won": 0,
                        "rounds_lost": 0,
                        "points": 0
                    }

                stats = self.cs_stats[team.team_id]

                stats["played"] += 1
                stats["rounds_won"] += won
                stats["rounds_lost"] += lost

                if won > lost:
                    stats["won"] += 1
                    stats["points"] += 3

                else:
                    stats["lost"] += 1

    def display_cs(self):

        ranking = sorted(
            self.cs_stats.values(),
            key=lambda x: (
                x["points"],
                x["won"],
                x["rounds_won"] - x["rounds_lost"]
            ),
            reverse=True
        )

        print("\n========== CS LEADERBOARD ==========")

        for rank, stats in enumerate(ranking, start=1):

            win_percentage = (
                stats["won"] / stats["played"]
            ) * 100

            difference = stats["rounds_won"] - stats["rounds_lost"]

            print("\nRank:", rank)
            print("Team:", stats["team"].team_name)
            print("Played:", stats["played"])
            print("Won:", stats["won"])
            print("Lost:", stats["lost"])
            print("Win Percentage:", round(win_percentage, 2), "%")
            print("Rounds Won:", stats["rounds_won"])
            print("Rounds Lost:", stats["rounds_lost"])
            print("Round Difference:", difference)
            print("Tournament Points:", stats["points"])


class EsportsManager:

    def __init__(self):

        self.teams = []
        self.br_matches = []
        self.cs_matches = []

        self.team_counter = 1
        self.match_counter = 1

        self.leaderboard = Leaderboard()

    def create_team(self):

        name = input("Enter Team Name: ")

        print("1. Battle Royale")
        print("2. Clash Squad")

        choice = input("Select Mode: ")

        if choice == "1":
            mode = "BR"

        elif choice == "2":
            mode = "CS"

        else:
            print("Invalid mode!")
            return

        if any(
            team.team_name.lower() == name.lower()
            and team.game_mode == mode
            for team in self.teams
        ):
            print("Team already exists!")
            return

        team_id = f"TEAM{self.team_counter:03d}"

        team = Team(team_id, name, mode)

        self.teams.append(team)
        self.team_counter += 1

        print("Team created successfully!")
        print("Team ID:", team_id)

    def find_team(self, team_id):

        for team in self.teams:

            if team.team_id == team_id:
                return team

        return None

    def create_br_match(self):

        match = BattleRoyaleMatch(
            f"BR{self.match_counter:03d}"
        )

        self.match_counter += 1

        print("\nAvailable BR Teams:")

        for team in self.teams:

            if team.game_mode == "BR":
                print(team.team_id, team.team_name)

        while True:

            team_id = input("Enter Team ID or done: ")

            if team_id.lower() == "done":
                break

            team = self.find_team(team_id)

            if team is None or team.game_mode != "BR":
                print("Invalid BR team!")
                continue

            try:

                placement = int(input("Enter Placement: "))
                kills = int(input("Enter Kills: "))

                if placement < 1 or placement > 12:
                    print("Invalid placement!")
                    continue

                if placement > 1 and placement <= len(match.results):
                    print("Placement already assigned!")
                    continue

                match.add_result(team, placement, kills)

            except ValueError:
                print("Invalid input!")

        if len(match.results) < 2:
            print("At least 2 teams are required!")
            return

        placements = [r["placement"] for r in match.results]

        if len(placements) != len(set(placements)):
            print("Duplicate placements!")
            return

        self.br_matches.append(match)

        print("BR Match recorded successfully!")

    def create_cs_match(self):

        print("\nAvailable CS Teams:")

        for team in self.teams:

            if team.game_mode == "CS":
                print(team.team_id, team.team_name)

        id1 = input("Enter Team 1 ID: ")
        id2 = input("Enter Team 2 ID: ")

        team1 = self.find_team(id1)
        team2 = self.find_team(id2)

        if team1 is None or team2 is None:
            print("Team not found!")
            return

        if team1.game_mode != "CS" or team2.game_mode != "CS":
            print("Only CS teams allowed!")
            return

        if team1.team_id == team2.team_id:
            print("Select different teams!")
            return

        try:

            rounds1 = int(input("Team 1 Rounds Won: "))
            rounds2 = int(input("Team 2 Rounds Won: "))

            if rounds1 < 0 or rounds2 < 0:
                print("Invalid rounds!")
                return

            if rounds1 == rounds2 or max(rounds1, rounds2) != 7:
                print("Invalid match result!")
                return

            match = ClashSquadMatch(
                f"CS{self.match_counter:03d}",
                team1,
                team2,
                rounds1,
                rounds2
            )

            self.cs_matches.append(match)

            self.match_counter += 1

            print("CS Match recorded successfully!")

        except ValueError:
            print("Enter valid numbers!")

    def display_br_leaderboard(self):

        self.leaderboard.calculate_br(self.br_matches)
        self.leaderboard.display_br()

    def display_cs_leaderboard(self):

        self.leaderboard.calculate_cs(self.cs_matches)
        self.leaderboard.display_cs()


def main():

    manager = EsportsManager()

    while True:

        print("\n========================================")
        print("       PRIME ESPORTS MANAGEMENT")
        print("========================================")

        print("1. Create Team")
        print("2. Create BR Match")
        print("3. Create CS Match")
        print("4. BR Leaderboard")
        print("5. CS Leaderboard")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            manager.create_team()

        elif choice == "2":
            manager.create_br_match()

        elif choice == "3":
            manager.create_cs_match()

        elif choice == "4":
            manager.display_br_leaderboard()

        elif choice == "5":
            manager.display_cs_leaderboard()

        elif choice == "6":
            print("Thank you for using PRIME ESPORTS!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()