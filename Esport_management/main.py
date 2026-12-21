class Player:

    def __init__(self, name, uid, role, contact):
        self.name = name
        self.uid = uid
        self.role = role
        self.contact = contact
        self.status = "Active"


class Team:

    def __init__(self, team_id, team_name, captain, game_mode):
        self.team_id = team_id
        self.team_name = team_name
        self.captain = captain
        self.game_mode = game_mode
        self.players = []

    def add_player(self, player):

        if len(self.players) >= 5:
            print("Team is full!")
            return False

        if any(p.uid == player.uid for p in self.players):
            print("Duplicate UID!")
            return False

        self.players.append(player)
        print("Player added successfully!")
        return True

    def is_ready(self):
        return len(self.players) >= 4

    def display_team(self):

        print("\nTeam ID:", self.team_id)
        print("Team Name:", self.team_name)
        print("Captain:", self.captain)
        print("Game Mode:", self.game_mode)
        print("Players:", len(self.players), "/ 5")

        for player in self.players:
            print(player.name, "-", player.uid)


class Tournament:

    def __init__(self, tournament_id, name, game_mode,
                 team_limit, registration_fee):

        self.tournament_id = tournament_id
        self.name = name
        self.game_mode = game_mode
        self.team_limit = team_limit
        self.registration_fee = registration_fee

        self.registered_teams = []

    def register_team(self, team):

        if team.game_mode != self.game_mode:
            print("Team game mode does not match!")
            return False

        if not team.is_ready():
            print("Team must have at least 4 players!")
            return False

        if len(self.registered_teams) >= self.team_limit:
            print("Tournament registration is full!")
            return False

        for registration in self.registered_teams:

            if registration["team"].team_id == team.team_id:
                print("Team already registered!")
                return False

        registration = {
            "team": team,
            "payment": "Pending"
        }

        self.registered_teams.append(registration)

        print("Team registered successfully!")
        print("Payment Status: Pending")

        return True

    def remove_team(self, team_id):

        for registration in self.registered_teams:

            if registration["team"].team_id == team_id:

                self.registered_teams.remove(registration)
                print("Team removed successfully!")
                return

        print("Team not found!")

    def update_payment(self, team_id):

        for registration in self.registered_teams:

            if registration["team"].team_id == team_id:

                registration["payment"] = "Paid"

                print("Payment updated successfully!")
                return

        print("Team not found!")

    def display_tournament(self):

        print("\n===================================")
        print("TOURNAMENT DETAILS")
        print("===================================")

        print("Tournament ID:", self.tournament_id)
        print("Tournament Name:", self.name)
        print("Game Mode:", self.game_mode)
        print("Team Limit:", self.team_limit)
        print("Registration Fee:", self.registration_fee)

        print(
            "Registered Teams:",
            len(self.registered_teams),
            "/",
            self.team_limit
        )

        print("===================================")


    def display_participants(self):

        if not self.registered_teams:
            print("No teams registered!")
            return

        print("\nREGISTERED TEAMS")

        for registration in self.registered_teams:

            team = registration["team"]

            print("\nTeam ID:", team.team_id)
            print("Team Name:", team.team_name)
            print("Payment:", registration["payment"])


