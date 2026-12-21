class Team:

    def __init__(self, team_id, team_name, game_mode):
        self.team_id = team_id
        self.team_name = team_name
        self.game_mode = game_mode


class Match:

    def __init__(self, match_id, game_mode):
        self.match_id = match_id
        self.game_mode = game_mode
        self.results = []

    def display_match(self):
        print("\nMatch ID:", self.match_id)
        print("Game Mode:", self.game_mode)


class BattleRoyaleMatch(Match):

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
        super().__init__(match_id, "BR")
        self.teams = []

    def add_team(self, team):

        if team.game_mode != "BR":
            print("Only BR teams are allowed!")
            return

        if any(t.team_id == team.team_id for t in self.teams):
            print("Team already added!")
            return

        if len(self.teams) >= 12:
            print("Maximum 12 teams allowed!")
            return

        self.teams.append(team)
        print("Team added successfully!")

    def record_result(self):

        if len(self.results) > 0:
            print("Results already recorded!")
            return

        if len(self.teams) == 0:
            print("No teams added!")
            return

        placements = set()

        for team in self.teams:

            print("\nTeam:", team.team_name)

            try:
                placement = int(input("Enter Placement: "))
                kills = int(input("Enter Kills: "))

                if placement < 1 or placement > len(self.teams):
                    print("Invalid placement!")
                    return

                if placement in placements:
                    print("Duplicate placement!")
                    return

                if kills < 0:
                    print("Kills cannot be negative!")
                    return

                placements.add(placement)

                placement_points = self.PLACEMENT_POINTS.get(placement, 0)

                total_points = placement_points + kills

                self.results.append({
                    "team": team,
                    "placement": placement,
                    "kills": kills,
                    "placement_points": placement_points,
                    "total_points": total_points
                })

            except ValueError:
                print("Invalid input!")
                self.results.clear()
                return

        print("\nBR Results Recorded Successfully!")

    def display_results(self):

        if not self.results:
            print("Results not available!")
            return

        sorted_results = sorted(
            self.results,
            key=lambda x: x["total_points"],
            reverse=True
        )

        print("\n========== BR MATCH RESULTS ==========")

        for rank, result in enumerate(sorted_results, start=1):

            print("\nRank:", rank)
            print("Team:", result["team"].team_name)
            print("Placement:", result["placement"])
            print("Kills:", result["kills"])
            print("Placement Points:", result["placement_points"])
            print("Total Points:", result["total_points"])

        print("======================================")


class ClashSquadMatch(Match):

    def __init__(self, match_id, team1, team2, rounds_to_win=7):
        super().__init__(match_id, "CS")

        self.team1 = team1
        self.team2 = team2
        self.rounds_to_win = rounds_to_win

        self.rounds1 = 0
        self.rounds2 = 0

        self.winner = None

    def record_result(self):

        if self.winner is not None:
            print("Match result already recorded!")
            return

        try:

            print("\nTeam 1:", self.team1.team_name)
            print("Team 2:", self.team2.team_name)

            rounds1 = int(input("Enter rounds won by Team 1: "))
            rounds2 = int(input("Enter rounds won by Team 2: "))

            if rounds1 < 0 or rounds2 < 0:
                print("Rounds cannot be negative!")
                return

            if rounds1 == rounds2:
                print("A draw is not allowed in this format!")
                return

            if max(rounds1, rounds2) != self.rounds_to_win:
                print("Winner must reach the required rounds!")
                return

            if min(rounds1, rounds2) >= self.rounds_to_win:
                print("Invalid round score!")
                return

            self.rounds1 = rounds1
            self.rounds2 = rounds2

            if rounds1 > rounds2:
                self.winner = self.team1

            else:
                self.winner = self.team2

            print("\nMatch Result Recorded!")

        except ValueError:
            print("Enter valid numbers!")

    def display_results(self):

        if self.winner is None:
            print("Match result not available!")
            return

        print("\n========== CS MATCH RESULTS ==========")

        print(self.team1.team_name, ":", self.rounds1)
        print(self.team2.team_name, ":", self.rounds2)

        print("\nWinner:", self.winner.team_name)

        print("======================================")


class MatchManager:

    def __init__(self):

        self.teams = []
        self.matches = []

        self.team_counter = 1
        self.match_counter = 1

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

        team_id = f"TEAM{self.team_counter:03d}"

        team = Team(team_id, name, mode)

        self.teams.append(team)

        self.team_counter += 1

        print("Team created successfully!")
        print("Team ID:", team_id)

    def display_teams(self):

        for team in self.teams:

            print(
                team.team_id,
                "-",
                team.team_name,
                "-",
                team.game_mode
            )

    def find_team(self, team_id):

        for team in self.teams:

            if team.team_id == team_id:
                return team

        return None

    def create_br_match(self):

        match_id = f"BR{self.match_counter:03d}"

        match = BattleRoyaleMatch(match_id)

        self.match_counter += 1

        while True:

            team_id = input("Enter Team ID (or 'done' to finish): ")

            if team_id.lower() == "done":
                break

            team = self.find_team(team_id)

            if team is None:
                print("Team not found!")
                continue

            match.add_team(team)

        if len(match.teams) < 2:
            print("At least 2 teams are required!")
            return

        self.matches.append(match)

        print("BR Match Created!")
        print("Match ID:", match_id)

    def create_cs_match(self):

        print("\nAvailable Teams:")
        self.display_teams()

        id1 = input("Enter First Team ID: ")
        id2 = input("Enter Second Team ID: ")

        team1 = self.find_team(id1)
        team2 = self.find_team(id2)

        if team1 is None or team2 is None:
            print("Team not found!")
            return

        if team1.team_id == team2.team_id:
            print("Select two different teams!")
            return

        if team1.game_mode != "CS" or team2.game_mode != "CS":
            print("Only CS teams are allowed!")
            return

        match_id = f"CS{self.match_counter:03d}"

        match = ClashSquadMatch(match_id, team1, team2)

        self.matches.append(match)

        self.match_counter += 1

        print("CS Match Created!")
        print("Match ID:", match_id)

    def find_match(self, match_id):

        for match in self.matches:

            if match.match_id == match_id:
                return match

        return None

    def record_match_result(self):

        match_id = input("Enter Match ID: ")

        match = self.find_match(match_id)

        if match is None:
            print("Match not found!")
            return

        match.record_result()

    def display_match_results(self):

        match_id = input("Enter Match ID: ")

        match = self.find_match(match_id)

        if match is None:
            print("Match not found!")
            return

        match.display_results()


def main():

    manager = MatchManager()

    while True:

        print("\n========================================")
        print("       PRIME ESPORTS MATCH MANAGER")
        print("========================================")

        print("1. Create Team")
        print("2. Display Teams")
        print("3. Create BR Match")
        print("4. Create CS Match")
        print("5. Record Match Results")
        print("6. Display Match Results")
        print("7. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == "1":
            manager.create_team()

        elif choice == "2":
            manager.display_teams()

        elif choice == "3":
            manager.create_br_match()

        elif choice == "4":
            manager.create_cs_match()

        elif choice == "5":
            manager.record_match_result()

        elif choice == "6":
            manager.display_match_results()

        elif choice == "7":
            print("Thank you for using PRIME ESPORTS!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()