class EsportsManager:

    def __init__(self):

        self.teams = []
        self.tournaments = []

        self.team_counter = 1
        self.tournament_counter = 1

    # TEAM REGISTRATION

    def create_team(self):

        name = input("Enter Team Name: ")
        captain = input("Enter Captain Name: ")

        print("\n1. Battle Royale")
        print("2. Clash Squad")

        choice = input("Select Game Mode: ")

        if choice == "1":
            mode = "BR"

        elif choice == "2":
            mode = "CS"

        else:
            print("Invalid mode!")
            return

        for team in self.teams:

            if team.team_name.lower() == name.lower():
                print("Team name already exists!")
                return

        team_id = f"TEAM{self.team_counter:03d}"

        team = Team(team_id, name, captain, mode)

        self.teams.append(team)
        self.team_counter += 1

        print("\nTeam created successfully!")
        print("Team ID:", team_id)

    # ADD PLAYER

    def add_player(self):

        team_id = input("Enter Team ID: ")

        team = self.find_team(team_id)

        if team is None:
            print("Team not found!")
            return

        name = input("Player Name: ")
        uid = input("Free Fire UID: ")
        role = input("Player Role: ")
        contact = input("Contact Number: ")

        for existing_team in self.teams:

            for player in existing_team.players:

                if player.uid == uid:
                    print("UID already registered!")
                    return

        player = Player(name, uid, role, contact)

        team.add_player(player)

    # FIND TEAM

    def find_team(self, team_id):

        for team in self.teams:

            if team.team_id == team_id:
                return team

        return None

    # CREATE TOURNAMENT

    def create_tournament(self):

        name = input("Enter Tournament Name: ")

        print("\n1. Battle Royale")
        print("2. Clash Squad")

        choice = input("Select Game Mode: ")

        if choice == "1":
            mode = "BR"

        elif choice == "2":
            mode = "CS"

        else:
            print("Invalid mode!")
            return

        try:

            limit = int(input("Enter Maximum Teams: "))
            fee = float(input("Enter Registration Fee: "))

            if limit <= 0 or fee < 0:
                print("Invalid tournament details!")
                return

        except ValueError:

            print("Enter valid numerical values!")
            return

        tournament_id = f"TID{self.tournament_counter:03d}"

        tournament = Tournament(
            tournament_id,
            name,
            mode,
            limit,
            fee
        )

        self.tournaments.append(tournament)

        self.tournament_counter += 1

        print("\nTournament created successfully!")
        print("Tournament ID:", tournament_id)

    # FIND TOURNAMENT

    def find_tournament(self, tournament_id):

        for tournament in self.tournaments:

            if tournament.tournament_id == tournament_id:
                return tournament

        return None

    # REGISTER TEAM IN TOURNAMENT

    def register_team_tournament(self):

        tournament_id = input("Enter Tournament ID: ")
        team_id = input("Enter Team ID: ")

        tournament = self.find_tournament(tournament_id)
        team = self.find_team(team_id)

        if tournament is None:
            print("Tournament not found!")
            return

        if team is None:
            print("Team not found!")
            return

        tournament.register_team(team)

    # UPDATE PAYMENT

    def update_payment(self):

        tournament_id = input("Enter Tournament ID: ")
        team_id = input("Enter Team ID: ")

        tournament = self.find_tournament(tournament_id)

        if tournament is None:
            print("Tournament not found!")
            return

        tournament.update_payment(team_id)

    # DISPLAY ALL TOURNAMENTS

    def display_tournaments(self):

        if not self.tournaments:
            print("No tournaments available!")
            return

        for tournament in self.tournaments:
            tournament.display_tournament()

    # DISPLAY ALL TEAMS

    def display_teams(self):

        if not self.teams:
            print("No teams available!")
            return

        for team in self.teams:
            team.display_team()


def main():

    manager = EsportsManager()

    while True:

        print("\n========================================")
        print("       PRIME ESPORTS MANAGEMENT")
        print("========================================")

        print("1. Create Team")
        print("2. Add Player")
        print("3. Display All Teams")

        print("\n----- TOURNAMENT MANAGEMENT -----")

        print("4. Create Tournament")
        print("5. Register Team in Tournament")
        print("6. Update Payment Status")
        print("7. Display All Tournaments")
        print("8. View Tournament Participants")

        print("\n9. Exit")

        print("========================================")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            manager.create_team()

        elif choice == "2":
            manager.add_player()

        elif choice == "3":
            manager.display_teams()

        elif choice == "4":
            manager.create_tournament()

        elif choice == "5":
            manager.register_team_tournament()

        elif choice == "6":
            manager.update_payment()

        elif choice == "7":
            manager.display_tournaments()

        elif choice == "8":

            tournament_id = input("Enter Tournament ID: ")

            tournament = manager.find_tournament(tournament_id)

            if tournament:
                tournament.display_participants()

            else:
                print("Tournament not found!")

        elif choice == "9":

            print("Thank you for using PRIME ESPORTS!")
            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()